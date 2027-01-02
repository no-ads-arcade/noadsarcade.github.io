// Offline play. Pages try the network first so updates arrive, then fall back to the saved copy.
// When you add a game, add its files to FILES and raise the number in CACHE.
const CACHE = 'arcade-9';
const FILES = ['./', 'manifest.webmanifest', 'fonts/Anton-Regular.ttf', 'icons/icon-180.png', 'icons/icon-192.png',
  'laser-legion/', 'laser-legion/manifest.webmanifest', 'laser-legion/icon-180.png', 'laser-legion/icon-192.png',
  'laser-legion/img/level.jpg', 'laser-legion/img/tank.jpg', 'laser-legion/img/queen.jpg',
  'saucer-stand/', 'saucer-stand/manifest.webmanifest', 'saucer-stand/icon-180.png', 'saucer-stand/icon-192.png',
  'saucer-stand/img/horde.jpg', 'saucer-stand/img/mine.jpg', 'saucer-stand/img/siren.jpg'];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('arcade-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  const save = r => { if (r.ok) { const copy = r.clone(); e.waitUntil(caches.open(CACHE).then(c => c.put(e.request, copy))); } return r; };
  if (e.request.mode === 'navigate') {
    const slow = new Promise((_, no) => setTimeout(no, 4000));
    e.respondWith(Promise.race([fetch(e.request).then(save), slow]).catch(() => caches.match(e.request, { ignoreSearch: true }).then(r => r || fetch(e.request))));
  } else e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(save)));
});
