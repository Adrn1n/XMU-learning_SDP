'use strict';

const express = require('express');
const router = express.Router();
const { findAll, findById, create, updateById, removeById } = require('../store');

// GET /api/users
router.get('/', (_req, res) => {
  const list = findAll('users').map(({ password_hash, ...u }) => u);
  res.json(list);
});

// GET /api/users/:id
router.get('/:id', (req, res) => {
  const u = findById('users', Number(req.params.id));
  if (!u) return res.status(404).json({ error: 'not_found' });
  const { password_hash, ...rest } = u;
  res.json(rest);
});

// POST /api/users
router.post('/', (req, res) => {
  const { username, email, password_hash, full_name, role, status } = req.body;
  if (!username || !email || !password_hash) {
    return res.status(400).json({ error: 'username, email, password_hash are required' });
  }
  const created = create('users', { username, email, password_hash, full_name, role: role || 'user', status: status || 'active' });
  const { password_hash: _pw, ...u } = created;
  res.status(201).json(u);
});

// PUT /api/users/:id
router.put('/:id', (req, res) => {
  const updated = updateById('users', Number(req.params.id), req.body);
  if (!updated) return res.status(404).json({ error: 'not_found' });
  const { password_hash, ...u } = updated;
  res.json(u);
});

// DELETE /api/users/:id
router.delete('/:id', (req, res) => {
  const ok = removeById('users', Number(req.params.id));
  if (!ok) return res.status(404).json({ error: 'not_found' });
  res.json({ ok: true });
});

module.exports = router;
