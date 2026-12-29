'use strict';

const express = require('express');
const router = express.Router();
const { findAll, findById, create, updateById, removeById } = require('../store');

router.get('/', (_req, res) => res.json(findAll('recharges')));
router.get('/:id', (req, res) => {
  const r = findById('recharges', Number(req.params.id));
  if (!r) return res.status(404).json({ error: 'not_found' });
  res.json(r);
});
router.post('/', (req, res) => {
  const { user_id, amount, payment_method, transaction_id, status } = req.body;
  if (!user_id || amount === undefined || !payment_method || !transaction_id) {
    return res.status(400).json({ error: 'user_id, amount, payment_method, transaction_id are required' });
  }
  res.status(201).json(create('recharges', { user_id, amount, payment_method, transaction_id, status: status || 'completed' }));
});
router.put('/:id', (req, res) => {
  const updated = updateById('recharges', Number(req.params.id), req.body);
  if (!updated) return res.status(404).json({ error: 'not_found' });
  res.json(updated);
});
router.delete('/:id', (req, res) => {
  const ok = removeById('recharges', Number(req.params.id));
  if (!ok) return res.status(404).json({ error: 'not_found' });
  res.json({ ok: true });
});

module.exports = router;
