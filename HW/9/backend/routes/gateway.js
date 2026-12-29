'use strict';

const express = require('express');
const router = express.Router();
const { findById } = require('../store');
const { v4: uuidv4 } = require('uuid');

// 模拟网关代理：POST /api/gateway/chat/completions
// 生产环境应按调度策略将请求转发至 account_pool 中的真实模型供应商。
router.post('/chat/completions', (req, res) => {
  const { apiKey, model, messages } = req.body;
  if (!apiKey || !model || !messages) {
    return res.status(400).json({ error: 'apiKey, model, messages are required' });
  }
  // 校验密钥
  const k = require('../store').store.api_keys.find((x) => x.key_hash === apiKey);
  if (!k) return res.status(401).json({ error: 'invalid api key' });
  if (k.status !== 'active') return res.status(403).json({ error: 'api key disabled' });
  k.last_used_at = new Date().toISOString();

  const reply = `这是对 "${Array.isArray(messages) ? messages.map((m) => m.content).join(' ') : String(messages)}" 的模拟回复（OneKey 聚合云网关演示）。`;

  // 记录一条请求
  const store = require('../store').store;
  store.requests.push({
    id: require('../store').nextId('requests'),
    api_key_id: k.id,
    account_pool_id: store.account_pool[0].id,
    request_method: 'POST',
    request_url: '/v1/chat/completions',
    request_headers: { 'content-type': 'application/json' },
    request_body: { model, messages },
    response_status: 200,
    response_headers: { 'content-type': 'application/json' },
    response_body: { id: uuidv4(), model, choices: [{ message: { role: 'assistant', content: reply } }] },
    response_time_ms: 320 + Math.floor(Math.random() * 600),
    cost: 0.0012,
    created_at: new Date().toISOString(),
  });

  res.json({
    id: uuidv4(),
    object: 'chat.completion',
    created: Math.floor(Date.now() / 1000),
    model,
    choices: [{ index: 0, message: { role: 'assistant', content: reply }, finish_reason: 'stop' }],
    usage: { prompt_tokens: 12, completion_tokens: 24, total_tokens: 36 },
    provider: 'demo',
  });
});

module.exports = router;
