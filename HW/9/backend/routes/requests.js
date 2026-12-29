'use strict';

const express = require('express');
const router = express.Router();
const { findAll, findById, create, removeById } = require('../store');

router.get('/', (_req, res) => {
  // newest first, limit 200
  const list = findAll('requests').sort((a, b) => new Date(b.created_at) - new Date(a.created_at)).slice(0, 200);
  res.json(list);
});
router.get('/:id', (req, res) => {
  const r = findById('requests', Number(req.params.id));
  if (!r) return res.status(404).json({ error: 'not_found' });
  res.json(r);
});
router.post('/', (req, res) => {
  const {
    api_key_id, account_pool_id, request_method, request_url,
    request_headers, request_body, response_status, response_headers,
    response_body, response_time_ms, cost,
  } = req.body;
  if (!api_key_id || !account_pool_id || !request_method || !request_url) {
    return res.status(400).json({ error: 'api_key_id, account_pool_id, request_method, request_url are required' });
  }
  res.status(201).json(create('requests', {
    api_key_id, account_pool_id, request_method, request_url,
    request_headers, request_body, response_status, response_headers,
    response_body, response_time_ms, cost: cost || 0,
  }));
});
router.delete('/:id', (req, res) => {
  const ok = removeById('requests', Number(req.params.id));
  if (!ok) return res.status(404).json({ error: 'not_found' });
  res.json({ ok: true });
});

module.exports = router;
