# OneKey 聚合云 — 第六次作业提交

## 项目结构说明

```
6/
├── pom.xml                          # Spring Boot Maven 构建配置
├── src/
│   ├── main/
│   │   ├── java/com/onekey/cloud/
│   │   │   ├── OneKeyCloudApplication.java
│   │   │   ├── controller/         # REST 控制器（用户/密钥/账号池/请求/账单/充值/配置/网关）
│   │   │   ├── entity/             # JPA 实体（对应 PostgreSQL 数据库表）
│   │   │   ├── repository/         # Spring Data JPA 仓库
│   │   │   ├── service/            # 业务服务层
│   │   │   ├── config/             # 配置类（可扩展）
│   │   │   └── dto/                # 数据传输对象（可扩展）
│   │   └── resources/
│   │       ├── application.properties  # 数据库与应用配置
│   │       ├── schema.sql              # 完整数据库建表脚本（与作业要求一致）
│   │       └── DATABASE_DESIGN.md      # 数据库设计文档（含关系图、表描述、索引、视图）
│   └── test/java/com/onekey/cloud/     # 测试目录（可扩展）
├── screenshots/                       # 前端页面截图与数据库设计截图参考
│   ├── vue-home.png                    # Vue 前端首页截图（来自 5/screenshots/）
│   ├── prototype-home.png              # 原型设计截图（来自 5/screenshots/）
│   └── database-design-tables.md       # 数据库表结构可视化文档
└── AGENTS.md                          # 本说明文档
```

---

## 各文件职责

| 文件/目录 | 职责 |
|---|---|
| `AGENTS.md` | 本说明文档：解释项目结构、文件分工、与前端/数据库的对应关系 |
| `pom.xml` | Spring Boot 3.2.5 + Java 21 构建配置 |
| `entity/` | 数据库表 → JPA 实体映射（共 8 张核心表 + 网关）|
| `repository/` | 数据访问接口 |
| `service/` | 业务逻辑封装 |
| `controller/` | REST API 暴露（CRUD + 网关代理 `/api/v1/chat/completions`）|
| `schema.sql` | 完整 PostgreSQL 建表脚本（与作业要求的 SQL 完全一致）|
| `DATABASE_DESIGN.md` | 数据库设计文档（含 mermaid 关系图、索引、触发器、视图说明）|

---

## 与前端（5/）的对应关系

前端页面（Vue 3 + TypeScript + Tailwind CSS）在 `5/src/components/` 中实现，包括：

- `Hero.vue` — 首页英雄区（模型供应商列表、接入流程引导）
- `Nav.vue` — 导航栏（控制台、管理后台、移动端链接）
- `Flow.vue` — 三步接入流程
- `Pricing.vue` — 定价方案（开发者版/专业版/企业版）
- `Footer.vue` — 页脚

对应截图已保存于 `5/screenshots/`，本次提交引用为 `6/screenshots/` 下的参考链接。

---

## 与数据库设计的对应关系

数据库设计（作业要求中给出的 PostgreSQL SQL）已完整映射到：

- `6/src/main/resources/schema.sql` — 原始建表脚本
- `entity/*.java` — 每张表对应一个 JPA 实体类
- `DATABASE_DESIGN.md` — 详细设计说明（含表结构、索引、触发器、视图）

---

## 使用说明

1. 确保本地 PostgreSQL 数据库 `onekey_cloud` 已创建
2. 执行 `src/main/resources/schema.sql` 初始化表结构
3. 配置 `application.properties` 中的数据库连接信息
4. 运行 `mvn spring-boot:run` 启动后端服务
5. 前端页面可通过 `npm run dev` 在 `5/` 目录下运行预览

---

*文档维护规则：每次阶段性修改后，在 `AGENTS.md` 中补充说明；代码使用 git 管理，每次提交附带说明。*
