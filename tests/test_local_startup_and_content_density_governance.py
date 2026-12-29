from __future__ import annotations

import re
import unittest
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]


def read(relative: str) -> str:
    return (SKILL_ROOT / relative).read_text(encoding="utf-8")


def section(text: str, heading: str) -> str:
    """Read one uniquely owned Markdown section, excluding its next peer."""
    marker = heading + "\n"
    if text.count(marker) != 1:
        raise AssertionError(f"Expected one section: {heading}")
    level = len(heading) - len(heading.lstrip("#"))
    body = text.split(marker, 1)[1]
    following = re.search(rf"^#{{1,{level}}} ", body, re.MULTILINE)
    return body[: following.start()] if following else body


class LocalStartupAndContentDensityTests(unittest.TestCase):

    def test_density_uses_visible_content_and_traces_vertical_space(self) -> None:
        density = section(read('references/layout-responsive.md'), '### 首屏内容与纵向留白检查')
        for boundary in ('首屏需要读到的真实信息', '标题与必要摘要', '已经明确选择的宣传页、作品叙事或沉浸展示', '计算样式与最终矩形', '介绍区内边距与通用区块外边距重复', '外边距折叠和布局上下文', '拥有间距、排版或媒体比例的共享来源', '不通过缩小正文、命中范围、隐藏摘要或裁掉关键图片', '不把一次项目的页头高度、字号或封面比例写成通用阈值', '桌面与窄屏的实际内容视口', '首条标题和摘要的位置', '当前构建和正常入口', '临时覆盖样式只用于诊断', '未验证边界'):
            with self.subTest(boundary=boundary):
                self.assertIn(boundary, density)

    def test_density_route_reaches_plot_geometry_and_the_original_detail_journey(self) -> None:
        local = section(read("SKILL.md"), "### 局部修复与逐项修整")
        route = next(line for line in local.splitlines() if "信息密度低" in line)
        layout = "references/layout-responsive.md"
        review = "references/implementation-review.md"
        for path, title in (
            (layout, "首屏内容与纵向留白检查"),
            (review, "入口迁移与空间调整的连续验收"),
        ):
            self.assertIn(f"({path}#{title})", route)
            section(read(path), f"### {title}")

        density = section(read(layout), "### 首屏内容与纵向留白检查")
        self.assertIn("实际占位", density)
        self.assertIn("(#已有界面的截断与适配修复)", density)
        self.assertIn("(interface-guidelines.md#图表尺度默认值与重置)", density)
        section(read(layout), "### 已有界面的截断与适配修复")
        section(read("references/interface-guidelines.md"), "### 图表尺度、默认值与重置")

        journey = section(read(review), "### 入口迁移与空间调整的连续验收")
        for action, result in (
            ("从摘要打开详情再返回", "摘要之外的已知历史点"),
            ("从摘要打开详情再返回", "原行及滚动位置"),
            ("详情按需加载", "不串入新详情"),
            ("原处放大与还原", "不重跑计算"),
        ):
            with self.subTest(action=action, result=result):
                row = next(line for line in journey.splitlines() if line.startswith(f"| {action} |"))
                self.assertIn(result, row)

    def test_draft_edits_are_distinct_from_submission_and_background_refresh(self) -> None:
        local = section(read("SKILL.md"), "### 局部修复与逐项修整")
        path = "references/page-loading-and-navigation-audit.md"
        route = next(line for line in local.splitlines() if "改参数就清空结果" in line)
        self.assertIn(f"`{path}`", route)
        rules = section(read(path), "## 1. 请求与计算是否在正确时机发生")
        identity = next(row for row in rules.splitlines() if row.startswith("| 输入与结果身份 |"))
        self.assertLess(identity.index("保留上次成功"), identity.index("有效提交后"))
        self.assertIn("实时预览", identity)
        self.assertNotIn("编辑时清除结果", identity)
        checks = section(read(path), "## 3. 用实际场景核对两组清单")
        scenario = next(row for row in checks.splitlines() if row.startswith("| 显式计算后继续编辑 |"))
        self.assertIn("未发起新计算", scenario)
        self.assertIn("结果整组更新", scenario)

    def test_chart_review_checks_the_rendered_state_after_each_action(self) -> None:
        title = "图表缩放、保存与恢复的连续验收"
        local = section(read("SKILL.md"), "### 局部修复与逐项修整")
        self.assertIn(title, local)
        chart = section(read("references/implementation-review.md"), f"### {title}")
        for action, outcome in (
            ("改尺寸与主动换范围", "新范围真正生效"),
            ("时间导航与数据追加", "历史区间不随数组长度漂移"),
            ("预览与主图", "承诺共用的动作"),
            ("多条指标线", "实际绘制"),
        ):
            with self.subTest(action=action):
                row = next(line for line in chart.splitlines() if line.startswith(f"| {action} |"))
                self.assertIn(outcome, row)


if __name__ == "__main__":
    unittest.main()
