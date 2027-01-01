<h1 align="center">
<picture>
  <source media="(max-width: 540px)" srcset="./.github/media/cover-small.png">
  <img width="100%" src="./.github/media/cover.png" alt="JS Equality · HuberyYang Studio">
</picture>
</h1>

<p align="center">Try the same two values under four JavaScript equality rules.</p>

<p align="center"><strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>　　<strong><a href="https://jsequals.huberyyang.site/#/lab">Open playground</a></strong> · <a href="https://jsequals.huberyyang.site/#/">Matrix</a> · <a href="https://jsequals.huberyyang.site/#/cases">Cases</a> · <a href="#development">Development</a></p>

<p align="center"><a href="https://github.com/HuberyYang-Studio/equals-demo/actions/workflows/ci.yml"><img alt="CI · dev" src="https://github.com/HuberyYang-Studio/equals-demo/actions/workflows/ci.yml/badge.svg?branch=dev"></a> <a href="https://jsequals.huberyyang.site/#/"><img alt="PWA · offline" src="https://img.shields.io/badge/PWA-offline-485366?style=flat"></a> <a href="#development"><img alt="Node · 26" src="https://img.shields.io/badge/Node-26-485366?style=flat"></a> <a href="./LICENSE"><img alt="License · MIT" src="https://img.shields.io/badge/license-MIT-c89627?style=flat"></a></p>

## Is 0 equal to false?

```text
0 == false    // true
0 === false   // false
```

In the [playground](https://jsequals.huberyyang.site/#/lab), enter `0` and `false`. Switch from `==` to `===`. The first comparison converts `false` to the number `0`. The second stops as soon as the types differ.

### Which rule should I use?

| Rule          | `0` vs `false` | `NaN` vs `NaN` | `+0` vs `-0` |
| ------------- | :------------: | :------------: | :----------: |
| `==`          |      true      |     false      |     true     |
| `===`         |     false      |     false      |     true     |
| `Object.is`   |     false      |      true      |    false     |
| SameValueZero |     false      |      true      |     true     |

Use `===` to compare values without type conversion. Use `Object.is` when the sign of zero matters. To see why `[NaN].includes(NaN)` returns `true`, look at the SameValueZero row.

## From the table to the playground

### Pick a cell

Select a cell in the [matrix](https://jsequals.huberyyang.site/#/) and switch rules. The matrix starts with 16 of the 27 built-in samples. Use the arrow keys to move and Esc to leave full screen or release a locked selection. On a phone, slide across the grid, move one cell at a time or zoom in.

### Compare two empty objects

The row and column for a given sample refer to the same object. That explains the result on the diagonal. Now enter `{}` on each side of the playground. Each input creates a separate object, so `===` returns `false`.

You can enter JSON primitives, single-level arrays or objects, `undefined`, `NaN`, either infinity and BigInt values. Each input accepts up to 1,024 UTF-16 code units. The parser never executes your input. Cancel an edit to keep the last confirmed pair.

### Try a saved example

Preview a [case](https://jsequals.huberyyang.site/#/cases) before loading it. Your inputs change only when you load the case into the playground.

> **Shared URLs include the values you entered.** Use made-up data when sharing a comparison.

## Offline use

The site remembers your theme, applied matrix samples and mode on this device. Reloading clears the current experiment.

Let the site finish caching on the first visit. You can then reopen it offline. You can defer updates, and the page won’t reload automatically while you’re editing.

To check the production cache locally, run `pnpm build` followed by `pnpm preview`. Open the localhost URL while connected and let the cache fill before going offline.

## Development

Use Node.js 26 and pnpm 11.22.0. Run these commands in the repository root.

```sh
pnpm install --frozen-lockfile
pnpm exec vite
```

Use `pnpm dev` instead of the second command if you want Vite to open a browser.

| Command          | What it checks                                |
| ---------------- | --------------------------------------------- |
| `pnpm lint`      | ESLint                                        |
| `pnpm typecheck` | Vue types                                     |
| `pnpm test`      | Unit and component tests with Vitest          |
| `pnpm build`     | Production build and installation assets      |
| `pnpm verify`    | All four checks above, in order               |
| `pnpm test:e2e`  | The latest build in `dist/`, using Playwright |

Run `pnpm verify` or `pnpm build` before the end-to-end tests. On macOS the tests prefer an installed copy of Chrome. Elsewhere, install Chromium with `pnpm exec playwright install chromium` first. The tests start a local server on port 4178 and stop it when they finish.

CI checks every push and pull request. Manual runs use the same checks. App changes deploy automatically after the checks on `main` pass. README and cover updates skip deployment. Headless tests cover reopening the app offline. Check installation and device-specific behavior on real hardware.

## Source guide

| Entry point                                    | Where to look                                                     |
| ---------------------------------------------- | ----------------------------------------------------------------- |
| [Matrix](src/pages/matrix/MatrixPage.vue)      | Sample selection and grid navigation                              |
| [Playground](src/pages/experiment/LabPage.vue) | Inputs, comparisons and explanations                              |
| [Cases](src/pages/cases/CasesPage.vue)         | Previewing and loading examples                                   |
| [PWA assets](scripts/pwa.mjs)                  | Manifest and 20 pairs of portrait and landscape iOS launch images |

The browser uses the [cat icon](public/logo.svg). Installation icons live in [brand/](brand/). Vite PWA handles offline caching. See the [project log](.docs/progress.md) for test coverage and open checks.

## Credits

The matrix draws on [Dorey’s JavaScript Equality Table](https://github.com/dorey/JavaScript-Equality-Table).

---

[**HuberyYang Studio**](https://github.com/HuberyYang-Studio) · [MIT](./LICENSE) © 2026 [Hubery Yang](https://github.com/Hub-yang)
