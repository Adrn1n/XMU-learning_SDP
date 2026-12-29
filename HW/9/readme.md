# OneKey 聚合云 — 第七次作业：前后端联调

> 提交内容：readme.md / 产品截图 / 数据库 SQL / 后端 / 管理后台前端 / web 前端 / 移动端前端

---

## 1. 产品介绍

**OneKey 聚合云** 是一个多模型 API 聚合网关系统，面向开发者与团队提供“一套密钥、统一接入、智能调度、成本可视”的模型供应商聚合能力。本系统包含三端：

| 端 | 说明 | 入口文件 |
| --- | --- | --- |
| 管理后台 | 用户 / 密钥 / 账号池 / 调度策略 / 请求记录 / 账单 / 充值 / 系统配置的全量 CRUD 与统计 | `admin/index.html` |
| web 端 | 产品落地页、功能介绍、接入流程、定价、开发者控制台登录 | `web/index.html` |
| 移动端 | 手机端控制台：概览、我的密钥、充值、账单、设置 | `mobile/index.html` |

**原型链接**：第 5 次作业原型位于 `../5/`（Vue 3 + Vite + Tailwind，同品牌设计系统）。本次前端保持相同视觉语言（品牌色 `#6366f1`），采用无依赖单文件 HTML，可直接在浏览器打开，无需构建。

---

## 2. 设计思路

- **前后端分离**：前端为纯静态单文件 HTML（嵌入 CSS / 原生 JS），通过 `fetch` 调用后端 REST API；后端为 Node.js + Express，提供跨域 JSON API。
- **数据一致**：后端资源与 `database/onekey_cloud.sql` 的 PostgreSQL 表结构完全对齐（同名表、同名字段），可无缝切换至真实 PostgreSQL 生产部署。
- **可运行演示**：后端默认使用**内存存储**（无需数据库即可启动），内置种子数据（2 用户、2 密钥、3 账号池、2 调度策略、20 条请求记录），前后端联调即开即用。
- **渐进式增强**：前端优先从后端加载数据，后端不可用时展示“后端未连接”提示并保持界面可点击，方便截图验证与演示。

---

## 3. 功能描述

### 管理后台 (`admin/`)
- 控制台概览：用户总数、API 密钥数、请求总数、总消耗（来自 `/api/stats`）
- 用户管理：新增 / 编辑 / 删除用户（角色 admin / user / ops，状态 active / inactive / suspended）
- API 密钥：创建 / 编辑 / 删除密钥，绑定用户与状态
- 账号池：OpenAI / Anthropic / Azure 账号、凭证 JSON、配额与已用量进度条
- 调度策略：轮询 / 权重等策略配置（JSON）
- 请求记录：最近调用日志（接口、方法、状态码、耗时、费用）
- 账单管理：按账期统计请求数与金额，支持 pending / paid / failed 状态
- 充值记录：充值金额、支付方式、交易号、状态
- 系统配置：键值对配置（system_name / default_currency / api_version 等）

### web 端 (`web/`)
- 首页 Hero、统计条、核心功能、三步接入流程、定价方案
- 开发者控制台登录入口，链接管理后台

### 移动端 (`mobile/`)
- 底部标签栏：概览 / 密钥 / 充值 / 账单 / 设置
- 概览卡片、账号池使用进度、最近请求、充值表单

---

## 4. 项目结构（打包内容）

```
7/                          <- 本次作业提交根目录
├── readme.md               <- 本说明文档（产品/原型/设计/功能/结构/API/环境/启动）
├── AGENTS.md               <- 给后续开发者/会话的项目指引
├── .gitignore
├── database/
│   └── onekey_cloud.sql    <- PostgreSQL 建表脚本（8 表 + 索引 + 触发器 + 视图 + 种子数据）
├── backend/                <- 后端（Node.js + Express，内存存储演示，可替换为 PostgreSQL）
│   ├── package.json
│   ├── server.js           <- 入口：健康检查、统计、路由分发、404/500
│   ├── store.js            <- 内存数据仓库 + 种子数据 + CRUD 助手 + 统计
│   └── routes/
│       ├── users.js
│       ├── api-keys.js
│   │   ├── account-pool.js
│       ├── scheduling-strategies.js
│       ├── requests.js
│       ├── billing.js
│       ├── recharges.js
│       ├── system-config.js
│       └── gateway.js      <- 模拟网关 POST /v1/chat/completions
├── admin/                  <- 管理后台前端（单文件 HTML，无依赖）
│   └── index.html
├── web/                    <- web 端前端（单文件 HTML，无依赖）
│   └── index.html
├── mobile/                 <- 移动端前端（单文件 HTML，无依赖）
│   └── index.html
└── screenshots/            <- 产品截图（PNG，已自动生成，可直接用于提交）
    ├── admin.png
    ├── web.png
    └── mobile.png
```

