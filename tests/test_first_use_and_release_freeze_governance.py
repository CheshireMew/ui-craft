from __future__ import annotations

import re
import unittest
from pathlib import Path
from governance_text_fixtures import UX_DESIGN_TEXT


class FirstUseAndReleaseFreezeGovernanceTests(unittest.TestCase):

    def test_first_use_detects_before_consenting_to_install(self) -> None:
        ordered = ('只读自动检测与下载、安装、写配置', '完整能力已被可靠发现时直接进入核心任务', '只缺少部分时只提出精确修复项', '完全缺失时提供一次完整安装决定', '无法可靠判断时说明未知')
        positions = [UX_DESIGN_TEXT.index(fragment) for fragment in ordered]
        self.assertEqual(positions, sorted(positions))
        for fragment in ('不得成为主路径中的手工输入', '预计大小、目标位置和取消结果', '由用户在当前产品表面明确确认', '用户取消时不产生安装副作用', '重复启动不再把首次完整诊断当作必经页面', '只返回到对应缺失项的修复路径'):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, UX_DESIGN_TEXT)

    def test_downloadable_catalog_uses_one_identity_and_current_locale(self) -> None:
        for fragment in ('同一稳定资源身份的不同状态和投影', '不依靠显示名或列表位置匹配', '当前语言的本地化元数据', '回退到稳定技术名并明确标记尚未本地化', '目标用户、当前语言、当前产品已有目录和真实用途', '原行动位置直接消费正式任务进度', '列表不在界面中再算一份百分比'):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, UX_DESIGN_TEXT)


if __name__ == "__main__":
    unittest.main()
