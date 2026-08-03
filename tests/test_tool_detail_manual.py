import os
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtWidgets import QApplication

from widgets import ToolDetailDrawer, format_command_examples, normalize_command_examples


class ToolDetailManualTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_command_examples_ignore_empty_items_and_format_notes(self):
        raw = [
            {"label": "本机", "command": "PsInfo64.exe", "note": "只读"},
            {"command": ""},
            "PsInfo64.exe -h",
        ]
        normalized = normalize_command_examples(raw)
        self.assertEqual(len(normalized), 2)
        text = format_command_examples(raw)
        self.assertIn("01  本机", text)
        self.assertIn("提示：只读", text)
        self.assertIn("PsInfo64.exe -h", text)

    def test_drawer_shows_origin_commands_and_copies_only_commands(self):
        drawer = ToolDetailDrawer(r"C:\IRTools")
        tool = {
            "name": "PsInfo",
            "category": "信息采集",
            "type": "命令行",
            "path": "/tools/response_pack/SysinternalsSuite/PsInfo64.exe",
            "description": "查看系统信息。",
            "origin": "Microsoft Sysinternals Suite",
            "official_url": "https://learn.microsoft.com/sysinternals/downloads/psinfo",
            "usage_notes": "不要保存明文密码。",
            "tags": ["Sysinternals"],
            "command_examples": [
                {"label": "本机", "command": "PsInfo64.exe"},
                {"label": "热修复", "command": "PsInfo64.exe -h"},
            ],
        }
        drawer.set_tool(tool, {"count": 1, "last_used": 0, "templates": {}})
        self.assertIn("Microsoft Sysinternals", drawer.origin.text())
        self.assertFalse(drawer.commands.isHidden())
        self.assertIn("PsInfo64.exe -h", drawer.commands.toPlainText())
        self.assertIn("官方资料", drawer.intel.toPlainText())
        drawer.copy_commands()
        self.assertEqual(
            QApplication.clipboard().text(),
            "PsInfo64.exe\nPsInfo64.exe -h",
        )
        drawer.deleteLater()


if __name__ == "__main__":
    unittest.main()
