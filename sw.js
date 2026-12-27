const CACHE = "arapca-public-v13";
const ASSETS = ["./", "./index.html", "./style.css", "./lessons.js", "./app.js","./course.html","./course.css","./course-data.js","./course.js","./view.js","./downloads.js","./path.css","./path-active-ids.js","./path-common.js","./path-home.js","./path-course.js","./legacy-route.js","./kelimeler.html","./dilbilgisi.html","./tekrar.html","./sureler.html","./gunluk.html","./pdf-notlari.html","./kaynaklar.html"];
self.addEventListener("install", event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(ASSETS)));
});
self.addEventListener("activate", event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith("arapca-public-") && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", event => {
  const url = new URL(event.request.url);
  url.hash = "";
  if (event.request.method !== "GET" || url.origin !== self.location.origin ||
      !ASSETS.some(x => new URL(x, self.registration.scope).href === url.href)) return;
  event.respondWith(caches.match(url.href, {cacheName:CACHE}).then(hit => hit || fetch(event.request)));
});