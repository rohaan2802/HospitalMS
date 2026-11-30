const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const source = fs.readFileSync(path.join(__dirname, '../js/api.js'), 'utf8');
let response;
let demoNotice;
const mainContent = { prepend: element => { demoNotice = element; } };
const context = {
  window: {},
  fetch: async () => response,
  setTimeout,
  document: {
    getElementById: id => id === 'apiDemoNotice' ? demoNotice : null,
    createElement: () => ({ setAttribute() {} }),
    querySelector: selector => selector === '.main-content' ? mainContent : null,
  },
};
const api = vm.runInNewContext(`${source}\nAPI`, context);

async function main() {
  response = {
    ok: false,
    status: 503,
    headers: { get: () => 'application/json' },
    json: async () => ({ error: 'Database unavailable' }),
  };
  const fallback = await api.get('api/patients.php');
  assert.equal(Array.isArray(fallback), true, 'GET keeps its read-only demo fallback');
  assert.match(demoNotice.textContent, /Sample data is shown/);
  for (const [method, call] of [
    ['POST', () => api.post('api/patients.php', { name: 'Test' })],
    ['PUT', () => api.put('api/patients.php', { name: 'Test' })],
    ['DELETE', () => api.del('api/patients.php', { no: 1 })],
  ]) {
    await assert.rejects(call, /Database unavailable/, `${method} must report failure`);
  }
  response = {
    ok: true,
    status: 200,
    headers: { get: () => 'application/json' },
    json: async () => ({ data: { saved: true } }),
  };
  assert.equal((await api.post('api/patients.php', {})).saved, true);
  console.log('API fallback and write failure checks passed.');
}
main().catch(error => { console.error(error); process.exitCode = 1; });
