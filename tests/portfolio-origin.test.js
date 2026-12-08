const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { test } = require('node:test');

const root = path.resolve(__dirname, '..');
const read = (file) => fs.readFileSync(path.join(root, file), 'utf8');
const formats = ['nginx/default.http.conf', 'nginx/default.https.conf',
  'nginx/sites/wilkinbarban.duckdns.org.http.conf', 'nginx/sites/wilkinbarban.duckdns.org.https.conf'];

test('Compose asigna el alias únicamente al servicio portfolio de la red predeterminada', () => {
  const compose = read('docker-compose.yml');
  const service = compose.match(/^  portfolio:\n([\s\S]*?)(?=^  nginx:)/m)[1];
  assert.match(service, /^    networks:\n      default:\n        aliases:\n          - portfolio-app-origin$/m);
  assert.equal(compose.match(/\bportfolio-app-origin\b/g).length, 1);
});

for (const file of formats) {
  test(file + ' resuelve solo la ruta de Portafolio sin reescribir la URI', () => {
    const conf = read(file);
    assert.match(conf, /location \/ \{\n[^}]*resolver 127\.0\.0\.11 valid=10s ipv6=off;[^}]*set \$portfolio_origin http:\/\/portfolio-app-origin:80;[^}]*proxy_pass \$portfolio_origin;/);
    assert.equal(conf.match(/proxy_pass \$portfolio_origin;/g).length, 1);
    assert.doesNotMatch(conf, /proxy_pass http:\/\/(?:portfolio|portfolio-app-origin):80;/);
    assert.match(conf, /proxy_pass http:\/\/host\.docker\.internal:3000\/widget\.js;/);
    assert.match(conf, /proxy_pass http:\/\/host\.docker\.internal:3000\/config-public;/);
  });
}
