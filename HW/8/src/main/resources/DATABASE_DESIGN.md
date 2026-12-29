# OneKey 聚合云 — 数据库设计文档

> 对应后端 Spring Boot 工程：`6/src/main/resources/schema.sql`
> 前端设计参考：`5/src/components/`（Vue 3 + TypeScript + Vite）

---

## 1. 数据库概览

本系统使用 **PostgreSQL** 作为主数据库，支持 JSONB 类型来灵活存储配置、请求/响应体、调度策略等半结构化数据。共包含 **9 张核心表**、**3 张优化视图**、多索引与触发器。

```mermaid
erDiagram
    users ||--o{ api_keys : "拥有"
    users ||--o{ billing : "账单"
    users ||--o{ recharges : "充值"
    users ||--o{ scheduling_strategies : "创建"
    api_keys ||--o{ requests : "发起请求"
    account_pool ||--o{ requests : "被调度"
    users ||--o{ system_config : "配置"
```

---

## 2. 核心表结构

### 2.1 users — 用户表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| `id` | SERIAL | PRIMARY KEY | 自增主键 |
| `username` | VARCHAR(50) | UNIQUE, NOT NULL | 登录名 |
| `email` | VARCHAR(100) | UNIQUE, NOT NULL | 邮箱 |
| `password_hash` | VARCHAR(255) | NOT NULL | 加密密码 |
| `full_name` | VARCHAR(100) | - | 真实姓名 |
| `role` | VARCHAR(20) | DEFAULT 'user' | 角色：`admin/user/ops` |
| `status` | VARCHAR(20) | DEFAULT 'active' | 状态：`active/inactive/suspended` |
| `created_at` | TIMESTAMP WITH TIME ZONE | DEFAULT NOW() | 创建时间 |
| `updated_at` | TIMESTAMP WITH TIME ZONE | DEFAULT NOW() | 更新时间 |

---

### 2.2 api_keys — API 密钥表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| `id` | SERIAL | PRIMARY KEY | 自增主键 |
| `user_id` | INTEGER | REFERENCES users(id) ON DELETE CASCADE | 所属用户 |
| `key_hash` | VARCHAR(255) | NOT NULL | 密钥哈希 |
| `description` | VARCHAR(100) | - | 密钥描述 |
| `status` | VARCHAR(20) | DEFAULT 'active' | 密钥状态 |
| `created_at` | TIMESTAMP WITH TIME ZONE | DEFAULT NOW() | 创建时间 |
| `expires_at` | TIMESTAMP WITH TIME ZONE | - | 过期时间 |
| `last_used_at` | TIMESTAMP WITH TIME ZONE | - | 最后使用时间 |

---

### 2.3 account_pool — 账号池表

聚合多个第三方供应商（OpenAI、Anthropic、Azure 等）的账号与凭证，实现多账号调度与故障转移。

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| `id` | SERIAL | PRIMARY KEY | 自增主键 |
| `account_type` | VARCHAR(50) | NOT NULL | 供应商类型（如 `openai`, `anthropic`） |
| `account_id` | VARCHAR(100) | NOT NULL | 供应商账号 ID |
| `credentials` | JSONB | NOT NULL | 加密凭证 JSON |
| `status` | VARCHAR(20) | DEFAULT 'active' | 账号状态 |
| `usage_quota` | INTEGER | DEFAULT 0 | 配额上限 |
| `used_quota` | INTEGER | DEFAULT 0 | 已用配额 |
| `created_at` | TIMESTAMP WITH TIME ZONE | DEFAULT NOW() | 创建时间 |
| `updated_at` | TIMESTAMP WITH TIME ZONE | DEFAULT NOW() | 更新时间 |

---

### 2.4 scheduling_strategies — 调度策略表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| `id` | SERIAL | PRIMARY KEY | 自增主键 |
| `name` | VARCHAR(100) | NOT NULL | 策略名称 |
| `description` | TEXT | - | 描述 |
| `strategy_config` | JSONB | NOT NULL | 策略配置（如权重、重试次数、超时） |
| `status` | VARCHAR(20) | DEFAULT 'active' | 策略状态 |
| `created_by` | INTEGER | REFERENCES users(id) | 创建者 |
| `created_at` | TIMESTAMP WITH TIME ZONE | DEFAULT NOW() | 创建时间 |
| `updated_at` | TIMESTAMP WITH TIME ZONE | DEFAULT NOW() | 更新时间 |

---

### 2.5 requests — 请求记录表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| `id` | SERIAL | PRIMARY KEY | 自增主键 |
| `api_key_id` | INTEGER | REFERENCES api_keys(id) ON DELETE CASCADE | 使用的 API Key |
| `account_pool_id` | INTEGER | REFERENCES account_pool(id) ON DELETE SET NULL | 调度的账号 |
| `request_method` | VARCHAR(10) | NOT NULL | HTTP 方法 |
| `request_url` | TEXT | NOT NULL | 请求 URL |
| `request_headers` | JSONB | - | 请求头 |
| `request_body` | JSONB | - | 请求体 |
| `response_status` | INTEGER | - | HTTP 状态码 |
| `response_headers` | JSONB | - | 响应头 |
| `response_body` | JSONB | - | 响应体 |
| `response_time_ms` | INTEGER | - | 响应耗时（毫秒） |
| `cost` | DECIMAL(10, 4) | - | 费用 |
| `created_at` | TIMESTAMP WITH TIME ZONE | DEFAULT NOW() | 请求时间 |

