from __future__ import annotations

import re
import unittest
from pathlib import Path
from governance_text_fixtures import (
    DESIGN_METHOD_TEXT, IMPLEMENTATION_TEXT, UX_DESIGN_TEXT,
    SKILL_ROOT, MAIN_TEXT, LAYOUT_RESPONSIVE_TEXT,
)


def named_section(text: str, heading: str) -> str:
    return re.split(r"\n#{1,3} ", text.split(heading, 1)[1], maxsplit=1)[0]


class BoundaryAndVerificationGovernanceTests(unittest.TestCase):

    def assertContains(self, text: str, fragments: tuple[str, ...]) -> None:
        for fragment in fragments:
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, text)

    def test_long_ordered_content_separates_access_intents_before_replacement(self) -> None:
        for fragment in ('长期有序内容先拆分访问意图', '连续追溯、定点跳转、查询与筛选以及人为分组', '不能因为新增一种访问方式就静默退出另一种', '目标平台上的自然输入与即时反馈', '首次用户可发现的备用入口', '哪些入口共享同一结果，哪些必须并存', '现有入口的保留、移动或退出依据', '只有用户结果已经明确退出', '后台复用同一查询或新入口看起来更强'):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, UX_DESIGN_TEXT)

    def test_design_selects_the_object_presentation_archetype_before_styling(self) -> None:
        ordered = ('当前界面是否服务正确的用户结果与旅程阶段', '内容是否使用适合识别、比较和操作的基本形态', '排版、色彩、组件和互动是否加强前述关系')
        positions = [DESIGN_METHOD_TEXT.index(fragment) for fragment in ordered]
        self.assertEqual(positions, sorted(positions))
        for fragment in ('核心对象的主要识别线索与呈现原型', '进入比例、密度和视觉皮肤前', '文字、数值、状态、图像还是时间内容', '真实内容的正式生产者和消费者', '所选原型和不采用其它原型的理由', '状态行适合持续扫描状态', '缩略图或封面卡片适合依靠视觉内容识别、选择和重开对象', '这些原型是任务与内容关系', '先确认正式预览来源能够进入最终组件', '把旧行机械排进网格都没有解决结构问题'):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, DESIGN_METHOD_TEXT)

    def test_canvas_sampling_and_playback_have_separate_visual_evidence(self) -> None:
        self.assertContains(IMPLEMENTATION_TEXT, ('不能用任意固定像素证明内容存在', '产品合同明确保证该坐标始终由目标内容占据', '支撑区域或完整画布', '同一条受所有者控制的渲染与捕获边界', '透明或背景、内容存在、姿态或状态差异和自主连续播放', '不能代替运行时生命周期与连续播放证据', '模态遮罩、非模态提示和带行动通知', '卡片外的透明或布局范围不得遮住底层操作', '普通和窄视口'))

    def test_high_cardinality_ui_limits_consumer_fanout_and_stale_writes(self) -> None:
        self.assertContains(IMPLEMENTATION_TEXT, ('代表性对象规模、首屏 / 活动对象数与关键操作耗时', '打开到首个稳定画面、选择、编辑并持久化', '应用启动、第一次访问、离开后再次访问和关闭', '后台已经写入的其它字段保持不变'))

    def test_reference_features_require_target_object_and_entry_evidence(self) -> None:
        for fragment in ('功能先归入用户对象，再决定入口层级', '获取渠道、文件格式、供应商、生成方式和外部协议', '通过现有统一入口、对象内行动或次级入口进入', '主导航、主要按钮和独立工作区只服务独立且反复发生的用户结果', '不由实现复杂度、来源功能数量或参考界面替用户决定'):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, UX_DESIGN_TEXT)
        for fragment in ('自动化能够定位控件、几何没有裁切、界面矩阵通过', '不能证明入口层级正确'):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, IMPLEMENTATION_TEXT)

    def test_chart_icon_and_surface_feedback_reaches_applicable_methods(self) -> None:
        route = named_section(MAIN_TEXT, "### 局部修复与逐项修整")
        for reference in (
            "interface-guidelines.md", "interface-polish-checks.md",
            "layout-responsive.md", "implementation-review-visual-evidence.md",
        ):
            self.assertIn("references/" + reference, route)
            self.assertTrue((SKILL_ROOT / "references" / reference).is_file())
        self.assertContains(route, (
            "图表数据符号太小、重置回旧视图", "图标粗重、比例失衡或来源不对",
            "同一弹窗切换内容或同一工具切换模式", "普通列表不增加图表专项",
            "只调整线宽不自动更换图标库或框架",
        ))

    def test_chart_defaults_have_one_owner_and_visible_review_consumers(self) -> None:
        heading = "### 图表尺度、默认值与重置"
        owners = [path.name for path in (SKILL_ROOT / "references").glob("*.md")
                  if heading in path.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(owners, ["interface-guidelines.md"])
        guidelines = (SKILL_ROOT / "references/interface-guidelines.md").read_text(encoding="utf-8")
        contract = named_section(guidelines, heading)
        self.assertContains(contract, (
            "实际实体宽度、间隔、可见数量、纵轴范围", "时间范围与整页缩放",
            "出厂默认、当前状态、用户显式自定义及旧保存状态",
            "新建、绘制预览、提交后的对象和样式面板",
            "不能仅因保存值恰好等于旧默认", "等价重置入口",
            "历史数据到达、布局切换和保存恢复", "独立范围动作",
            "初始默认和用户自定义两种状态",
        ))
        polish = (SKILL_ROOT / "references/interface-polish-checks.md").read_text(encoding="utf-8")
        self.assertIn("interface-guidelines.md#图表尺度默认值与重置", polish)
        self.assertIn("implementation-review-visual-evidence.md", contract)

    def test_icon_family_checks_final_stroke_and_separates_brand_assets(self) -> None:
        guidelines = (SKILL_ROOT / "references/interface-guidelines.md").read_text(encoding="utf-8")
        icons = guidelines.split("图标是独立的视觉组件家族", 1)[1].split("颜色先定义", 1)[0]
        self.assertContains(icons, (
            "当前技术栈可用的成熟图标来源", "优先复用同一家族",
            "局部视觉问题升级成安装新库或框架迁移", "最终计算样式",
            "实际宽高", "stroke-width", "修正越界的样式来源",
            "按钮命中范围分别判断", "品牌或资产标志不套用",
            "正式资源身份、原始比例、透明边距", "项目正式边界负责",
        ))
        polish = (SKILL_ROOT / "references/interface-polish-checks.md").read_text(encoding="utf-8")
        row = next(line for line in polish.splitlines() if line.startswith("| 图标线条与来源 |"))
        self.assertIn("interface-guidelines.md#5-排版色彩和表面", row)

    def test_surface_switching_keeps_geometry_without_fixing_every_popup_height(self) -> None:
        heading = "### 同一工作表面的切换与稳定"
        contract = named_section(LAYOUT_RESPONSIVE_TEXT, heading)
        self.assertContains(contract, (
            "页签、分类、收藏、空结果、加载或错误", "不能只设置最大高度",
            "宽高、位置、内部滚动和关键行动", "低高度窗口",
            "不把稳定工作区推广为所有弹层统一定高",
            "相邻锚点、拖动后位置", "共享位置状态到达各模式",
            "退出旧容器、固定高度、分隔与占位", "实际往返后比较主内容尺寸与工具位置",
        ))
        polish = (SKILL_ROOT / "references/interface-polish-checks.md").read_text(encoding="utf-8")
        self.assertIn("layout-responsive.md#同一工作表面的切换与稳定", polish)

    def test_line_join_review_preserves_data_and_checks_affected_renderers(self) -> None:
        guidelines = (SKILL_ROOT / "references/interface-guidelines.md").read_text(encoding="utf-8")
        contract = named_section(guidelines, "### 图表尺度、默认值与重置")
        self.assertContains(contract, (
            "真实数据点样式、分段变色或断点与渲染叠加",
            "数据、位置、颜色、透明度、线宽和有意断点", "关闭已承诺的渲染能力",
        ))
        visual = (SKILL_ROOT / "references/implementation-review-visual-evidence.md").read_text(encoding="utf-8")
        evidence = named_section(visual, "### 空间对象按视角与状态矩阵验收")
        self.assertContains(evidence, (
            "interface-guidelines.md", "最终计算样式与实际图形",
            "等价重置入口实际往返", "实际存在且受影响的 Canvas、WebGL、SVG 或图片导出",
            "连续段、变色段和真实断点", "不为普通图表新增后端、导出或无关设备矩阵",
        ))


if __name__ == "__main__":
    unittest.main()
