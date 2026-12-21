"""Verify the exact approved profile, its query interface and language scope."""
import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
import tempfile

import csharp_profile as cp


class CSharpProfileTest(unittest.TestCase):
    def test_original_integrity(self):
        self.assertEqual(hashlib.sha256(cp.PROFILE.read_bytes()).hexdigest(),
                         "841c65e517f5f68708fcece8d5d1ae587ee492d4a6ee3eba9a5869c174cc53ef")

    def test_all_rules_and_types(self):
        name, rules = cp.load_profile()
        self.assertEqual(name, "BP_C# V2.0 - 2022")
        result = cp.summary(name, rules)
        self.assertEqual(result["language"], "cs")
        self.assertEqual(result["total"], 254)
        self.assertEqual(result["types"], {"CODE_SMELL": 155, "BUG": 67,
                                          "SECURITY_HOTSPOT": 17, "VULNERABILITY": 15})
        self.assertEqual(result["priorities"], {"MAJOR": 105, "MINOR": 62, "CRITICAL": 57,
                                               "BLOCKER": 29, "INFO": 1})
        self.assertEqual(result["parameterized"], 8)

    def test_parameters_preserved(self):
        _, rules = cp.load_profile()
        expected = {
            "S107": {"max": "7"}, "S110": {"max": "5"}, "S1479": {"maximum": "30"},
            "S2068": {"credentialWords": "password, passwd, pwd, passphrase"},
            "S2342": {"format": "^([A-Z]{1,3}[a-z0-9]+)*([A-Z]{2})?$",
                      "flagsAttributeFormat": "^([A-Z]{1,3}[a-z0-9]+)*([A-Z]{2})?s$"},
            "S2436": {"max": "2", "maxMethod": "3"},
            "S3776": {"threshold": "15", "propertyThreshold": "3"},
            "S5693": {"fileUploadSizeLimit": "8000000"},
        }
        self.assertEqual({k: r["parameters"] for k, r in rules.items() if r["parameters"]}, expected)

    def test_language_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "profile.xml"
            p.write_text('<profile><language>py</language><rules/></profile>', encoding="utf-8")
            with patch.object(cp, "PROFILE", p), self.assertRaises(ValueError):
                cp.load_profile()

    def test_cli_filters_and_unknown(self):
        script = str(Path(cp.__file__))
        for args, count in [(["--rule", "S107", "--rule", "csharpsquid:S3776"], 2),
                            (["--priority", "BLOCKER"], 29),
                            (["--type", "SECURITY_HOTSPOT"], 17)]:
            run = subprocess.run([sys.executable, script] + args, capture_output=True, text=True, check=True)
            self.assertEqual(len(json.loads(run.stdout)), count)
        unknown = subprocess.run([sys.executable, script, "--rule", "S99999999"],
                                 capture_output=True, text=True)
        self.assertNotEqual(unknown.returncode, 0)

    def test_no_xml_entities(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "profile.xml"
            p.write_text('<!DOCTYPE profile [<!ENTITY x "sample">]><profile/>', encoding="utf-8")
            with patch.object(cp, "PROFILE", p), self.assertRaises(ValueError):
                cp.load_profile()


if __name__ == "__main__":
    unittest.main()
