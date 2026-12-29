# 数据库设计表截图（可视化参考）

本文件用于记录与作业要求中数据库 SQL 对应的表结构设计，作为 "数据库对应的设计表截图" 的文字可视化呈现。

---

## 表关系总览（对应 `DATABASE_DESIGN.md`）

```
+------------------+       +------------------+
|      users       |<----->|     api_keys     |
+------------------+ 1:N   +------------------+
| id (PK)          |       | id (PK)          |
| username (U)     |       | user_id (FK)     |
| email (U)        |       | key_hash         |
| role             |       | status           |
+------------------+       +------------------+
        | 1:N
        v
+------------------+       +------------------+
|     billing      |       |  scheduling_     |
+------------------+       |  strategies      |
| id (PK)          |<----->+------------------+
| user_id (FK)     |       | id (PK)          |
| billing_period   |       | name             |
| total_cost       |       | strategy_config  |
+------------------+       | created_by (FK)  |
        | 1:N              +------------------+
        v                        | 1:N
+------------------+            v
|     recharges    |       +------------------+
+------------------+       |  account_pool    |
| id (PK)          |       +------------------+
| user_id (FK)     |       | id (PK)          |
| amount           |       | account_type     |
| transaction_id   |       | account_id       |
+------------------+       | credentials      |
                           | status           |
                           +------------------+
                                  | 1:N
                                  v
                           +------------------+
                           |     requests     |
                           +------------------+
                           | id (PK)          |
                           | api_key_id (FK)  |
                           | account_pool_id  |
                           | request_url      |
                           | request_body     |
                           | response_status  |
                           | response_body    |
                           | response_time_ms |
                           | cost             |
                           +------------------+
```

---

## 详细表结构截图（文字呈现）

### users

```
+------------------+----------------+--------+---------+
| Column           | Type           | Null   | Default |
+------------------+----------------+--------+---------+
| id               | SERIAL         | PK     |         |
| username         | VARCHAR(50)    | NO     |         |
| email            | VARCHAR(100)   | NO     |         |
| password_hash    | VARCHAR(255)   | NO     |         |
| full_name        | VARCHAR(100)   | YES    | NULL    |
| role             | VARCHAR(20)    | NO     | 'user'  |
| status           | VARCHAR(20)    | NO     | 'active'|
| created_at       | TIMESTAMP      | YES    | NOW()   |
| updated_at       | TIMESTAMP      | YES    | NOW()   |
+------------------+----------------+--------+---------+
```

### api_keys

```
+------------------+----------------+--------+---------+
| Column           | Type           | Null   | Default |
+------------------+----------------+--------+---------+
| id               | SERIAL         | PK     |         |
| user_id          | INTEGER        | NO FK  |         |
| key_hash         | VARCHAR(255)   | NO     |         |
| description      | VARCHAR(100)   | YES    | NULL    |
| status           | VARCHAR(20)    | NO     | 'active'|
| created_at       | TIMESTAMP      | YES    | NOW()   |
| expires_at       | TIMESTAMP      | YES    | NULL    |
| last_used_at     | TIMESTAMP      | YES    | NULL    |
+------------------+----------------+--------+---------+
```

### account_pool

```
+------------------+----------------+--------+---------+
| Column           | Type           | Null   | Default |
+------------------+----------------+--------+---------+
| id               | SERIAL         | PK     |         |
| account_type     | VARCHAR(50)    | NO     |         |
| account_id       | VARCHAR(100)   | NO     |         |
| credentials      | JSONB          | NO     |         |
| status           | VARCHAR(20)    | NO     | 'active'|
| usage_quota      | INTEGER        | YES    | 0       |
| used_quota       | INTEGER        | YES    | 0       |
| created_at       | TIMESTAMP      | YES    | NOW()   |
| updated_at       | TIMESTAMP      | YES    | NOW()   |
+------------------+----------------+--------+---------+
```

### scheduling_strategies

```
+------------------+----------------+--------+---------+
| Column           | Type           | Null   | Default |
+------------------+----------------+--------+---------+
| id               | SERIAL         | PK     |         |
| name             | VARCHAR(100)   | NO     |         |
| description      | TEXT           | YES    | NULL    |
| strategy_config  | JSONB          | NO     |         |
| status           | VARCHAR(20)    | NO     | 'active'|
| created_by       | INTEGER        | NO FK  |         |
| created_at       | TIMESTAMP      | YES    | NOW()   |
| updated_at       | TIMESTAMP      | YES    | NOW()   |
+------------------+----------------+--------+---------+
```

