from __future__ import annotations

import unittest
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
MAIN_TEXT = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
AUDIT_TEXT = (SKILL_ROOT / "references/task-experience-audit.md").read_text(encoding="utf-8")
INTERACTION_TEXT = (SKILL_ROOT / "references/interaction-motion.md").read_text(encoding="utf-8")
UPLOAD_TEXT = (SKILL_ROOT / "references/file-drop-upload.md").read_text(encoding="utf-8")


class FileDropUploadGovernanceTests(unittest.TestCase):
    def test_upload_is_reachable_from_local_work_audit_and_direct_manipulation(self) -> None:
        specialist = MAIN_TEXT.split("### 按当前工作使用专业材料", 1)[1].split(
            "## Plan 模式", 1
        )[0]
        self.assertEqual(specialist.count("`references/file-drop-upload.md`"), 1)
        upload_route = next(
            line for line in specialist.splitlines() if "`references/file-drop-upload.md`" in line
        )
        self.assertIn("存在图片／文件导入、正文编辑器、笔记或媒体库任务时", upload_route)
        self.assertIn("包括全面检查中的相关任务", upload_route)
        self.assertIn("读取", upload_route)
        audit = AUDIT_TEXT.split("## 3. 按用户行动检查界面", 1)[1].split(
            "## 4. 需要时补充参考", 1
        )[0]
        self.assertIn("存在图片／文件导入、正文编辑器、笔记或媒体库任务时", audit)
        self.assertIn("核对实际表面与编辑模式的拖拽、上传、插入和保存链", audit)
        manipulation = INTERACTION_TEXT.split("## 3. 连续直接操作", 1)[1].split(
            "## 4. 分开稳定布局", 1
        )[0]
        self.assertIn("本节负责画布等表面的放置预览与提交", manipulation)
        self.assertIn("落点与预览成立不能代替上传、插入和保存完成", manipulation)
        self.assertTrue((SKILL_ROOT / "references/file-drop-upload.md").is_file())

    def test_applicability_does_not_confuse_upload_button_with_file_drag(self) -> None:
        contract = UPLOAD_TEXT.split("## 1. 从用户动作确定接收区域", 1)[0]
        target = UPLOAD_TEXT.split("## 1. 从用户动作确定接收区域", 1)[1].split(
            "## 2. 异步期间保持目标和内容正确", 1
        )[0]
        self.assertIn("按钮能够选文件不能证明拖拽已经实现", contract)
        self.assertIn("没有文件导入任务的界面不为形式新增拖放能力", contract)
        self.assertIn("检查授权也不自动变成实施授权", contract)
        for fragment in (
            "可视编辑、源码编辑、旧 HTML／iframe",
            "拖拽入口与按钮复用已有校验、上传、媒体登记和分组边界",
            "文件、文本、链接和编辑器内部内容拖动",
            "离开、取消和结束后清除",
            "防止文件意外替换页面",
            "重建和卸载后不遗留重复处理",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, target)

    def test_async_insert_keeps_target_anchor_order_and_successful_stage_identity(self) -> None:
        insertion = UPLOAD_TEXT.split("## 2. 异步期间保持目标和内容正确", 1)[1].split(
            "## 3. 上传、保存与离开使用同一待完成状态", 1
        )[0]
        for fragment in (
            "固定文件顺序、目标文档身份、插入位置和媒体分组",
            "不能在上传返回时读取已经变化的当前页面、焦点或分组",
            "正式选区与编辑／撤销边界",
            "上传期间继续输入时，维护可映射的插入锚点",
            "源码模式与可视模式分别证明落点和格式正确",
            "中间文件失败后",
            "明确暂停余项或保留稳定槽位",
            "保留已成功阶段的身份",
            "重试不重复上传、重复登记或重复插入",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, insertion)

    def test_save_and_leave_wait_for_insert_and_keep_failed_intent_until_resolved(self) -> None:
        lifecycle = UPLOAD_TEXT.split("## 3. 上传、保存与离开使用同一待完成状态", 1)[1].split(
            "## 4. 从真实入口检查最终结果", 1
        )[0]
        ordered = (
            "上传与插入都完成后",
            "在取得最终正文快照之前等待或按产品合同明确阻止",
            "失败即使已经结束网络请求，也仍然是未处理的用户意图",
            "只有重试成功或用户明确选择放弃这些文件",
        )
        positions = [lifecycle.index(part) for part in ordered]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("保存、发布和页面切换须消费这项待完成状态", lifecycle)
        self.assertIn("不能把过期回调插入另一个文档", lifecycle)
        self.assertIn("不能声称能在卸载时可靠等待任意异步上传", lifecycle)

    def test_real_drop_upload_persistence_and_reopen_are_separate_from_mock_evidence(self) -> None:
        acceptance = UPLOAD_TEXT.split("## 4. 从真实入口检查最终结果", 1)[1]
        for fragment in (
            "表面 × 模式 × 结果矩阵",
            "中间一张失败后重试或明确放弃",
            "真实上传、媒体存储和活动编辑器",
            "保存或发布并重开由正式消费者读取结果",
            "不要求不存在的模式、其它平台或与改动无关的大型素材",
            "模拟 DataTransfer、直接调用 drop handler、手写上传回执和 mock 上传",
            "不能替代真实文件传输、服务端持久化和保存后消费",
            "工具不能完成真实拖入时，明确该链仍未验证",
            "按钮上传或打包资源里包含处理代码也不能替拖拽取得完整完成资格",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, acceptance)


if __name__ == "__main__":
    unittest.main()
