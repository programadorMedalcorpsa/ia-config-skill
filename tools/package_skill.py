#!/usr/bin/env python3
"""Build a portable, one-skill ZIP without local caches or private settings."""
import argparse
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "ai-workspace-setup"
REQUIRED = {
    "SKILL.md", "agents/openai.yaml", "assets/CLAUDE.md",
    "references/platforms.md", "references/connectors.md",
    "references/orchestration.md", "references/memory.md", "references/graphify.md",
    "scripts/workspace.py", "scripts/memory_mcp.py", "scripts/test_workspace.py",
    "references/csharp.md", "references/csharp-quality-profile.xml",
    "scripts/csharp_profile.py", "scripts/test_csharp_profile.py",
}


def package(output):
    files = []
    for p in sorted(SKILL.rglob("*"), key=lambda p: p.relative_to(SKILL).as_posix()):
        rel = p.relative_to(SKILL)
        if p.is_symlink():
            raise ValueError(f"No se admiten enlaces: {rel}")
        if any(part.startswith(".") or part == "__pycache__" for part in rel.parts):
            continue
        if p.is_file() and (p.suffix.lower() in (".md", ".py", ".yaml", ".svg")
                            or rel.as_posix() == "references/csharp-quality-profile.xml"):
            files.append((p, rel.as_posix()))
    names = {name for _, name in files}
    if not REQUIRED <= names:
        raise ValueError("Faltan archivos requeridos: " + ", ".join(sorted(REQUIRED - names)))
    if sum(Path(name).name == "SKILL.md" for name in names) != 1:
        raise ValueError("El ZIP debe contener una única skill.")
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    if not text.startswith("---\nname: ai-workspace-setup\n"):
        raise ValueError("Frontmatter inesperado.")
    output = Path(output).expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_STORED) as z:
        for p, rel in files:
            # Stable entry metadata, no filesystem xattrs or user paths.
            info = zipfile.ZipInfo("ai-workspace-setup/" + rel, (2026, 12, 21, 0, 0, 0))
            info.compress_type = zipfile.ZIP_STORED
            info.create_system = 3
            info.external_attr = 0o644 << 16
            z.writestr(info, p.read_bytes() if rel == "references/csharp-quality-profile.xml"
                       else p.read_text(encoding="utf-8").encode("utf-8"))
    with zipfile.ZipFile(output) as z:
        if z.testzip() is not None or set(z.namelist()) != {
            "ai-workspace-setup/" + name for name in names
        }:
            raise ValueError("Error de integridad del ZIP.")
    print(f"Generado: {output} ({len(names)} archivos, {output.stat().st_size} bytes)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=str(ROOT / "dist" / "skill.zip"))
    parser.add_argument("--check", action="store_true", help="Compare reproducible build to downloads/skill.zip")
    a = parser.parse_args()
    package(a.output)
    if a.check and Path(a.output).read_bytes() != (ROOT / "downloads" / "skill.zip").read_bytes():
        parser.exit(1, "ZIP committed differs from reproducible build\n")
