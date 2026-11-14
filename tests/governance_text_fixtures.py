from __future__ import annotations

import re
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
MAIN_TEXT = (SKILL_ROOT / 'SKILL.md').read_text(encoding='utf-8')
AGENT_TEXT = (SKILL_ROOT / 'agents/openai.yaml').read_text(encoding='utf-8')

def read(*names):
    return ''.join((SKILL_ROOT / 'references' / name).read_text(encoding='utf-8') for name in names)

IMPLEMENTATION_TEXT = read('implementation-review.md', 'implementation-review-visual-evidence.md')
PRODUCT_EXPERIENCE_TEXT = read('product-experience-governance.md')
DESIGN_METHOD_TEXT = read('design-method.md')
INTERACTION_MOTION_TEXT = read('interaction-motion.md', 'interaction-navigation-and-media-lifecycle.md')
LAYOUT_RESPONSIVE_TEXT = read('layout-responsive.md')
INTERFACE_PROBLEM_TEXT = read('interface-problem-patterns.md')
UX_DESIGN_TEXT = read('ux-design.md')
TASK_EXPERIENCE_TEXT = read('task-experience-audit.md')
