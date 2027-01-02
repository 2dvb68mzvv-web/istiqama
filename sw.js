const CACHE='istiqama-offline-v17';
const ASSETS=['./','./index.html','./style.css','./app.js','./app.js?v=13','./adhkar.js','./adhkar.js?v=2','./hadiths.js','./hadiths.js?v=1','./mosques.js','./mosques.js?v=2','./kahf.js?v=4','./assets/fonts/amiri-quran-arabic.woff2','./manifest.webmanifest','./assets/icon-192.png','./assets/icon-512.png'];
self.addEventListener('install',event=>{event.waitUntil(caches.open(CACHE).then(cache=>cache.addAll(ASSETS.map(url=>new Request(url,{cache:'reload'})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',event=>{event.waitUntil(caches.keys().then(names=>Promise.all(names.filter(n=>n.startsWith('istiqama-offline-')&&n!==CACHE).map(n=>caches.delete(n)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',event=>{
 const request=event.request,url=new URL(request.url);
 if(request.method!=='GET'||url.origin!==self.location.origin)return;
 const shell=request.mode==='navigate'||/\/(app\.js|style\.css)$/.test(url.pathname);
 if(shell){event.respondWith((async()=>{const cache=await caches.open(CACHE);try{const response=await fetch(new Request(request,{cache:'no-cache'}));if(response.ok){await cache.put(request,response.clone());return response}const cached=await cache.match(request);return cached||response}catch(error){const cached=await cache.match(request)||(request.mode==='navigate'?await cache.match('./index.html'):null);if(cached)return cached;throw error}})());return}
 event.respondWith(caches.open(CACHE).then(async cache=>{const cached=await cache.match(request);if(cached)return cached;const response=await fetch(request);if(response.ok)await cache.put(request,response.clone());return response}));
});
