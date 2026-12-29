'use strict';

const express = require('express');
const router = express.Router();
const { findAll, findById, create, updateById, removeById } = require('../store');

router.get('/', (_req, res) => res.json(findAll('scheduling_strategies')));
router.get('/:id', (req, res) => {
  const s = findById('scheduling_strategies', Number(req.params.id));
  if (!s) return res.status(404).json({ error: 'not_found' });
  res.json(s);
});
router.post('/', (req, res) => {
  const { name, description, strategy_config, status, created_by } = req.body;
  if (!name || !strategy_config || created_by === undefined) {
    return res.status(400).json({ error: 'name, strategy_config, created_by are required' });
  }
  res.status(201).json(create('scheduling_strategies', { name, description, strategy_config, status: status || 'active', created_by }));
});
router.put('/:id', (req, res) => {
  const updated = updateById('scheduling_strategies', Number(req.params.id), req.body);
  if (!updated) return res.status(404).json({ error: 'not_found' });
  res.json(updated);
});
router.delete('/:id', (req, res) => {
  const ok = removeById('scheduling_strategies', Number(req.params.id));
  if (!ok) return res.status(404).json({ error: 'not_found' });
  res.json({ ok: true });
});

module.exports = router;
