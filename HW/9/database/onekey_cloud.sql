-- =============================================================================
-- OneKey 聚合云 — 数据库建表脚本 (PostgreSQL)
-- 第七次作业：前后端联调 — 数据库 sql 文件
--
-- 说明：
--   本脚本与第六次作业/作业要求中的 PostgreSQL 表结构保持一致，
--   包含 8 张核心表、索引、自动更新 updated_at 触发器、3 个视图
--   及初始系统配置数据。
-- =============================================================================

-- 用户表
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(100),
    role VARCHAR(20) NOT NULL DEFAULT 'user', -- admin, user, ops
    status VARCHAR(20) NOT NULL DEFAULT 'active', -- active, inactive, suspended
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- API密钥表
CREATE TABLE api_keys (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    key_hash VARCHAR(255) NOT NULL,
    description VARCHAR(100),
    status VARCHAR(20) NOT NULL DEFAULT 'active',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    expires_at TIMESTAMP WITH TIME ZONE,
    last_used_at TIMESTAMP WITH TIME ZONE
);

-- 账号池表
CREATE TABLE account_pool (
    id SERIAL PRIMARY KEY,
    account_type VARCHAR(50) NOT NULL, -- 如：openai, anthropic, azure
    account_id VARCHAR(100) NOT NULL,
    credentials JSONB NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'active',
    usage_quota INTEGER DEFAULT 0,
    used_quota INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 调度策略表
CREATE TABLE scheduling_strategies (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    strategy_config JSONB NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'active',
    created_by INTEGER NOT NULL REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 请求记录表
CREATE TABLE requests (
    id SERIAL PRIMARY KEY,
    api_key_id INTEGER NOT NULL REFERENCES api_keys(id) ON DELETE CASCADE,
    account_pool_id INTEGER NOT NULL REFERENCES account_pool(id) ON DELETE SET NULL,
    request_method VARCHAR(10) NOT NULL,
    request_url TEXT NOT NULL,
    request_headers JSONB,
    request_body JSONB,
    response_status INTEGER,
    response_headers JSONB,
    response_body JSONB,
    response_time_ms INTEGER,
    cost DECIMAL(10, 4),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 账单表
CREATE TABLE billing (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    billing_period DATE NOT NULL,
    request_count INTEGER NOT NULL,
    total_cost DECIMAL(10, 4) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'pending', -- pending, paid, failed
    paid_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 充值记录表
CREATE TABLE recharges (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    amount DECIMAL(10, 2) NOT NULL,
    payment_method VARCHAR(50) NOT NULL,
    transaction_id VARCHAR(100) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'completed',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 系统配置表
CREATE TABLE system_config (
    id SERIAL PRIMARY KEY,
    config_key VARCHAR(100) NOT NULL UNIQUE,
    config_value JSONB NOT NULL,
    description TEXT,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- =============================================================================
-- 索引优化
-- =============================================================================
CREATE INDEX idx_requests_api_key ON requests(api_key_id);
CREATE INDEX idx_requests_account_pool ON requests(account_pool_id);
CREATE INDEX idx_requests_created_at ON requests(created_at);
CREATE INDEX idx_billing_user_id ON billing(user_id);
CREATE INDEX idx_recharges_user_id ON recharges(user_id);
CREATE INDEX idx_account_pool_status ON account_pool(status);
CREATE INDEX idx_api_keys_user_id ON api_keys(user_id);
CREATE INDEX idx_api_keys_status ON api_keys(status);

-- =============================================================================
-- 触发器：自动更新 updated_at
-- =============================================================================
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER update_users_updated_at
    BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_account_pool_updated_at
    BEFORE UPDATE ON account_pool
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_scheduling_strategies_updated_at
    BEFORE UPDATE ON scheduling_strategies
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_system_config_updated_at
    BEFORE UPDATE ON system_config
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- =============================================================================
-- 初始数据
-- =============================================================================
INSERT INTO system_config (config_key, config_value, description) VALUES
('system_name', '"OneKey 聚合云"', '系统名称'),
('default_currency', '"CNY"', '默认货币'),
('api_version', '"v1"', 'API版本');

-- 示例管理员用户（密码哈希仅作示例，生产环境请使用 bcrypt 等强哈希）
INSERT INTO users (username, email, password_hash, full_name, role, status) VALUES
('admin', 'admin@onekey.cloud', '$2b$10$exampleplaceholderhash====================', '系统管理员', 'admin', 'active'),
('demo_user', 'demo@onekey.cloud', '$2b$10$exampleplaceholderhash====================', '演示用户', 'user', 'active');

-- 示例账号池
INSERT INTO account_pool (account_type, account_id, credentials, status, usage_quota, used_quota) VALUES
('openai', 'sk-openai-demo-001', '{"api_key":"sk-****","base_url":"https://api.openai.com/v1"}', 'active', 1000000, 125000),
('anthropic', 'sk-ant-demo-002', '{"api_key":"sk-ant-****","base_url":"https://api.anthropic.com/v1"}', 'active', 500000, 38000),
('azure', 'azure-openai-demo-003', '{"api_key":"****","endpoint":"https://demo.openai.azure.com"}', 'active', 800000, 210000);

-- 示例调度策略
INSERT INTO scheduling_strategies (name, description, strategy_config, status, created_by) VALUES
('轮询策略', '按顺序轮询账号池中的可用账号', '{"type":"round_robin","healthy_only":true}', 'active', 1),
('权重策略', '根据账号剩余额度按权重分配', '{"type":"weighted","factor":"remaining_quota"}', 'active', 1);

-- =============================================================================
-- 视图
-- =============================================================================

-- 视图：用户总览
CREATE VIEW user_overview AS
SELECT
    u.id,
    u.username,
    u.email,
    u.full_name,
    u.role,
    u.status,
    u.created_at,
    COUNT(DISTINCT ak.id) AS api_key_count,
    COUNT(DISTINCT r.id) AS request_count,
    COALESCE(SUM(r.cost), 0) AS total_cost
FROM users u
LEFT JOIN api_keys ak ON u.id = ak.user_id
LEFT JOIN requests r ON ak.id = r.api_key_id
GROUP BY u.id, u.username, u.email, u.full_name, u.role, u.status, u.created_at;

-- 视图：账号池使用情况
CREATE VIEW account_pool_usage AS
SELECT
    ap.id,
    ap.account_type,
    ap.account_id,
    ap.status,
    ap.usage_quota,
    ap.used_quota,
    (ap.used_quota * 100.0 / NULLIF(ap.usage_quota, 0)) AS usage_percentage,
    COUNT(DISTINCT r.id) AS request_count,
    COALESCE(SUM(r.cost), 0) AS total_cost
FROM account_pool ap
LEFT JOIN requests r ON ap.id = r.account_pool_id
GROUP BY ap.id, ap.account_type, ap.account_id, ap.status, ap.usage_quota, ap.used_quota;

-- 视图：每日请求统计
CREATE VIEW daily_request_stats AS
SELECT
    DATE_TRUNC('day', created_at) AS date,
    COUNT(*) AS request_count,
    SUM(response_time_ms) AS total_response_time,
    AVG(response_time_ms) AS avg_response_time,
    COALESCE(SUM(cost), 0) AS total_cost
FROM requests
GROUP BY DATE_TRUNC('day', created_at)
ORDER BY date DESC;

-- =============================================================================
-- 使用示例（在已创建 onekey_cloud 数据库后执行）：
--   psql -d onekey_cloud -f database/onekey_cloud.sql
-- =============================================================================