---

### 2.6 billing — 账单表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| `id` | SERIAL | PRIMARY KEY | 自增主键 |
| `user_id` | INTEGER | REFERENCES users(id) ON DELETE CASCADE | 用户 |
| `billing_period` | DATE | NOT NULL | 账单周期 |
| `request_count` | INTEGER | NOT NULL | 请求次数 |
| `total_cost` | DECIMAL(10, 4) | NOT NULL | 总费用 |
| `status` | VARCHAR(20) | DEFAULT 'pending' | 状态：`pending/paid` |
| `paid_at` | TIMESTAMP WITH TIME ZONE | - | 付款时间 |
| `created_at` | TIMESTAMP WITH TIME ZONE | DEFAULT NOW() | 创建时间 |

---

### 2.7 recharges — 充值记录表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| `id` | SERIAL | PRIMARY KEY | 自增主键 |
| `user_id` | INTEGER | REFERENCES users(id) ON DELETE CASCADE | 用户 |
| `amount` | DECIMAL(10, 2) | NOT NULL | 充值金额 |
| `payment_method` | VARCHAR(50) | NOT NULL | 支付方式 |
| `transaction_id` | VARCHAR(100) | NOT NULL | 交易流水号 |
| `status` | VARCHAR(20) | DEFAULT 'completed' | 充值状态 |
| `created_at` | TIMESTAMP WITH TIME ZONE | DEFAULT NOW() | 创建时间 |

---

### 2.8 system_config — 系统配置表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| `id` | SERIAL | PRIMARY KEY | 自增主键 |
| `config_key` | VARCHAR(100) | UNIQUE, NOT NULL | 配置键 |
| `config_value` | JSONB | NOT NULL | 配置值（JSON） |
| `description` | TEXT | - | 描述 |
| `updated_at` | TIMESTAMP WITH TIME ZONE | DEFAULT NOW() | 更新时间 |

---

## 3. 索引与触发器

```sql
CREATE INDEX idx_requests_api_key ON requests(api_key_id);
CREATE INDEX idx_requests_account_pool ON requests(account_pool_id);
CREATE INDEX idx_requests_created_at ON requests(created_at);
CREATE INDEX idx_billing_user_id ON billing(user_id);
CREATE INDEX idx_recharges_user_id ON recharges(user_id);
CREATE INDEX idx_account_pool_status ON account_pool(status);
CREATE INDEX idx_api_keys_user_id ON api_keys(user_id);
CREATE INDEX idx_api_keys_status ON api_keys(status);
```

自动更新触发器（`updated_at`）：

```sql
CREATE TRIGGER update_users_updated_at
    BEFORE UPDATE ON users FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_account_pool_updated_at
    BEFORE UPDATE ON account_pool FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_scheduling_strategies_updated_at
    BEFORE UPDATE ON scheduling_strategies FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
```

---

## 4. 视图

### 4.1 user_overview — 用户总览

聚合用户的 API Key 数量、请求总数与总费用。

### 4.2 account_pool_usage — 账号池使用情况

计算每个账号池的使用百分比、请求数与总费用。

### 4.3 daily_request_stats — 每日请求统计

按天聚合请求量、平均响应时间与总费用。

---

## 5. 初始数据

```sql
INSERT INTO system_config (config_key, config_value, description) VALUES
('system_name', '"OneKey 聚合云"', '系统名称'),
('default_currency', '"CNY"', '默认货币'),
('api_version', '"v1"', 'API版本');
```

---

## 6. 与 Spring Boot 后端对应关系

| 数据库表 | 实体类 (`entity/`) | 仓库 (`repository/`) | 服务 (`service/`) | 控制器 (`controller/`) |
|---|---|---|---|---|
| `users` | `User.java` | `UserRepository` | `UserService` | `UserController` |
| `api_keys` | `ApiKey.java` | `ApiKeyRepository` | `ApiKeyService` | `ApiKeyController` |
| `account_pool` | `AccountPool.java` | `AccountPoolRepository` | `AccountPoolService` | `AccountPoolController` |
| `scheduling_strategies` | `SchedulingStrategy.java` | `SchedulingStrategyRepository` | `SchedulingStrategyService` | `SchedulingStrategyController` |
| `requests` | `Request.java` | `RequestRepository` | `RequestService` | `RequestController` |
| `billing` | `Billing.java` | `BillingRepository` | `BillingService` | `BillingController` |
| `recharges` | `Recharge.java` | `RechargeRepository` | `RechargeService` | `RechargeController` |
| `system_config` | `SystemConfig.java` | `SystemConfigRepository` | `SystemConfigService` | `SystemConfigController` |
| 网关路由 | `GatewayController` | — | — | `/api/v1/chat/completions` |

---

*文档版本：v1.0 — 对应第六次作业提交*
