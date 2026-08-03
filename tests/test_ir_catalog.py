import unittest
from pathlib import Path

from scripts.build_ir_catalog import CATEGORIES, TOOLS


ROOT = Path(__file__).resolve().parents[1]


class IRCatalogTests(unittest.TestCase):
    def test_catalog_is_curated_and_all_entries_exist(self):
        self.assertGreaterEqual(len(TOOLS), 35)
        self.assertEqual(len({item["name"] for item in TOOLS}), len(TOOLS))
        if not (ROOT / "tools").is_dir():
            self.skipTest("框架源码版不分发第三方工具资产")
        missing = [item["path"] for item in TOOLS if not (ROOT / "tools" / item["path"]).is_file()]
        self.assertEqual(missing, [])

    def test_all_tools_use_declared_response_categories(self):
        self.assertIn("现场处置", CATEGORIES)
        self.assertIn("Linux应急响应", CATEGORIES)
        self.assertTrue(all(item["category"] in CATEGORIES for item in TOOLS))

    def test_dangerous_sysinternals_are_not_catalogued(self):
        blocked = {"psexec", "sdelete", "pskill", "psshutdown", "notmyfault"}
        names = {item["name"].casefold() for item in TOOLS}
        self.assertTrue(blocked.isdisjoint(names))

    def test_collection_tools_have_behavior_warnings(self):
        by_name = {item["name"]: item for item in TOOLS}
        self.assertIn("写入", by_name["NoPTrace Collector"]["description"])
        self.assertIn("大型转储", by_name["DumpIt x64"]["description"])

    def test_psinfo_has_verified_origin_and_safe_command_guide(self):
        psinfo = next(item for item in TOOLS if item["name"] == "PsInfo")
        self.assertIn("Microsoft Sysinternals", psinfo["origin"])
        self.assertIn("learn.microsoft.com", psinfo["official_url"])
        commands = [item["command"] for item in psinfo["command_examples"]]
        self.assertIn("PsInfo64.exe -h", commands)
        self.assertIn("PsInfo64.exe -s", commands)
        self.assertFalse(any(" -p " in value for value in commands))

    def test_first_response_sysinternals_expansion_is_present(self):
        by_name = {item["name"]: item for item in TOOLS}
        expected = {
            "Autorunsc", "LogonSessions", "PsLoggedOn", "Tcpvcon",
            "PipeList", "Streams", "NTFSInfo", "AccessEnum",
        }
        self.assertTrue(expected.issubset(by_name))
        self.assertEqual(by_name["AccessEnum"]["type"], "GUI应用")
        stream_commands = "\n".join(
            entry["command"] for entry in by_name["Streams"]["command_examples"]
        )
        self.assertNotIn(" -d", stream_commands)

    def test_official_forensic_expansion_has_manuals_and_safe_defaults(self):
        by_name = {item["name"]: item for item in TOOLS}
        expected = {
            "Hayabusa", "Volatility 3", "YARA-X", "capa", "FLOSS",
            "MFTECmd", "EvtxECmd", "PECmd", "AmcacheParser",
            "AppCompatCacheParser", "RECmd",
        }
        self.assertTrue(expected.issubset(by_name))
        for name in expected:
            item = by_name[name]
            self.assertIn(item["params"], ("-h", "--help"))
            self.assertTrue(item.get("origin"), name)
            self.assertTrue(item.get("official_url"), name)
            self.assertTrue(item.get("usage_notes"), name)
            self.assertTrue(item.get("command_examples"), name)
        self.assertEqual(by_name["MFTECmd"]["category"], "Windows痕迹取证")


if __name__ == "__main__":
    unittest.main()
