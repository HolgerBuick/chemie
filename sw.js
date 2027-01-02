// Netz zuerst, damit neue Stände sofort ankommen; ohne Netz aus dem Speicher. Bei neuen Dateien: Liste und Nummer ändern.
const C = 'chemie-29', DATEIEN = ['./', 'stil.css', '/baukasten/aussehen.js', '/baukasten/stand.js', '/baukasten/menue.js', '/baukasten/drehen.js', 'manifest.webmanifest', 'js/app.js', 'js/daten.js', 'js/netz.js', 'js/szene.js', 'js/darstellungen.js', 'js/baukasten.js',
  'lib/three.module.min.js', 'lib/three.core.min.js', 'lib/OrbitControls.js', 'lib/three-LICENSE', 'daten/molekuele.json', 'daten/namen.json', 'bilder/icon-192.png', 'bilder/icon-512.png'];
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(C).then(c => c.addAll(DATEIEN.map(d => new Request(d, { cache:'reload' }))))); });
self.addEventListener('activate', e => e.waitUntil((async () => {
  // nur eigene alte Speicher löschen, andere Apps teilen sich die Adresse
  for (const k of await caches.keys()) if (k.startsWith('chemie-') && k !== C) await caches.delete(k);
  await self.clients.claim();
})()));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(a => { if (a.ok) { const k = a.clone(); caches.open(C).then(c => c.put(u.pathname, k)); } return a; })
    .catch(async () => { const c = await caches.open(C); return (await c.match(u.pathname)) || (e.request.mode === 'navigate' && await c.match('./')) || Response.error(); }));
});
