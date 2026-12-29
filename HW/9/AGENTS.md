# OneKey 聚合云 — 第七次作业（前后端联调）项目指引

本文件供后续会话、模型、开发者快速衔接。只在本目录 `7/` 内修改，不修改仓库其他目录与系统级配置。

---

## 项目概述

一套“管理后台 + web 端 + 移动端”的多模型 API 聚合云全栈演示，后端 Node.js + Express，前端三端均为无依赖单文件 HTML（嵌入 CSS / 原生 JS），直接用浏览器打开即可预览。

## 目录结构

```
7/
├── readme.md               # 提交说明：产品/原型/设计/功能/结构/API/环境/启动
├── AGENTS.md               # 本文件
├── .gitignore
├── database/onekey_cloud.sql   # PostgreSQL 建表脚本（与后端资源同名）
├── backend/                # 后端：server.js + store.js + routes/*
├── admin/                  # 管理后台前端（admin/index.html）
├── web/                    # web 端前端（web/index.html）
├── mobile/                 # 移动端前端（mobile/index.html）
└── screenshots/            # 产品截图占位（SVG，需替换为真实浏览器截图）
```

## 核心文件职责

| 文件 | 职责 |
|---|---|
| `backend/server.js` | Express 入口：CORS/JSON 中间件、健康检查、统计、路由分发、404/500 |
| `backend/store.js` | 内存数据仓库 + 种子数据 + 泛型 CRUD 助手 + 统计（可替换为 pg） |
| `backend/routes/*.js` | 各资源的 REST 路由（users / api-keys / account-pool / scheduling-strategies / requests / billing / recharges / system-config / gateway） |
| `admin/index.html` | 管理后台 SPA：概览 + 全量 CRUD 表单 + 弹窗 |
| `web/index.html` | 产品落地页 + 功能/流程/定价 + 控制台入口 |
| `mobile/index.html` | 移动端控制台：概览/密钥/充值/账单/设置，底部标签栏 |
| `database/onekey_cloud.sql` | PostgreSQL 8 表 + 索引 + 触发器(updated_at) + 3 视图 + 种子数据 |

## 启动与验证

1. 后端：`cd backend && npm install && PORT=3000 node server.js`
2. 前端：直接用浏览器打开 `admin/index.html` / `web/index.html` / `mobile/index.html`
3. 接口验证：`curl http://localhost:3000/api/health`、`/api/stats`、`/api/users`
4. 截图：在浏览器打开对应页面后，将 `screenshots/*.svg` 替换为真实截图

## 已知限制

- 本环境无浏览器/PIL，`screenshots/*.svg` 为占位图，提交前需替换为真实浏览器截图。
- 后端默认内存存储，重启后数据重置；生产环境请替换为 PostgreSQL（见 `store.js` / `server.js`）。
- 前端默认请求 `http://localhost:3000/api`，如需其他地址请修改各 `index.html` 中的 `API` 变量。

## 提交规范

- 仅在 `7/` 下新增/修改文件；每次阶段性完成后 git 提交并附说明。
- 每次阶段性完成暂停，汇报并总结后再进行下一步。
