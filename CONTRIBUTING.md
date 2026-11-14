# 贡献指南 · Contributing

报告问题时，请附上触发 Skill 的原始请求、相关项目环境、预期行为和可复现的实际结果。涉及界面时，可以提供已脱敏的截图或录屏。[提交 Issue](https://github.com/CheshireMew/ui-craft/issues/new)

修改入口或任务路由时更新 `SKILL.md`，专项做法放入相应的 `references/` 文件。公开使用方式发生变化时同步更新三份 README。将会话记录、运行数据和临时审查图片放在已忽略的 `artifacts/` 目录中。

When reporting an issue, include the original prompt, the relevant project environment, the expected behavior, and steps to reproduce what actually happened. For UI issues, attach a redacted screenshot or recording if helpful. [Open an issue](https://github.com/CheshireMew/ui-craft/issues/new)

Update `SKILL.md` when changing an entry point or workflow selection. Keep task-specific guidance in the corresponding `references/` file. Update all three READMEs when public usage changes. Keep session records, runtime data, and temporary review images in the ignored `artifacts/` directory.

## 本地检查 · Local checks

在仓库根目录运行现有测试。上下文脚本的测试需要 Node.js。

Run the existing tests from the repository root. The context reader tests require Node.js.

```sh
python -m unittest discover -s tests
```
