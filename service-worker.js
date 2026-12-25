const CACHE_NAME = "my-app-v1";

const FILES_TO_CACHE = [
    "./",
    "./index.html",
    "./main.js",
    "./storage.js",
    "./backend.py",
    "./manifest.json",

    "./icon-192.png",
    "./icon-512.png",
    "./apple-touch-icon.png",

    "./pyodide/pyodide.js",
    "./pyodide/pyodide.mjs",
    "./pyodide/pyodide.asm.mjs",
    "./pyodide/pyodide.asm.wasm",
    "./pyodide/python_stdlib.zip",
    "./pyodide/pyodide-lock.json"
];
self.addEventListener("install", function(event) {

    event.waitUntil(
        caches.open(CACHE_NAME)
            .then(function(cache) {

                console.log("Caching application files");

                return cache.addAll(FILES_TO_CACHE);

            })
    );

});
self.addEventListener("activate", function(event) {

    event.waitUntil(
        caches.keys().then(function(keys) {

            return Promise.all(
                keys.map(function(key) {

                    if (
                        key.startsWith("my-app-") &&
                        key !== CACHE_NAME
                    ) {
                        return caches.delete(key);
                    }

                })
            );

        }).then(function() {
            return self.clients.claim();
        })
    );

});
self.addEventListener("fetch", function(event) {

    const request = event.request;

    if (request.method !== "GET") {
        return;
    }

    const url = new URL(request.url);

    // Only handle requests from our own website
    if (url.origin !== self.location.origin) {
        return;
    }

    // Handle opening the application
    if (request.mode === "navigate") {

        event.respondWith(
            caches.open(CACHE_NAME).then(function(cache) {

                return cache.match("./index.html")
                    .then(function(response) {

                        return response || fetch(request);

                    });

            })
        );

        return;
    }

    // Handle application resources
    event.respondWith(
        caches.match(request).then(function(response) {

            if (response) {
                return response;
            }

            return fetch(request);

        })
    );

});
