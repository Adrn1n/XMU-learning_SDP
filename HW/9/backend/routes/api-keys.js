'use strict';

const express = require('express');
const router = express.Router();
const { findAll, findById, create, updateById, removeById } = require('../store');

router.get('/', (_req, res) => res.json(findAll('api_keys')));
router.get('/:id', (req, res) => {
  const k = findById('api_keys', Number(req.params.id));
  if (!k) return res.status(404).json({ error: 'not_found' });
  res.json(k);
});
router.post('/', (req, res) => {
  const { user_id, key_hash, description, status, expires_at } = req.body;
  if (!user_id || !key_hash) return res.status(400).json({ error: 'user_id and key_hash are required' });
  res.status(201).json(create('api_keys', { user_id, key_hash, description, status: status || 'active', expires_at }));
});
router.put('/:id', (req, res) => {
  const updated = updateById('api_keys', Number(req.params.id), req.body);
  if (!updated) return res.status(404).json({ error: 'not_found' });
  res.json(updated);
});
router.delete('/:id', (req, res) => {
  const ok = removeById('api_keys', Number(req.params.id));
  if (!ok) return res.status(404).json({ error: 'not_found' });
  res.json({ ok: true });
});

module.exports = router;
