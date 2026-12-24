const CACHE_NAME = "matheo-cache-v6";
const FILES_TO_CACHE = ["./", "./index.html", "./daten/katalog.json"];

self.addEventListener("install", (event) => {
  event.waitUntil(caches.open(CACHE_NAME).then((cache) => cache.addAll(FILES_TO_CACHE)));
  self.skipWaiting();
});

// Nur eigene alte Versionen löschen: andere Apps liegen unter derselben Adresse
self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) => Promise.all(keys.filter((k) => k.startsWith("matheo-cache-") && k !== CACHE_NAME).map((k) => caches.delete(k))))
  );
  self.clients.claim();
});

self.addEventListener("fetch", (event) => {
  const url = new URL(event.request.url);
  if (url.origin !== self.location.origin || event.request.method !== "GET") return;

  // Videos laufen am Service Worker vorbei: Safari holt sie stückweise (Range-Anfragen),
  // das verträgt sich nicht mit dem einfachen Cache. Clips brauchen deshalb Netz.
  if (url.pathname.endsWith(".mp4") || event.request.headers.has("range")) return;

  // App, Katalog und Vorschaubilder: zuerst Netz (Updates kommen sofort an), offline aus dem Cache.
  event.respondWith(
    fetch(event.request)
      .then((response) => {
        if (response && response.ok) {
          const copy = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(url.origin + url.pathname, copy));
        }
        return response;
      })
      .catch(() =>
        caches.match(event.request, { ignoreSearch: true }).then((cached) =>
          cached || (event.request.mode === "navigate" ? caches.match("./index.html") : Response.error())
        )
      )
  );
});