### requests

```
+------------------+----------------+--------+---------+
| Column           | Type           | Null   | Default |
+------------------+----------------+--------+---------+
| id               | SERIAL         | PK     |         |
| api_key_id       | INTEGER        | NO FK  |         |
| account_pool_id  | INTEGER        | NO FK  |         |
| request_method   | VARCHAR(10)    | NO     |         |
| request_url      | TEXT           | NO     |         |
| request_headers  | JSONB          | YES    | NULL    |
| request_body     | JSONB          | YES    | NULL    |
| response_status  | INTEGER        | YES    | NULL    |
| response_headers | JSONB          | YES    | NULL    |
| response_body    | JSONB          | YES    | NULL    |
| response_time_ms | INTEGER        | YES    | NULL    |
| cost             | DECIMAL(10,4)  | YES    | NULL    |
| created_at       | TIMESTAMP      | YES    | NOW()   |
+------------------+----------------+--------+---------+
```

### billing

```
+------------------+----------------+--------+---------+
| Column           | Type           | Null   | Default |
+------------------+----------------+--------+---------+
| id               | SERIAL         | PK     |         |
| user_id          | INTEGER        | NO FK  |         |
| billing_period   | DATE           | NO     |         |
| request_count    | INTEGER        | NO     |         |
| total_cost       | DECIMAL(10,4)  | NO     |         |
| status           | VARCHAR(20)    | NO     | 'pending'|
| paid_at          | TIMESTAMP      | YES    | NULL    |
| created_at       | TIMESTAMP      | YES    | NOW()   |
+------------------+----------------+--------+---------+
```

### recharges

```
+------------------+----------------+--------+---------+
| Column           | Type           | Null   | Default |
+------------------+----------------+--------+---------+
| id               | SERIAL         | PK     |         |
| user_id          | INTEGER        | NO FK  |         |
| amount           | DECIMAL(10,2)  | NO     |         |
| payment_method   | VARCHAR(50)    | NO     |         |
| transaction_id   | VARCHAR(100)   | NO     |         |
| status           | VARCHAR(20)    | NO     | 'completed'|
| created_at       | TIMESTAMP      | YES    | NOW()   |
+------------------+----------------+--------+---------+
```

### system_config

```
+------------------+----------------+--------+---------+
| Column           | Type           | Null   | Default |
+------------------+----------------+--------+---------+
| id               | SERIAL         | PK     |         |
| config_key       | VARCHAR(100)   | NO U   |         |
| config_value     | JSONB          | NO     |         |
| description      | TEXT           | YES    | NULL    |
| updated_at       | TIMESTAMP      | YES    | NOW()   |
+------------------+----------------+--------+---------+
```

---

## 视图（Views）

### user_overview

```sql
SELECT u.*, COUNT(DISTINCT ak.id) AS api_key_count,
       COUNT(DISTINCT r.id) AS request_count,
       SUM(r.cost) AS total_cost
FROM users u
LEFT JOIN api_keys ak ON u.id = ak.user_id
LEFT JOIN requests r ON ak.id = r.api_key_id
GROUP BY u.id;
```

### account_pool_usage

```sql
SELECT ap.*, (used_quota * 100.0 / NULLIF(usage_quota, 0)) AS usage_percentage,
       COUNT(DISTINCT r.id) AS request_count,
       SUM(r.cost) AS total_cost
FROM account_pool ap
LEFT JOIN requests r ON ap.id = r.account_pool_id
GROUP BY ap.id;
```

### daily_request_stats

```sql
SELECT DATE_TRUNC('day', created_at) AS date,
       COUNT(*) AS request_count,
       SUM(response_time_ms) AS total_response_time,
       AVG(response_time_ms) AS avg_response_time,
       SUM(cost) AS total_cost
FROM requests
GROUP BY DATE_TRUNC('day', created_at)
ORDER BY date DESC;
```

---

*本文件作为数据库表结构的可视化参考文档，与 `6/src/main/resources/schema.sql` 和 `DATABASE_DESIGN.md` 内容完全一致。*
