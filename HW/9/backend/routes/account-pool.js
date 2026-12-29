'use strict';

const express = require('express');
const router = express.Router();
const { findAll, findById, create, updateById, removeById } = require('../store');

router.get('/', (_req, res) => res.json(findAll('account_pool')));
router.get('/:id', (req, res) => {
  const a = findById('account_pool', Number(req.params.id));
  if (!a) return res.status(404).json({ error: 'not_found' });
  res.json(a);
});
router.post('/', (req, res) => {
  const { account_type, account_id, credentials, status, usage_quota, used_quota } = req.body;
  if (!account_type || !account_id || !credentials) {
    return res.status(400).json({ error: 'account_type, account_id, credentials are required' });
  }
  res.status(201).json(create('account_pool', { account_type, account_id, credentials, status: status || 'active', usage_quota: usage_quota || 0, used_quota: used_quota || 0 }));
});
router.put('/:id', (req, res) => {
  const updated = updateById('account_pool', Number(req.params.id), req.body);
  if (!updated) return res.status(404).json({ error: 'not_found' });
  res.json(updated);
});
router.delete('/:id', (req, res) => {
  const ok = removeById('account_pool', Number(req.params.id));
  if (!ok) return res.status(404).json({ error: 'not_found' });
  res.json({ ok: true });
});

module.exports = router;
