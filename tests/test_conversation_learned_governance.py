from __future__ import annotations

import re
import unittest
from pathlib import Path
from governance_text_fixtures import MAIN_TEXT, PRODUCT_EXPERIENCE_TEXT, TASK_EXPERIENCE_TEXT


class ConversationLearnedGovernanceTests(unittest.TestCase):

    def test_behavior_baseline_separates_intent_current_state_and_history(self) -> None:
        self.assertIn('不在产品体验路径另建一套来源真源', PRODUCT_EXPERIENCE_TEXT)

    def test_comprehensive_ui_audit_uses_surface_and_journey_inventories(self) -> None:
        self.assertIn('无需先找参考、选择风格或进入改版', TASK_EXPERIENCE_TEXT)
        self.assertIn('直接全面检查已有项目的界面与完整使用流程', TASK_EXPERIENCE_TEXT)
        ui_section = TASK_EXPERIENCE_TEXT.split('## 7. 审计用户界面与完整体验', 1)[1].split('## 8. 审计性能、资源与规模', 1)[0]
        for owner in ('product-experience-governance.md', 'ux-design.md', 'interface-experience-quality.md', 'implementation-review.md'):
            self.assertIn('references/' + owner, MAIN_TEXT)
        for fragment in ('后端、CLI 和库项目不检查不存在的 GUI', '仍审计各自真实入口的可发现性、反馈、错误理解和完整用户旅程', '全部窗口、页面、延迟面板、菜单、对话框、覆盖层', '逐项绑定到顶层窗口创建者', '外壳证据身份', '只有 `content-only` 截图', '界面维度最多标为部分审查', '不能由其它窗口或测试代为背书', '从首次启动到核心结果建立用户旅程清单', '初始、空、加载、进行中、成功、失败、禁用、离线、取消和恢复状态', '鼠标、触摸、键盘、快捷键和焦点顺序', '截图必须实际打开并按目标显示比例检查', '审查覆盖仍可完成', '视觉高级感、真实交互和运行状态只能标为待运行验证'):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, ui_section)


if __name__ == "__main__":
    unittest.main()
