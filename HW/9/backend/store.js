'use strict';

const { v4: uuidv4 } = require('uuid');

const now = () => new Date().toISOString();

// ---------- in-memory data store (matches database/onekey_cloud.sql schema) ----------
const store = {
  users: [
    { id: 1, username: 'admin', email: 'admin@onekey.cloud', password_hash: '$2b$10$demo', full_name: '系统管理员', role: 'admin', status: 'active', created_at: now(), updated_at: now() },
    { id: 2, username: 'demo_user', email: 'demo@onekey.cloud', password_hash: '$2b$10$demo', full_name: '演示用户', role: 'user', status: 'active', created_at: now(), updated_at: now() },
  ],
  api_keys: [
    { id: 1, user_id: 1, key_hash: 'sk-live-demo-admin-001', description: '管理员默认密钥', status: 'active', created_at: now(), expires_at: null, last_used_at: null },
    { id: 2, user_id: 2, key_hash: 'sk-live-demo-user-002', description: '演示用户密钥', status: 'active', created_at: now(), expires_at: null, last_used_at: null },
  ],
  account_pool: [
    { id: 1, account_type: 'openai', account_id: 'sk-openai-demo-001', credentials: { api_key: 'sk-****', base_url: 'https://api.openai.com/v1' }, status: 'active', usage_quota: 1000000, used_quota: 125000, created_at: now(), updated_at: now() },
    { id: 2, account_type: 'anthropic', account_id: 'sk-ant-demo-002', credentials: { api_key: 'sk-ant-****', base_url: 'https://api.anthropic.com/v1' }, status: 'active', usage_quota: 500000, used_quota: 38000, created_at: now(), updated_at: now() },
    { id: 3, account_type: 'azure', account_id: 'azure-openai-demo-003', credentials: { api_key: '****', endpoint: 'https://demo.openai.azure.com' }, status: 'active', usage_quota: 800000, used_quota: 210000, created_at: now(), updated_at: now() },
  ],
  scheduling_strategies: [
    { id: 1, name: '轮询策略', description: '按顺序轮询账号池中的可用账号', strategy_config: { type: 'round_robin', healthy_only: true }, status: 'active', created_by: 1, created_at: now(), updated_at: now() },
    { id: 2, name: '权重策略', description: '根据账号剩余额度按权重分配', strategy_config: { type: 'weighted', factor: 'remaining_quota' }, status: 'active', created_by: 1, created_at: now(), updated_at: now() },
  ],
  requests: [],
  billing: [],
  recharges: [],
  system_config: [
    { id: 1, config_key: 'system_name', config_value: 'OneKey 聚合云', description: '系统名称', updated_at: now() },
    { id: 2, config_key: 'default_currency', config_value: 'CNY', description: '默认货币', updated_at: now() },
    { id: 3, config_key: 'api_version', config_value: 'v1', description: 'API版本', updated_at: now() },
  ],
};

const seq = {};
function nextId(table) {
  seq[table] = (seq[table] || 0) + 1;
  return seq[table];
}

// initialize sequences from existing max id
Object.keys(store).forEach((t) => {
  const max = store[t].reduce((m, r) => Math.max(m, r.id || 0), 0);
  seq[t] = max;
});

// ---------- generic CRUD helpers ----------
function findAll(table) {
  return store[table] ? [...store[table]] : [];
}
function findById(table, id) {
  const arr = store[table];
  if (!arr) return undefined;
  return arr.find((r) => r.id === id);
}
function create(table, data) {
  const arr = store[table];
  if (!arr) return undefined;
  const id = nextId(table);
  const record = { id, ...data, created_at: now(), updated_at: now() };
  if (record.created_at === undefined) delete record.created_at;
  arr.push(record);
  return record;
}
function updateById(table, id, data) {
  const arr = store[table];
  if (!arr) return undefined;
  const idx = arr.findIndex((r) => r.id === id);
  if (idx === -1) return undefined;
  const updated = { ...arr[idx], ...data, id, updated_at: now() };
  arr[idx] = updated;
  return updated;
}
function removeById(table, id) {
  const arr = store[table];
  if (!arr) return false;
  const idx = arr.findIndex((r) => r.id === id);
  if (idx === -1) return false;
  arr.splice(idx, 1);
  return true;
}

// ---------- domain-specific ----------
function seedDemoRequests() {
  if (store.requests.length > 0) return;
  const types = ['openai', 'anthropic', 'azure'];
  const methods = ['POST', 'POST', 'GET'];
  const statuses = [200, 200, 200, 429, 500];
  const base = Date.now();
  for (let i = 0; i < 20; i++) {
    const ak = store.api_keys[i % store.api_keys.length];
    const ap = store.account_pool[i % store.account_pool.length];
    const rt = 200 + Math.floor(Math.random() * 1200);
    const cost = Number((Math.random() * 0.05).toFixed(4));
    store.requests.push({
      id: nextId('requests'),
      api_key_id: ak.id,
      account_pool_id: ap.id,
      request_method: 'POST',
      request_url: 'https://api.example.com/v1/chat/completions',
      request_headers: { 'content-type': 'application/json' },
      request_body: { model: 'demo-model', messages: [{ role: 'user', content: 'hello' }] },
      response_status: statuses[Math.floor(Math.random() * statuses.length)],
      response_headers: { 'content-type': 'application/json' },
      response_body: { id: uuidv4(), choices: [{ message: { role: 'assistant', content: 'hi' } }] },
      response_time_ms: rt,
      cost,
      created_at: new Date(base - (19 - i) * 3600000).toISOString(),
    });
  }
}
seedDemoRequests();

function stats() {
  const users = store.users.length;
  const apiKeys = store.api_keys.length;
  const requests = store.requests.length;
  const totalCost = Number(store.requests.reduce((s, r) => s + (r.cost || 0), 0).toFixed(4));
  const avgRT = requests
    ? Number((store.requests.reduce((s, r) => s + (r.response_time_ms || 0), 0) / requests).toFixed(0))
    : 0;
  return { users, apiKeys, requests, totalCost, avgRT };
}

module.exports = { store, findAll, findById, create, updateById, removeById, stats, nextId };
