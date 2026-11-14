from __future__ import annotations

import re
import unittest
from pathlib import Path
from governance_text_fixtures import DESIGN_METHOD_TEXT, IMPLEMENTATION_TEXT, UX_DESIGN_TEXT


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


if __name__ == "__main__":
    unittest.main()
