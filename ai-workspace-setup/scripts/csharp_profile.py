#!/usr/bin/env python3
"""Read the bundled C# Sonar profile without network, installation or writes."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

PROFILE = Path(__file__).resolve().parent.parent / "references" / "csharp-quality-profile.xml"
TYPES = {"CODE_SMELL", "BUG", "SECURITY_HOTSPOT", "VULNERABILITY"}
PRIORITIES = {"BLOCKER", "CRITICAL", "MAJOR", "MINOR", "INFO"}


def load_profile():
    raw = PROFILE.read_bytes()
    if len(raw) > 1024 * 1024 or b"<!DOCTYPE" in raw.upper() or b"<!ENTITY" in raw.upper():
        raise ValueError("XML no permitido")
    root = ET.fromstring(raw)
    if root.tag != "profile" or root.findtext("language") != "cs":
        raise ValueError("El perfil debe ser exclusivamente C#")
    rules = {}
    for node in root.findall("./rules/rule"):
        key = node.findtext("key")
        kind = node.findtext("type")
        priority = node.findtext("priority")
        if (not key or not re.fullmatch(r"S[0-9]+", key) or key in rules
                or node.findtext("repositoryKey") != "csharpsquid"
                or kind not in TYPES or priority not in PRIORITIES):
            raise ValueError("Regla inválida o duplicada")
        parameters = {}
        for param in node.findall("./parameters/parameter"):
            name, value = param.findtext("key"), param.findtext("value")
            if not name or value is None or name in parameters:
                raise ValueError("Parámetro inválido o duplicado")
            parameters[name] = value
        rules[key] = {"key": key, "repository": "csharpsquid", "type": kind,
                      "priority": priority, "parameters": parameters,
                      "impacts": [{"quality": x.findtext("softwareQuality"),
                                   "severity": x.findtext("severity")}
                                  for x in node.findall("./impacts/impact")]}
    if not rules:
        raise ValueError("Perfil vacío")
    return root.findtext("name"), rules


def summary(name, rules):
    return {"name": name, "language": "cs", "total": len(rules),
            "types": dict(Counter(r["type"] for r in rules.values())),
            "priorities": dict(Counter(r["priority"] for r in rules.values())),
            "parameterized": sum(bool(r["parameters"]) for r in rules.values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rule", action="append", help="ID, por ejemplo S3776; repetible")
    parser.add_argument("--priority", choices=sorted(PRIORITIES))
    parser.add_argument("--type", choices=sorted(TYPES))
    args = parser.parse_args()
    try:
        name, rules = load_profile()
        if args.rule:
            wanted = [key.upper().removeprefix("CSHARPSQUID:") for key in args.rule]
            if any(key not in rules for key in wanted):
                raise ValueError("Regla ausente del perfil C#")
        else:
            wanted = list(rules)
        if args.rule or args.priority or args.type:
            result = [rules[k] for k in wanted
                      if (not args.priority or rules[k]["priority"] == args.priority)
                      and (not args.type or rules[k]["type"] == args.type)]
        else:
            result = summary(name, rules)
        print(json.dumps(result, ensure_ascii=True, indent=2))
        return 0
    except (OSError, ET.ParseError, ValueError) as exc:
        parser.exit(1, f"Perfil C# no disponible: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
