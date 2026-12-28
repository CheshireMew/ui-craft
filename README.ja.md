<!-- readme-header:start -->

<p align="center">
  <img src="./assets/readme/ui-craft.svg" width="88" alt="UI Craft">
</p>

<h1 align="center">UI Craft</h1>

<p align="center">
  <strong>Web・デスクトップ・モバイル製品の UI を、実例に沿って実装し、操作フローをレビューし、使い勝手を改善するための Agent Skill です。</strong>
</p>

<p align="center">
  <a href="./README.md">中文</a> · <a href="./README.en.md">English</a> · <strong>日本語</strong> · <a href="./README.ko.md">한국어</a> | <a href="./SKILL.md">文档</a> | <a href="./CONTRIBUTING.md">贡献</a> | <a href="https://github.com/CheshireMew/ui-craft/issues">反馈</a>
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

## クイックスタート

対象プロジェクトで次のコマンドを実行します。インストーラーには Node.js 22.20 以降が必要です。利用するエージェントの手順に従い、このリポジトリから [SKILL.md](SKILL.md) と関連ディレクトリを読み込むこともできます。

```sh
npx skills add CheshireMew/ui-craft --skill ui-craft
```

Skill に対応したエージェントで対象プロジェクトを開き、具体的に依頼します。たとえば、既存の画面と主な操作フローをレビューできます。

```text
$ui-craft を使って、このプロジェクトの UI と主な操作フローをレビューしてください。
問題ごとに、発生箇所、根拠、修正案、未確認の項目を示してください。
```

プロジェクトのディレクトリ、またはアクセス可能なページを指定します。スクリーンショット、画面録画、再現手順があると問題を見つけやすくなります。レビューや設計案の依頼では指摘と提案を返し、実装の依頼では指定範囲を変更して実際の画面と操作を確認します。

## よくある依頼

| 目的 | 依頼例 |
| --- | --- |
| 新規 UI や全面改修の方向性を探す | `$ui-craft` で参考になる実例を探してください。画面、リンク、取り入れたい点を示し、私が選んでから実装してください。 |
| 選んだ実例に沿って実装する | `$ui-craft` で指定した実例をもとに、プロジェクトの実際のコンテンツで UI を作り、起動後にレイアウトと操作を確認してください。 |
| 特定の箇所を確認・修正する | `$ui-craft` で幅の狭いウィンドウの設定画面を確認し、ダイアログのはみ出しを直してキーボード操作も確認してください。 |
| デザインシステムを統一する | `$ui-craft` で共通コンポーネント、テーマ、デザイントークンを調べ、統一案を出してください。 |

## 進め方

- **実例に沿った実装**では、実際のプロジェクトやサイトの画面、リンク、参考になる点と重要な違いを提示します。実例を選んだ後、対象プロジェクトの内容で実装し、動作を確認します。
- **総合レビュー**では、関連するページ、ウィンドウ、パネル、ダイアログで主なタスクを実行します。レイアウト、文言、操作、フィードバック、復旧を確認し、画面幅、テーマ、状態を記録します。
- **部分的な改善**では、指定された問題を修正し、通常の操作経路から画面と動作を再確認します。既存の `PRODUCT.md` や `DESIGN.md` があれば、背景情報として参照できます。

## ドキュメントとメンテナンス

- [Skill の実行手順](SKILL.md)で作業範囲、進め方、検証方法を確認できます。
- [UI レビューの手順](references/task-experience-audit.md)は、画面、状態、操作フローの確認方法を説明します。
- [実例の探し方](references/reference-discovery.md)と[コンポーネント仕様のテンプレート](assets/reference-reconstruction/component-spec.md)を実装に活用できます。
- [コントリビューションガイド](CONTRIBUTING.md)にメンテナンス方針とローカル確認手順があります。

## ライセンスとクレジット

本プロジェクトは Mozilla Public License 2.0 を採用しています。UI の作業手順、コンテキスト読み取りスクリプト、コンポーネント仕様、関連テストは [Project Steward](https://github.com/CheshireMew/project-steward) から移行し、元のライセンスを引き継いでいます。詳細は [LICENSE](LICENSE) と [NOTICE](NOTICE) を参照してください。
