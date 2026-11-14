from __future__ import annotations

import re
import unittest
from pathlib import Path
from governance_text_fixtures import IMPLEMENTATION_TEXT


class DurableOperationAndVerificationGovernanceTests(unittest.TestCase):

    def test_visible_actions_and_fresh_evidence_are_required(self) -> None:
        for fragment in ('行动区必须保持可达', '重新查询当前元素', '不能拼接修改前的完整报告与修改后的局部截图', '测试驱动冻结后运行'):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, IMPLEMENTATION_TEXT)

    def test_real_acceptance_uses_low_disruption_inputs(self) -> None:
        for fragment in ('最低扰动输入', '静音或不可听输入'):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, IMPLEMENTATION_TEXT)


if __name__ == "__main__":
    unittest.main()
