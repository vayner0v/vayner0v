import assert from 'node:assert/strict';
import { once } from 'node:events';
import { createServer } from 'node:http';
import { setTimeout as aspetta } from 'node:timers/promises';

const limiteMs = 500;
const fineCorpo = Promise.withResolvers();
let tentativi = 0;

const server = createServer((richiesta, risposta) => {
  if (richiesta.url === '/orario') {
    tentativi++;
    if (tentativi === 1) return; // La prima richiesta rimane aperta.
    risposta.end('19:00');
    return;
  }
  if (richiesta.url === '/parziale') {
    risposta.writeHead(200, { 'Content-Type': 'text/plain; charset=utf-8' });
    risposta.write('19:');
    fineCorpo.promise.then(() => risposta.end('00'));
    return;
  }
  risposta.writeHead(404).end();
});

async function attendiIntestazioni(url) {
  const controllo = new AbortController();
  const timer = setTimeout(() => controllo.abort(), limiteMs);
  try {
    return await fetch(url, { signal: controllo.signal });
  } finally {
    clearTimeout(timer);
  }
}

try {
  server.listen(0, '127.0.0.1');
  await once(server, 'listening');
  const base = 'http://127.0.0.1:' + server.address().port;

  await assert.rejects(attendiIntestazioni(base + '/orario'), { name: 'AbortError' });
  assert.equal(tentativi, 1);
  console.log('A · Prima richiesta interrotta in attesa delle intestazioni.');

  const ritentativo = await attendiIntestazioni(base + '/orario');
  assert.equal(ritentativo.status, 200);
  assert.equal(await ritentativo.text(), '19:00');
  assert.equal(tentativi, 2);
  console.log('A · Secondo tentativo sullo stesso URL: orario completo (19:00).');

  const parziale = await attendiIntestazioni(base + '/parziale');
  assert.equal(parziale.status, 200);
  const testo = parziale.text();
  const stato = await Promise.race([
    testo.then(() => 'completo'),
    aspetta(2 * limiteMs, 'in attesa'),
  ]);
  assert.equal(stato, 'in attesa');
  console.log('B · Stato 200 ricevuto. Un secondo dopo, il testo è ancora incompleto.');

  fineCorpo.resolve();
  assert.equal(await testo, '19:00');
  console.log('B · Arrivano gli ultimi due caratteri. Ora si può mostrare 19:00.');
} finally {
  fineCorpo.resolve();
  server.close();
  server.closeAllConnections();
}
