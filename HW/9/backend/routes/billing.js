'use strict';

const express = require('express');
const router = express.Router();
const { findAll, findById, create, updateById, removeById } = require('../store');

router.get('/', (_req, res) => res.json(findAll('billing')));
router.get('/:id', (req, res) => {
  const b = findById('billing', Number(req.params.id));
  if (!b) return res.status(404).json({ error: 'not_found' });
  res.json(b);
});
router.post('/', (req, res) => {
  const { user_id, billing_period, request_count, total_cost, status } = req.body;
  if (!user_id || !billing_period || request_count === undefined || total_cost === undefined) {
    return res.status(400).json({ error: 'user_id, billing_period, request_count, total_cost are required' });
  }
  res.status(201).json(create('billing', { user_id, billing_period, request_count, total_cost, status: status || 'pending' }));
});
router.put('/:id', (req, res) => {
  const updated = updateById('billing', Number(req.params.id), req.body);
  if (!updated) return res.status(404).json({ error: 'not_found' });
  res.json(updated);
});
router.delete('/:id', (req, res) => {
  const ok = removeById('billing', Number(req.params.id));
  if (!ok) return res.status(404).json({ error: 'not_found' });
  res.json({ ok: true });
});

module.exports = router;
