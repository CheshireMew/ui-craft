<!-- readme-header:start -->

<p align="center">
  <img src="./assets/readme/ui-craft.svg" width="88" alt="UI Craft">
</p>

<h1 align="center">UI Craft</h1>

<p align="center">
  <strong>웹, 데스크톱, 모바일 제품에서 참고 사례를 바탕으로 UI를 구현하고, 전반을 검토하고, 상호작용을 다듬는 에이전트 스킬입니다.</strong>
</p>

<p align="center">
  <a href="./README.md">中文</a> · <a href="./README.en.md">English</a> · <a href="./README.ja.md">日本語</a> · <strong>한국어</strong> | <a href="./SKILL.md">문서</a> | <a href="./CONTRIBUTING.md">기여</a> | <a href="https://github.com/CheshireMew/ui-craft/issues">피드백</a>
</p>

<p align="center">
  <a href="https://x.com/0xCheshire" title="X"><img src="https://img.shields.io/badge/X-%400xCheshire-000000?logo=x&amp;logoColor=white" alt="X：@0xCheshire"></a>
  <a href="https://t.me/CheshireBTC" title="Telegram"><img src="https://img.shields.io/badge/Telegram-CheshireBTC-26A5E4?logo=telegram&amp;logoColor=white" alt="Telegram：CheshireBTC"></a>
  <a href="https://blog.blacknico.com/" title="Blog"><img src="https://img.shields.io/badge/Blog-blog.blacknico.com-2E7D32?logo=rss&amp;logoColor=white" alt="블로그：blog.blacknico.com"></a>
  <a href="https://blacknico.com/" title="Homepage"><img src="https://img.shields.io/badge/Home-blacknico.com-1F6FEB?logo=googlechrome&amp;logoColor=white" alt="홈페이지：blacknico.com"></a>
</p>

<p align="center">
  <a href="https://github.com/CheshireMew/ui-craft/stargazers"><img src="https://img.shields.io/github/stars/CheshireMew/ui-craft?style=flat" alt="GitHub Stars"></a>
  <a href="https://github.com/CheshireMew/ui-craft/forks"><img src="https://img.shields.io/github/forks/CheshireMew/ui-craft?style=flat" alt="GitHub Forks"></a>
  <a href="https://github.com/CheshireMew/ui-craft/blob/main/LICENSE"><img src="https://img.shields.io/github/license/CheshireMew/ui-craft?style=flat" alt="Repository License"></a>
</p>

<!-- readme-header:end -->

## 빠른 시작

대상 프로젝트에서 다음 명령을 실행하세요. 설치 도구에는 Node.js 22.20 이상이 필요합니다. 에이전트 문서에 따라 이 저장소에서 [SKILL.md](SKILL.md)와 함께 제공되는 디렉터리를 불러와도 됩니다.

```sh
npx skills add CheshireMew/ui-craft --skill ui-craft
```

설치한 다음 스킬을 지원하는 에이전트에서 대상 프로젝트를 열고 구체적으로 요청하세요. 먼저 기존 UI와 주요 사용 흐름을 점검하는 예입니다.

```text
$ui-craft로 이 프로젝트의 UI와 주요 사용 흐름을 종합적으로 점검해 줘.
문제별로 발생 위치, 근거, 수정 방법과 아직 검증하지 않은 부분을 알려 줘.
```

프로젝트 디렉터리나 접근 가능한 페이지 주소를 제공하세요. 스크린샷, 화면 녹화와 재현 단계가 있으면 문제 파악에 도움이 됩니다. 검토나 계획을 요청하면 제안 사항을 돌려줍니다. 구현을 요청하면 지정한 범위에서 프로젝트를 수정하고 실제 화면과 동작을 확인합니다.

## 자주 하는 작업

| 목표 | 요청 예시 |
| --- | --- |
| 새 UI나 전면 개편 방향 찾기 | `$ui-craft`로 이 프로젝트에 맞는 실제 사례를 찾아 화면, 링크, 참고할 부분을 보여 줘. 내가 선택한 뒤에 구현해 줘. |
| 선택한 사례를 바탕으로 구현하거나 재구성 | `$ui-craft`로 이 사례에 맞춰 프로젝트의 실제 콘텐츠로 UI를 구현하고 실행한 뒤 레이아웃, 컴포넌트와 동작을 확인해 줘. |
| 특정 문제 확인 또는 수정 | `$ui-craft`로 창이 좁을 때 설정 페이지를 점검하고 팝업이 잘리는 문제를 수정한 뒤 키보드 조작도 검증해 줘. |
| 디자인 시스템 통일 | `$ui-craft`로 공통 컴포넌트, 테마와 디자인 변수를 검토하고 통일 방안을 제안해 줘. |

## 작업 방식

- **참고 사례 기반 구현**은 실제 프로젝트나 웹사이트의 화면, 링크, 참고할 요소와 중요한 차이를 보여 줍니다. 사례를 선택하면 에이전트가 해당 사례와 프로젝트 콘텐츠에 맞춰 구현하고 실행 결과를 확인합니다.
- **종합 검토**는 관련 페이지, 창, 패널과 팝업에서 주요 작업을 따라가며 레이아웃, 문구, 상호작용, 피드백, 오류 복구를 확인하고 검증한 화면 크기, 테마와 상태를 기록합니다.
- **부분 개선**은 지정한 문제를 직접 처리하고 실제 진입 경로에서 변경된 화면과 동작을 다시 확인합니다. `PRODUCT.md`나 `DESIGN.md`가 있다면 제품의 목적과 디자인 규칙을 참고할 수 있습니다.

## 문서와 유지 관리

- [스킬 지침](SKILL.md)에서 작업 범위와 방식, 검수 기준을 정의합니다.
- [UI 검토 절차](references/task-experience-audit.md)에서 페이지, 상태, 전체 사용 흐름을 살피는 방법을 설명합니다.
- [참고 사례 찾기](references/reference-discovery.md)와 [컴포넌트 명세 템플릿](assets/reference-reconstruction/component-spec.md)은 사례 분석부터 구현까지 활용할 수 있습니다.
- [기여 가이드](CONTRIBUTING.md)에는 유지 관리 규칙과 로컬 검사 명령이 있습니다.

## 라이선스와 감사의 글

이 프로젝트에는 Mozilla Public License 2.0이 적용됩니다. UI 작업 방법, 맥락을 읽는 스크립트, 컴포넌트 명세와 관련 테스트는 [Project Steward](https://github.com/CheshireMew/project-steward)에서 옮겨 왔으며 원래 라이선스를 유지합니다. 자세한 내용은 [LICENSE](LICENSE)와 [NOTICE](NOTICE)를 참조하세요.
