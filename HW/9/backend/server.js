'use strict';

const express = require('express');
const cors = require('cors');

const app = express();
const PORT = process.env.PORT || 3000;

app.use(cors());
app.use(express.json());

// ---------- health ----------
app.get('/api/health', (_req, res) => {
  res.json({ status: 'ok', service: 'onekey-cloud-backend', time: new Date().toISOString() });
});

// ---------- stats / dashboard ----------
app.get('/api/stats', (_req, res) => {
  const { stats } = require('./store');
  res.json(stats());
});

// ---------- routes ----------
app.use('/api/users', require('./routes/users'));
app.use('/api/api-keys', require('./routes/api-keys'));
app.use('/api/account-pool', require('./routes/account-pool'));
app.use('/api/scheduling-strategies', require('./routes/scheduling-strategies'));
app.use('/api/requests', require('./routes/requests'));
app.use('/api/billing', require('./routes/billing'));
app.use('/api/recharges', require('./routes/recharges'));
app.use('/api/system-config', require('./routes/system-config'));
app.use('/api/gateway', require('./routes/gateway'));

// ---------- 404 ----------
app.use((_req, res) => {
  res.status(404).json({ error: 'not_found', message: '接口不存在' });
});

// ---------- error handler ----------
app.use((err, _req, res, _next) => {
  console.error(err);
  res.status(500).json({ error: 'internal_error', message: err.message || '服务器错误' });
});

app.listen(PORT, () => {
  console.log(`OneKey 后端运行中：http://localhost:${PORT}`);
});

module.exports = app;
