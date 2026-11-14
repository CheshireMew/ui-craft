from __future__ import annotations

import re
import unittest
from pathlib import Path
from governance_text_fixtures import IMPLEMENTATION_TEXT


class DesktopWindowTopologyAndEntryGovernanceTests(unittest.TestCase):

    def test_preview_evidence_rejects_wrong_or_information_free_frames(self) -> None:
        for fragment in ('请求的稳定来源身份、实际捕获或解码来源和画面信息内容', '黑屏、纯色、陈旧帧或错误对象', '准确来源不可得时显示明确的不可用状态', '不能用可能被遮挡、属于其它窗口或其它显示器的桌面像素冒充目标预览'):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, IMPLEMENTATION_TEXT)


if __name__ == "__main__":
    unittest.main()
