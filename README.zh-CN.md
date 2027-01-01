<h1 align="center">
<picture>
  <source media="(max-width: 540px)" srcset="./.github/media/cover-small.png">
  <img width="100%" src="./.github/media/cover.png" alt="JS Equality · HuberyYang Studio">
</picture>
</h1>

<p align="center">输入两个值，看看 JavaScript 的四种判等规则分别给出什么结果。</p>

<p align="center"><a href="./README.md">English</a> · <strong>简体中文</strong>　　<strong><a href="https://jsequals.huberyyang.site/#/lab">判等实验</a></strong> · <a href="https://jsequals.huberyyang.site/#/">矩阵</a> · <a href="https://jsequals.huberyyang.site/#/cases">案例</a> · <a href="#开发与验证">开发</a></p>

<p align="center"><a href="https://github.com/HuberyYang-Studio/equals-demo/actions/workflows/ci.yml"><img alt="CI · dev" src="https://github.com/HuberyYang-Studio/equals-demo/actions/workflows/ci.yml/badge.svg?branch=dev"></a> <a href="https://jsequals.huberyyang.site/#/"><img alt="PWA · offline" src="https://img.shields.io/badge/PWA-offline-485366?style=flat"></a> <a href="#开发与验证"><img alt="Node · 26" src="https://img.shields.io/badge/Node-26-485366?style=flat"></a> <a href="./LICENSE"><img alt="License · MIT" src="https://img.shields.io/badge/license-MIT-c89627?style=flat"></a></p>

## 0 和 false 相等吗？

```text
0 == false    // true
0 === false   // false
```

在[判等实验](https://jsequals.huberyyang.site/#/lab)里输入 `0` 和 `false`，把 `==` 换成 `===`。前者先把 `false` 转成数字 `0`，后者发现两边类型不同就返回 `false`。

### 该用哪种规则？

| 规则          | `0` 和 `false` | 两个 `NaN` | `+0` 和 `-0` |
| ------------- | :------------: | :--------: | :----------: |
| `==`          |      true      |   false    |     true     |
| `===`         |     false      |   false    |     true     |
| `Object.is`   |     false      |    true    |    false     |
| SameValueZero |     false      |    true    |     true     |

想避免类型转换，用 `===`。需要区分正零和负零，用 `Object.is`。数组的 `includes` 采用 SameValueZero 规则，所以 `[NaN].includes(NaN)` 返回 `true`。

## 从矩阵到实验

### 找到意外的结果

打开[判等矩阵](https://jsequals.huberyyang.site/#/)，先选一格，再切换规则。矩阵内置 27 个样本，默认展示 16 个。可以用方向键移动，用 Esc 退出全屏或取消锁定。手机上支持滑动选格、单步调整和放大。

### 试试两个看起来一样的对象

在矩阵里，同一个样本同时出现在横轴和纵轴，两边引用同一个对象。换到[判等实验](https://jsequals.huberyyang.site/#/lab)，两侧分别输入 `{}`，这次会创建两个独立对象。即使内容一样，`===` 也会得到 `false`。

实验支持 JSON 基本值、单层数组或对象，以及 `undefined`、`NaN`、正负无穷和 BigInt。每侧最多输入 1,024 个 UTF-16 码元。页面只解析支持的值，不执行输入的代码。确认前可以取消编辑。

### 带入案例或分享

[经典案例](https://jsequals.huberyyang.site/#/cases)可以先预览，点击「带入实验」才会替换已确认的比较。

> **分享前检查输入。** 复制的链接会包含本次比较的值。请勿把令牌、真实用户数据或其他敏感内容放进链接。

## 保存与离线使用

- 主题、已应用的矩阵样本和模式保存在当前设备。实验状态只保留在当前页面会话中，刷新后会重置。
- 首次联网并完成缓存后，可以断网重新打开。发现新版本时可以推迟更新，编辑期间不会自动刷新。
- 本地验证离线行为时，先运行 `pnpm build`，再运行 `pnpm preview`，通过 localhost 打开生产构建并等待缓存完成。

## 开发与验证

使用 Node.js 26 和 pnpm 11.22.0。在仓库根目录运行以下命令。

```sh
pnpm install --frozen-lockfile
pnpm exec vite
```

如果希望开发服务器自动打开浏览器，第二行可改用 `pnpm dev`。

| 命令             | 检查内容                                 |
| ---------------- | ---------------------------------------- |
| `pnpm lint`      | ESLint                                   |
| `pnpm typecheck` | Vue 类型检查                             |
| `pnpm test`      | Vitest 单元与组件测试                    |
| `pnpm build`     | 生产构建与安装资源校验                   |
| `pnpm verify`    | 按以上顺序执行全部四项                   |
| `pnpm test:e2e`  | 用 Playwright 检查最近一次构建的 `dist/` |

运行端到端测试前先执行 `pnpm verify` 或 `pnpm build`。macOS 优先使用已安装的 Chrome，其他环境先运行 `pnpm exec playwright install chromium`。测试使用独立无头浏览器和本地端口 4178，结束后自动关闭服务。

每次推送和拉取请求都会触发验证。手动运行时也会执行同一套检查。应用变更合入 `main` 并通过检查后自动发布。单独更新 README 或封面只运行检查。无头测试覆盖断网重开，系统安装与真机表现需要单独验证。

## 源码导览

| 入口                                     | 可以看到什么                      |
| ---------------------------------------- | --------------------------------- |
| [矩阵](src/pages/matrix/MatrixPage.vue)  | 样本选择和表格交互                |
| [实验](src/pages/experiment/LabPage.vue) | 输入、比较和解释                  |
| [案例](src/pages/cases/CasesPage.vue)    | 预览与带入实验                    |
| [安装资源生成脚本](scripts/pwa.mjs)      | 应用清单和 20 组横竖屏 iOS 启动图 |

浏览器使用[金眼猫 SVG](public/logo.svg)，安装图标来自 [brand 目录](brand/)。Vite PWA 负责离线缓存。阶段证据和待验项见[进度记录](.docs/progress.md)。

## 致谢与许可

判等矩阵的灵感来自 [Dorey 的 JavaScript Equality Table](https://github.com/dorey/JavaScript-Equality-Table)。

---

[**HuberyYang Studio**](https://github.com/HuberyYang-Studio) · [MIT](./LICENSE) © 2026 [Hubery Yang](https://github.com/Hub-yang)
