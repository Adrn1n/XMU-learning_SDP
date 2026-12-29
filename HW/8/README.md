# OneKey 聚合云 — 后端代码提交（第六次作业）

## 提交内容

- **Spring Boot 3.2.5 + Java 21** 后端工程
- 完整 REST API 控制器（用户、API 密钥、账号池、调度策略、请求记录、账单、充值、系统配置、聚合网关）
- JPA 实体与 PostgreSQL 数据库对应关系（与作业要求的 SQL 完全一致）
- 数据库设计文档（`DATABASE_DESIGN.md` + `schema.sql` + `database-design-tables.md`）
- 前端页面截图引用（来自 `5/` 目录的 Vue 3 前端设计）

## 运行步骤

```bash
# 1. 初始化数据库（在 PostgreSQL 中执行）
psql -U onekey -d onekey_cloud -f src/main/resources/schema.sql

# 2. 启动后端
mvn spring-boot:run

# 3. 测试健康检查
curl http://localhost:8080/api/v1/health

# 4. 测试聚合网关
curl -X POST http://localhost:8080/api/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"claude-sonnet-4","messages":[{"role":"user","content":"hello"}]}'
```

## 对应关系

| 作业要求 | 本工程文件 |
|---|---|
| 数据库表结构 | `src/main/resources/schema.sql` |
| 数据库设计说明 | `src/main/resources/DATABASE_DESIGN.md` |
| 前端 Vue 截图 | `screenshots/vue-home.png`, `prototype-home.png` |
| 数据库设计表截图 | `screenshots/database-design-tables.md` |
| 后端代码结构 | `src/main/java/com/onekey/cloud/` |
