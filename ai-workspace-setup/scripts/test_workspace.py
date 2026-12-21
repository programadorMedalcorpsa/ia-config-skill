"""Run with python -m unittest discover -s scripts -v, uses temporary vaults only."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import workspace as w
from memory_mcp import Memory, dispatch, MODERN, VERSION_KEY, VERSIONS


class WorkspaceTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name).resolve()
        self.vault = self.base / "Vault with spaces"
        self.vault.mkdir()
        (self.vault / ".obsidian").mkdir()
        self.original = self.vault / "existing.md"
        self.original.write_text("existing", encoding="utf-8")

    def initialized(self):
        w.init_memory(self.vault, True)
        return self.vault / "AI-Memory"

    def test_dry_run(self):
        self.assertTrue(w.init_memory(self.vault)["planned"])
        self.assertFalse((self.vault / "AI-Memory").exists())

    def test_init_repeat_preserves(self):
        root = self.initialized()
        note = root / "MEMORY.md"
        note.write_text("custom", encoding="utf-8")
        self.assertEqual(w.init_memory(self.vault, True)["created"], [])
        self.assertEqual(note.read_text(), "custom")
        self.assertEqual(self.original.read_text(), "existing")
        self.assertTrue(w.validate(self.vault)["structure_ok"])

    def test_custom_vault_paths_are_independent(self):
        other = self.base / "Áreas de trabajo" / "Mi bóveda personalizada"
        (other / ".obsidian").mkdir(parents=True)
        self.assertEqual(w.init_memory(other)["memory"], str(other / "AI-Memory"))
        self.assertFalse((other / "AI-Memory").exists())
        w.init_memory(other, apply=True)
        self.assertTrue(w.validate(other)["structure_ok"])
        self.assertEqual(Memory(other).root, other / "AI-Memory")
        self.assertFalse((self.vault / "AI-Memory").exists())

    def test_invalid_vault(self):
        with self.assertRaises((ValueError, OSError)):
            w.init_memory(self.base, True)
        self.assertFalse((self.base / "AI-Memory").exists())

    def test_conflicting_target(self):
        root = self.vault / "AI-Memory"
        root.mkdir()
        (root / "00-System").write_text("keep")
        with self.assertRaises(ValueError):
            w.init_memory(self.vault, True)
        self.assertEqual(list(root.iterdir()), [root / "00-System"])

    def test_symlink_escape(self):
        root = self.initialized()
        note = root / "01-Profile" / "bad.md"
        try:
            note.symlink_to(self.original)
        except OSError:
            self.skipTest("symlink not permitted")
        with self.assertRaises(ValueError):
            Memory(self.vault).read("01-Profile/bad.md")

    def test_diagnose_not_guess(self):
        d = w.diagnose(self.vault)
        self.assertEqual(d["active_model"], "unknown")
        self.assertEqual(d["active_provider"], "unknown")

    def test_bind_preserves_and_idempotent(self):
        self.initialized()
        for client in ["codex", "claude-code"]:
            f = self.base / client / "instructions.md"
            f.parent.mkdir()
            f.write_bytes(b"# Original\r\nExisting rules")
            with patch.object(w, "instruction_file", return_value=f):
                plan = w.bind(self.vault, client)
                self.assertEqual(plan["status"], "planned")
                self.assertEqual(f.read_bytes(), b"# Original\r\nExisting rules")
                outcome = w.bind(self.vault, client, True)
                self.assertEqual(Path(outcome["backup"]).read_bytes(), b"# Original\r\nExisting rules")
                self.assertTrue(f.read_bytes().startswith(b"# Original\r\nExisting rules"))
                self.assertEqual(w.bind(self.vault, client, True)["status"], "already-bound")
                self.assertEqual(f.read_text().count(w.START), 1)

    def test_bind_refuses_different_marker(self):
        self.initialized()
        f = self.base / "existing.md"
        f.write_text(w.START + "\nelsewhere\n" + w.END)
        with patch.object(w, "instruction_file", return_value=f):
            with self.assertRaises(ValueError):
                w.bind(self.vault, "codex", True)
        self.assertIn("elsewhere", f.read_text())

    def test_orchestrate_plan_and_preserve(self):
        f = self.base / ".claude" / "CLAUDE.md"
        f.parent.mkdir()
        f.write_bytes(b"Existing policy\r\n")
        with patch.object(w, "instruction_file", return_value=f) as target:
            self.assertEqual(w.orchestrate()["status"], "planned")
            self.assertEqual(f.read_bytes(), b"Existing policy\r\n")
            result = w.orchestrate(True)
            self.assertEqual(result["status"], "rules-added")
            self.assertEqual(Path(result["backup"]).read_bytes(), b"Existing policy\r\n")
            self.assertTrue(f.read_bytes().startswith(b"Existing policy\r\n"))
            self.assertIn("Explore", f.read_text(encoding="utf-8"))
            self.assertEqual(w.orchestrate(True)["status"], "already-configured")
            target.assert_called_with("claude-code")
        self.assertFalse((self.vault / "AI-Memory").exists())

    def test_orchestrate_legacy_heading(self):
        f = self.base / "CLAUDE.md"
        original = "# Reglas de Orquestación\n- Regla personalizada\n"
        f.write_text(original, encoding="utf-8")
        with patch.object(w, "instruction_file", return_value=f):
            self.assertEqual(w.orchestrate(True)["status"], "existing-rules-review")
        self.assertEqual(f.read_text(encoding="utf-8"), original)

    def test_orchestration_and_memory_coexist(self):
        self.initialized()
        f = self.base / "CLAUDE.md"
        with patch.object(w, "instruction_file", return_value=f):
            self.assertEqual(w.bind(self.vault, "claude-code", True)["status"], "bound")
            self.assertEqual(w.orchestrate(True)["status"], "rules-added")
            self.assertEqual(w.bind(self.vault, "claude-code", True)["status"], "already-bound")
            self.assertEqual(w.orchestrate(True)["status"], "already-configured")

    def test_memory_allowlist(self):
        root = self.initialized()
        p = root / "03-Knowledge" / "SQL.md"
        m = Memory(self.vault)
        # The read-only MCP returns the note's original line endings, on any OS.
        for ending in ("\n", "\r\n"):
            with self.subTest(ending=repr(ending)):
                note = "Conversión implícita" + ending
                p.write_bytes(note.encode("utf-8"))
                self.assertEqual(m.read("03-Knowledge/SQL.md"), note)
                self.assertEqual(m.search("conversión")["matches"][0]["path"], "03-Knowledge/SQL.md")
                self.assertEqual(p.read_bytes(), note.encode("utf-8"))
        for path in ["../existing.md", "00-System/MemoryPolicy.md", "08-Integrations/Models.md",
                     "/etc/passwd", "03-Knowledge/../MEMORY.md", "03-Knowledge\\SQL.md", "C:/test"]:
            with self.assertRaises(ValueError):
                m.read(path)
        p.write_bytes(b"x" * (w.MAX_NOTE + 1))
        with self.assertRaises(ValueError):
            m.read("03-Knowledge/SQL.md")

    def test_graphify_diagnose_presence_only(self):
        for present in (True, False):
            with patch.object(w.shutil, "which", side_effect=lambda name: "/bin/graphify" if present and name == "graphify" else None):
                d = w.diagnose()
            self.assertEqual(d["installed_commands"]["graphify"], present)
            self.assertIn("unverified" if present else "unconfirmed", d["graphify"])
            self.assertEqual(d["active_provider"], "unknown")

    def test_architecture_darwin(self):
        cases = [
            ("arm64", None, "1", "apple-silicon", "native"),
            ("x86_64", "1", "1", "apple-silicon", "rosetta"),
            ("x86_64", None, "0", "intel", "native"),
            ("x86_64", None, None, "unknown", "unknown"),
        ]
        for machine, translated, arm, hardware, mode in cases:
            with self.subTest(machine=machine, translated=translated, arm=arm):
                with patch.object(w.platform, "system", return_value="Darwin"), \
                     patch.object(w.platform, "machine", return_value=machine), \
                     patch.object(w, "mac_sysctl", side_effect=[translated, arm]):
                    result = w.architecture()
                self.assertEqual((result["hardware"], result["translation"]), (hardware, mode))
                self.assertEqual(result["client_arch"], "unknown")

    def test_architecture_non_mac_no_sysctl(self):
        with patch.object(w.platform, "system", return_value="Windows"), patch.object(w, "mac_sysctl") as sysctl:
            self.assertEqual(w.architecture()["translation"], "not-applicable")
            sysctl.assert_not_called()

    def test_python_security_baseline(self):
        for version, expected in [((3, 11, 9), "below-2026-12-security-baseline"),
                                  ((3, 14, 11), "meets-2026-12-baseline"),
                                  ((3, 15, 3), "meets-2026-12-baseline"),
                                  ((3, 9, 99), "unsupported-or-unverified-series")]:
            with patch.object(w.sys, "version_info", version):
                self.assertEqual(w.python_status(), expected)

    def test_modern_discovery_and_direct_requests(self):
        root = self.initialized()
        mem = Memory(self.vault)
        def request(method, params=None):
            return dispatch({"jsonrpc": "2.0", "id": 1, "method": method,
                             "params": params or {}}, mem)
        discovery = request("server/discover")["result"]
        self.assertEqual(discovery["resultType"], "complete")
        self.assertEqual(discovery["supportedVersions"], list(VERSIONS))
        self.assertEqual(discovery["cacheScope"], "private")
        self.assertEqual(discovery["_meta"]["io.modelcontextprotocol/serverInfo"]["version"], "1.1.0")
        metadata = {"_meta": {VERSION_KEY: MODERN, "io.modelcontextprotocol/clientCapabilities": {}}}
        self.assertEqual(request("ping", metadata)["result"]["resultType"], "complete")
        listed = request("tools/list", metadata)["result"]
        self.assertEqual({x["name"] for x in listed["tools"]}, {"memory_read", "memory_search"})
        self.assertEqual(listed["resultType"], "complete")
        original = (root / "MEMORY.md").read_bytes()
        for path, error in [("MEMORY.md", False), ("../existing.md", True)]:
            res = request("tools/call", dict(metadata, name="memory_read", arguments={"path": path}))["result"]
            self.assertEqual(res["isError"], error)
            self.assertEqual(res["resultType"], "complete")
        res = request("tools/call", dict(metadata, name="memory_write", arguments={}))["result"]
        self.assertTrue(res["isError"])
        self.assertEqual((root / "MEMORY.md").read_bytes(), original)

    def test_modern_unsupported_and_malformed(self):
        self.initialized()
        mem = Memory(self.vault)
        for version in ("1900-01-01", "2099-01-01"):
            res = dispatch({"jsonrpc": "2.0", "id": 2, "method": "tools/list",
                            "params": {"_meta": {VERSION_KEY: version}}}, mem)
            self.assertEqual(res["error"]["code"], -32022)
            self.assertEqual(res["error"]["data"], {"supported": list(VERSIONS), "requested": version})
        for metadata in ([], {VERSION_KEY: None}, {VERSION_KEY: []}):
            res = dispatch({"jsonrpc": "2.0", "id": 3, "method": "tools/list",
                           "params": {"_meta": metadata}}, mem)
            self.assertEqual(res["error"]["code"], -32602)
        self.assertNotIn("resultType", dispatch({"jsonrpc": "2.0", "id": 4, "method": "tools/list"}, mem)["result"])

    def test_modern_stdio_without_initialize(self):
        self.initialized()
        script = Path(__file__).with_name("memory_mcp.py")
        req = {"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {
            "_meta": {VERSION_KEY: MODERN, "io.modelcontextprotocol/clientCapabilities": {}}}}
        proc = subprocess.run([sys.executable, str(script), "--vault", str(self.vault)],
                              input=json.dumps(req) + "\n", text=True, capture_output=True, check=True)
        self.assertEqual(json.loads(proc.stdout)["result"]["resultType"], "complete")
        self.assertEqual(proc.stderr, "")

    def test_mcp_stdio_handshake_and_read(self):
        self.initialized()
        requests = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25"}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "memory_read", "arguments": {"path": "MEMORY.md"}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "memory_read", "arguments": {"path": "../existing.md"}}},
            {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "memory_write", "arguments": {}}},
        ]
        script = Path(__file__).with_name("memory_mcp.py")
        proc = subprocess.run([sys.executable, str(script), "--vault", str(self.vault)],
                              input="\n".join(json.dumps(x) for x in requests) + "\n",
                              text=True, capture_output=True, check=True)
        res = [json.loads(x) for x in proc.stdout.splitlines()]
        self.assertEqual([x["id"] for x in res], [1, 2, 3, 4, 5])
        self.assertEqual({x["name"] for x in res[1]["result"]["tools"]}, {"memory_read", "memory_search"})
        self.assertFalse(res[2]["result"]["isError"])
        self.assertTrue(res[3]["result"]["isError"])
        self.assertTrue(res[4]["result"]["isError"])
        self.assertEqual(self.original.read_text(), "existing")


if __name__ == "__main__":
    unittest.main()
