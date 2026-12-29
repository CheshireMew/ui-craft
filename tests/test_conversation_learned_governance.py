from __future__ import annotations

import re
import unittest
from pathlib import Path
from governance_text_fixtures import MAIN_TEXT, PRODUCT_EXPERIENCE_TEXT, TASK_EXPERIENCE_TEXT, SKILL_ROOT, UX_DESIGN_TEXT


class ConversationLearnedGovernanceTests(unittest.TestCase):

    def test_content_workflow_rules_have_one_owner_and_reachable_cases(self) -> None:
        references = SKILL_ROOT / 'references'
        review = (references / 'implementation-review.md').read_text(encoding='utf-8')
        polish = (references / 'interface-polish-checks.md').read_text(encoding='utf-8')
        for heading in ('从内容推荐类型和名称', '保存版本与应用实例', '多视图条件与个人偏好'):
            owners = [p.name for p in references.glob('*.md')
                      if '### ' + heading in p.read_text(encoding='utf-8').splitlines()]
            self.assertEqual(owners, ['interface-guidelines.md'])
            self.assertIn('interface-guidelines.md#' + heading, review)
        for heading in ('内容编辑与应用的连续验收', '个人设置与多视图的连续验收'):
            self.assertIn('implementation-review.md#' + heading, polish)
        cases = review.split('### 内容编辑与应用的连续验收', 1)[1].split('\n### ', 1)[0]
        for case in ('从内容确定类型', '推荐名称由用户确认', '同一文档重复应用',
                     '更新失败与再次尝试', '独立对象与主动新增'):
            self.assertIn('| ' + case + ' |', cases)

    def test_settings_cases_distinguish_shared_preferences_and_cold_restore(self) -> None:
        references = SKILL_ROOT / 'references'
        rules = (references / 'interface-guidelines.md').read_text(encoding='utf-8')
        scope = rules.split('### 多视图条件与个人偏好', 1)[1].split('\n### ', 1)[0]
        self.assertIn('不一律全局同步', scope)
        self.assertIn('多条配置保留各自身份与顺序', scope)
        self.assertIn('读取旧布局、打开设置或取消预览，不构成修改个人偏好的操作', scope)
        review = (references / 'implementation-review.md').read_text(encoding='utf-8')
        cases = review.split('### 个人设置与多视图的连续验收', 1)[1].split('\n### ', 1)[0]
        for case in ('个人习惯与独立条件', '多条配置与取消预览', '实际关闭后恢复',
                     '旧布局与初始化读取', '关闭活动与非活动视图', '缩减布局与重开'):
            self.assertIn('| ' + case + ' |', cases)
        self.assertIn('防抖尚未到期', cases)
        self.assertIn('新应用进程或新浏览器会话', cases)
        self.assertIn('不新建默认视图冒充幸存者', cases)

    def test_dense_markers_require_provenance_before_cleanup(self) -> None:
        polish = (SKILL_ROOT / 'references/interface-polish-checks.md').read_text(encoding='utf-8')
        row = next(line for line in polish.splitlines() if line.startswith('| 浮层与默认标记 |'))
        self.assertIn('区分个人记录与计算信号', row)
        self.assertIn('不据此清除真实记录', row)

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


    def test_object_management_has_one_owner_and_active_audit_consumers(self) -> None:
        heading = '### 对象管理与结束规则'
        owners = [
            path.name for path in (SKILL_ROOT / 'references').glob('*.md')
            if heading in path.read_text(encoding='utf-8').splitlines()
        ]
        self.assertEqual(owners, ['ux-design.md'])
        rules = UX_DESIGN_TEXT.split(heading, 1)[1].split('\n### ', 1)[0]
        self.assertIn('只读预设、派生结果', rules)
        self.assertIn('长期成果也不能因一次任务完成就自动删除', rules)
        self.assertIn('不能把防止意外复活变成禁止用户恢复', rules)
        route = MAIN_TEXT.split('### 局部修复与逐项修整', 1)[1].split('### 按当前工作使用专业材料', 1)[0]
        self.assertIn('用户保存的对象、一次性或重复规则', route)
        self.assertIn('references/ux-design.md', route)
        target = 'ux-design.md#对象管理与结束规则'
        for name in ('task-experience-audit.md', 'interface-polish-checks.md', 'implementation-review.md'):
            with self.subTest(consumer=name):
                self.assertIn(target, (SKILL_ROOT / 'references' / name).read_text(encoding='utf-8'))
        review = (SKILL_ROOT / 'references/implementation-review.md').read_text(encoding='utf-8')
        cases = review.split('### 对象管理与结束后的连续验收', 1)[1].split('\n### ', 1)[0]
        for scenario in ('保存对象的日常管理', '一次性与重复对象', '当前项与最后一项', '等待中的写入与显式恢复'):
            self.assertIn('| ' + scenario + ' |', cases)
        for name in ('task-experience-audit.md', 'interface-polish-checks.md'):
            self.assertIn('implementation-review.md#对象管理与结束后的连续验收', (SKILL_ROOT / 'references' / name).read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main()
