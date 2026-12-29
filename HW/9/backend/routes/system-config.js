'use strict';

const express = require('express');
const router = express.Router();
const { findAll, findById, create, updateById, removeById } = require('../store');

router.get('/', (_req, res) => res.json(findAll('system_config')));
router.get('/:id', (req, res) => {
  const c = findById('system_config', Number(req.params.id));
  if (!c) return res.status(404).json({ error: 'not_found' });
  res.json(c);
});
router.post('/', (req, res) => {
  const { config_key, config_value, description } = req.body;
  if (!config_key || config_value === undefined) {
    return res.status(400).json({ error: 'config_key and config_value are required' });
  }
  res.status(201).json(create('system_config', { config_key, config_value, description }));
});
router.put('/:id', (req, res) => {
  const updated = updateById('system_config', Number(req.params.id), req.body);
  if (!updated) return res.status(404).json({ error: 'not_found' });
  res.json(updated);
});
router.delete('/:id', (req, res) => {
  const ok = removeById('system_config', Number(req.params.id));
  if (!ok) return res.status(404).json({ error: 'not_found' });
  res.json({ ok: true });
});

module.exports = router;
