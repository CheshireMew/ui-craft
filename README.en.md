<!-- readme-header:start -->

<p align="center">
  <img src="./assets/readme/ui-craft.svg" width="88" alt="UI Craft">
</p>

<h1 align="center">UI Craft</h1>

<p align="center">
  <strong>An Agent Skill for reference-led UI implementation, comprehensive reviews, and interaction polish across web, desktop, and mobile products.</strong>
</p>

<p align="center">
  <a href="./README.md">中文</a> · <strong>English</strong> · <a href="./README.ja.md">日本語</a> · <a href="./README.ko.md">한국어</a> | <a href="./SKILL.md">文档</a> | <a href="./CONTRIBUTING.md">贡献</a> | <a href="https://github.com/CheshireMew/ui-craft/issues">反馈</a>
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

## Quick start

Run the following command in your project. The installer requires Node.js 22.20 or later. You can also follow your agent’s documentation to load [SKILL.md](SKILL.md) and its companion directories from this repository.

```sh
npx skills add CheshireMew/ui-craft --skill ui-craft
```

Open the target project in an agent that supports Skills and give it a specific request. For example, start by reviewing the existing UI and its main workflows.

```text
Use $ui-craft to review this project’s UI and main workflows.
For each issue, give its location, evidence, a proposed fix, and what remains unverified.
```

Provide the project directory or a page the agent can access. Screenshots, recordings, and reproduction steps help it locate issues. Reviews and design proposals return findings and suggestions. Implementation requests modify the agreed scope and check the resulting screens and interactions.

## Common tasks

| Goal | Example request |
| --- | --- |
| Find a direction for a new UI or redesign | Use `$ui-craft` to find suitable real-world references. Show the screens, links, and details worth borrowing. Wait for my choice before building. |
| Implement or reconstruct a chosen reference | Use `$ui-craft` to build this UI from my chosen reference with real project content. Run it and check layout, components, and interactions. |
| Review or fix a specific issue | Use `$ui-craft` to check the settings page in a narrow window, fix the clipped dialog, and verify keyboard operation. |
| Align a design system | Use `$ui-craft` to review shared components, themes, and design tokens and propose how to align them. |

## How it works

- **Reference-led implementation** shows real projects or websites, links, useful details, and important differences. After you choose, the agent builds with your project’s content and checks the running result.
- **Comprehensive review** follows key tasks across relevant pages, windows, panels, and dialogs. It checks layout, copy, interaction, feedback, and recovery, and records the viewports, themes, and states covered.
- **Targeted polish** addresses the requested issue and rechecks the affected screens and interactions through their normal entry points. Existing `PRODUCT.md` and `DESIGN.md` files can provide project and design context.

## Documentation and maintenance

- [Skill instructions](SKILL.md) define scope, workflows, and verification.
- [UI review workflow](references/task-experience-audit.md) covers screens, states, and end-to-end tasks.
- [Reference discovery](references/reference-discovery.md) and the [component specification template](assets/reference-reconstruction/component-spec.md) support reference-led implementation.
- [Contributing](CONTRIBUTING.md) explains maintenance conventions and local checks.

## License and credits

This project uses the Mozilla Public License 2.0. The UI methods, context reader, component specification, and related tests were migrated from [Project Steward](https://github.com/CheshireMew/project-steward) under the same license. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