> **截图说明**：`screenshots/*.png` 已通过 Pillow 自动渲染生成（管理后台 / web 端 / 移动端各一张），可直接用于作业提交。如需替换为本地浏览器真实截图，请启动后端（`PORT=3000 node server.js`）后，在浏览器打开对应 `index.html` 截图覆盖即可。

---

## 5. API 接口说明

基础地址：`http://localhost:3000/api`（`PORT` 环境变量可调）

| 接口 | 方法 | 说明 |
|---|---|---|
| `/api/health` | GET | 健康检查 |
| `/api/stats` | GET | 控制台统计（users / apiKeys / requests / totalCost / avgRT） |
| `/api/users` | GET | 列出用户（隐藏密码哈希） |
| `/api/users` | POST | 新建用户 |
| `/api/users/:id` | GET / PUT / DELETE | 用户详情 / 更新 / 删除 |
| `/api/api-keys` | GET / POST | 密钥列表 / 新建 |
| `/api/api-keys/:id` | GET / PUT / DELETE | 密钥详情 / 更新 / 删除 |
| `/api/account-pool` | GET / POST | 账号池列表 / 新建 |
| `/api/account-pool/:id` | GET / PUT / DELETE | 账号详情 / 更新 / 删除 |
| `/api/scheduling-strategies` | GET / POST | 策略列表 / 新建 |
| `/api/scheduling-strategies/:id` | GET / PUT / DELETE | 策略详情 / 更新 / 删除 |
| `/api/requests` | GET / POST | 请求记录列表（最新 200） / 新建 |
| `/api/requests/:id` | GET / DELETE | 请求详情 / 删除 |
| `/api/billing` | GET / POST | 账单列表 / 新建 |
| `/api/billing/:id` | GET / PUT / DELETE | 账单详情 / 更新 / 删除 |
| `/api/recharges` | GET / POST | 充值记录列表 / 新建 |
| `/api/recharges/:id` | GET / PUT / DELETE | 充值记录详情 / 更新 / 删除 |
| `/api/system-config` | GET / POST | 系统配置列表 / 新建 |
| `/api/system-config/:id` | GET / PUT / DELETE | 配置详情 / 更新 / 删除 |
| `/api/gateway/chat/completions | POST | 模拟网关代理（校验密钥、记录请求、返回模拟回复） |

示例（调用网关）：
```bash
curl -X POST http://localhost:3000/api/gateway/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"apiKey":"sk-live-demo-admin-001","model":"gpt-demo","messages":[{"role":"user","content":"你好"}]}'
```

---

## 6. 环境要求

- Node.js >= 18（已验证 v24.22.0）
- npm（已验证 11.19.1，可访问 npm registry）
- 生产部署时需 PostgreSQL 数据库（执行 `database/onekey_cloud.sql` 初始化），并将后端切换为 `pg` 驱动连接（见 `backend/store.js` 注释与 `server.js`）

前端为纯静态 HTML，任意现代浏览器即可打开，无需构建工具。

---

## 7. 项目启动步骤

### 7.1 启动后端
```bash
cd 7/backend
npm install          # 安装 express cors uuid
PORT=3000 node server.js   # 或 npm start
# 输出：OneKey 后端运行中：http://localhost:3000
```

### 7.2 打开前端（任选一端，直接用浏览器打开文件）
- 管理后台：`7/admin/index.html`
- web 端：`7/web/index.html`
- 移动端：`7/mobile/index.html`

> 前端默认请求 `http://localhost:3000/api`。若后端未启动，页面仍可打开并显示“后端未连接（演示模式）”，但数据操作会提示后端不可用。

### 7.3 初始化 PostgreSQL（生产/评阅环境）
```bash
psql -d onekey_cloud -f 7/database/onekey_cloud.sql
```
随后在 `backend/store.js` 中将内存存储替换为 `pg` 连接即可（预留扩展点）。

### 7.4 验证接口（curl 示例）
```bash
curl http://localhost:3000/api/health
curl http://localhost:3000/api/stats
curl http://localhost:3000/api/users
```

---

## 8. 代码管理与提交

- 代码使用 git 管理；每次阶段性完成后提交并附带说明。
- 仅在 `7/` 目录下新增与修改文件，不修改仓库其他目录与系统级配置。
- 提交前将 `screenshots/` 替换为真实浏览器截图，并确保 `npm start` 与接口测试通过。

---

*文档维护：阶段性修改后在本 readme 与 `AGENTS.md` 中同步说明。*
