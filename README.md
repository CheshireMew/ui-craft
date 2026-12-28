<!-- readme-header:start -->

<p align="center">
  <img src="./assets/readme/ui-craft.svg" width="88" alt="UI Craft">
</p>

<h1 align="center">UI Craft</h1>

<p align="center">
  <strong>面向网页、桌面和移动产品的 Agent Skill，用于参考驱动的界面构建、全面审查和交互打磨。</strong>
</p>

<p align="center">
  <strong>中文</strong> · <a href="./README.en.md">English</a> · <a href="./README.ja.md">日本語</a> · <a href="./README.ko.md">한국어</a> | <a href="./SKILL.md">文档</a> | <a href="./CONTRIBUTING.md">贡献</a> | <a href="https://github.com/CheshireMew/ui-craft/issues">反馈</a>
</p>

<p align="center">
  <a href="https://x.com/0xCheshire" title="X"><img src="https://img.shields.io/badge/X-%400xCheshire-000000?logo=x&amp;logoColor=white" alt="X：@0xCheshire"></a>
  <a href="https://t.me/CheshireBTC" title="Telegram"><img src="https://img.shields.io/badge/Telegram-CheshireBTC-26A5E4?logo=telegram&amp;logoColor=white" alt="Telegram：CheshireBTC"></a>
  <a href="https://blog.blacknico.com/" title="Blog"><img src="https://img.shields.io/badge/Blog-blog.blacknico.com-2E7D32?logo=rss&amp;logoColor=white" alt="博客：blog.blacknico.com"></a>
  <a href="https://blacknico.com/" title="Homepage"><img src="https://img.shields.io/badge/Home-blacknico.com-1F6FEB?logo=googlechrome&amp;logoColor=white" alt="个人主页：blacknico.com"></a>
</p>

<p align="center">
  <a href="https://github.com/CheshireMew/ui-craft/stargazers"><img src="https://img.shields.io/github/stars/CheshireMew/ui-craft?style=flat" alt="GitHub Stars"></a>
  <a href="https://github.com/CheshireMew/ui-craft/forks"><img src="https://img.shields.io/github/forks/CheshireMew/ui-craft?style=flat" alt="GitHub Forks"></a>
  <a href="https://github.com/CheshireMew/ui-craft/blob/main/LICENSE"><img src="https://img.shields.io/github/license/CheshireMew/ui-craft?style=flat" alt="Repository License"></a>
</p>

<!-- readme-header:end -->

## 快速开始

在目标项目中运行以下命令。安装工具要求 Node.js 22.20 或更新版本。也可以按你的 Agent 文档，从这个仓库加载 [SKILL.md](SKILL.md) 和随附目录。

```sh
npx skills add CheshireMew/ui-craft --skill ui-craft
```

安装后，在支持 Skill 的 Agent 中打开目标项目并提出一个具体请求。例如，先审查已有界面和主要操作流程：

```text
使用 $ui-craft 全面检查这个项目的界面和主要操作流程。
逐项给出问题、出现的位置、证据、修法和未验证的部分。
```

提供项目目录或可访问的页面入口。截图、录屏和复现步骤有助于定位问题。审查和方案请求会返回建议，实施请求会在你指定的范围内修改项目并核对实际画面和操作。

## 常见任务

| 你想做什么 | 可以这样说 |
| --- | --- |
| 为新界面或整体改版找方向 | 用 `$ui-craft` 找适合这个项目的真实参考，展示画面、链接和可借鉴的部分，等我选定再构建。 |
| 按已选参考实现或重建 | 用 `$ui-craft` 按这个参考实现界面，使用项目的真实内容，运行后检查布局、组件和操作。 |
| 检查或修正局部问题 | 用 `$ui-craft` 检查设置页在窄窗口下的表现，修好弹层裁切，并验证键盘操作。 |
| 统一设计系统 | 用 `$ui-craft` 检查共享组件、主题和设计变量，给出统一方案。 |

## 工作方式

- **参考驱动构建**会展示真实项目或网站的画面、链接、可借鉴之处和重要差异。选定后，Agent 根据参考和项目内容实施，再核对运行结果。
- **全面审查**从相关页面、窗口、面板和弹层走过主要任务，检查布局、文案、交互、反馈和异常恢复，并记录验证过的视口、主题和状态。
- **局部打磨**直接处理指定的问题，沿实际入口复查改动后的画面和操作。已有 `PRODUCT.md` 或 `DESIGN.md` 时，可读取其中的产品定位和设计约定。

## 文档与维护

- [Skill 行为入口](SKILL.md)定义任务范围、工作方式和验收标准。
- [界面审查流程](references/task-experience-audit.md)说明如何覆盖页面、状态和完整操作流程。
- [参考查找方法](references/reference-discovery.md)和[组件规格模板](assets/reference-reconstruction/component-spec.md)可用于从参考走到实现。
- [贡献指南](CONTRIBUTING.md)包含维护约定和本地检查命令。

## 许可与致谢

本项目采用 Mozilla Public License 2.0。界面方法、上下文读取脚本、组件规格和相关测试迁移自 [Project Steward](https://github.com/CheshireMew/project-steward)，沿用原许可。详见 [LICENSE](LICENSE) 和 [NOTICE](NOTICE)。
