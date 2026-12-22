// Restrict the cache and interception to this one Pages project.
const root = self.registration.scope;
const cacheName = 'save-point-v1-' + root;
const page = new URL('index.html', root).href;
const assets = ['manifest.webmanifest', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png']
  .map(path => new URL(path, root).href);

self.addEventListener('install', event => {
  event.waitUntil((async () => {
    const cache = await caches.open(cacheName);
    await cache.addAll([page, ...assets]);
    await self.skipWaiting();
  })());
});
self.addEventListener('activate', event => event.waitUntil(self.clients.claim()));

async function read(url) {
  const cache = await caches.open(cacheName);
  // Prefer the current deployment. Never replace a good copy with an error page.
  try {
    const response = await fetch(url, {cache: 'no-cache', signal: AbortSignal.timeout(9000)});
    if (!response.ok) return (await cache.match(url)) || response;
    try { await cache.put(url, response.clone()); } catch {}
    return response;
  } catch (error) {
    const saved = await cache.match(url);
    if (saved) return saved;
    throw error;
  }
}

self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET') return;
  const url = new URL(event.request.url);
  url.hash = url.search = '';
  if (event.request.mode === 'navigate' && (url.href === root || url.href === page)) {
    event.respondWith(read(page));
  } else if (assets.includes(url.href)) {
    event.respondWith(read(url.href));
  }
});
