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

if __name__ == "__main__":
    unittest.main()
