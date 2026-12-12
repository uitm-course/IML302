const CACHE_NAME = "iml302-prep-v3";
const ASSETS = [
  "./",
  "./index.html",
  "./study-bank.html",
  "./flashcards.html",
  "./notes.html",
  "./chapter-1.html",
  "./chapter-2.html",
  "./chapter-3.html",
  "./chapter-4.html",
  "./chapter-5.html",
  "./chapter-6.html",
  "./chapter-7.html",
  "./section-b-1.html",
  "./section-b-2.html",
  "./section-b-3.html",
  "./section-b-4.html",
  "./section-b-5.html",
  "./section-b-6.html",
  "./section-b-7.html",
  "./vendor/metro/css/metro-all.min.css",
  "./vendor/metro/mif/metro.woff",
  "./vendor/metro/mif/metro.ttf",
  "./styles.css",
  "./core.js",
  "./app.js",
  "./quiz.js",
  "./section-b.js",
  "./flashcards.js",
  "./notes.js",
  "./icon.svg",
  "./manifest.webmanifest",
  "./data/hub-summary.js",
  "./data/exams.js",
  "./data/flashcards.js",
  "./data/notes.js",
  "./data/chapter-1.js",
  "./data/chapter-2.js",
  "./data/chapter-3.js",
  "./data/chapter-4.js",
  "./data/chapter-5.js",
  "./data/chapter-6.js",
  "./data/chapter-7.js",
  "./data/section-b-1.js",
  "./data/section-b-2.js",
  "./data/section-b-3.js",
  "./data/section-b-4.js",
  "./data/section-b-5.js",
  "./data/section-b-6.js",
  "./data/section-b-7.js"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS)).catch(() => {})
  );
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener("fetch", (event) => {
  if (event.request.method !== "GET") return;
  const url = new URL(event.request.url);
  if (url.origin !== self.location.origin) return;

  event.respondWith(
    caches.match(event.request).then((cached) => {
      const fetchPromise = fetch(event.request)
        .then((res) => {
          if (res && res.ok) {
            const copy = res.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy));
          }
          return res;
        })
        .catch(() => cached);
      return cached || fetchPromise;
    })
  );
});
