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
from memory_mcp import Memory, dispatch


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
