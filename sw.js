const CACHE='tcc-map-v42';
const FILES=[
 './','./index.html','./styles.css','./app.js','./manifest.webmanifest',
 './assets/artist-alley-layout.jpg','./assets/artist-alley-exhibitors.jpg',
 './assets/aa-label-coordinates.json','./assets/general-booth-coordinates.json','./assets/booth-directory.json','./assets/artist-directory.json','./assets/artist-directory-source.csv','./assets/venue-map.png',
 './assets/icon-192.png','./assets/icon-512.png'
];

self.addEventListener('install',event=>{
 event.waitUntil((async()=>{
  const cache=await caches.open(CACHE);
  await cache.addAll(FILES);
  await self.skipWaiting();
 })());
});

self.addEventListener('activate',event=>{
 event.waitUntil((async()=>{
  const keys=await caches.keys();
  await Promise.all(keys.filter(key=>key!==CACHE).map(key=>caches.delete(key)));
  await self.clients.claim();
 })());
});

self.addEventListener('fetch',event=>{
 const request=event.request;
 const url=new URL(request.url);
 if(request.method!=='GET'||url.origin!==self.location.origin)return;
 event.respondWith((async()=>{
  const cached=await caches.match(request);
  if(cached)return cached;
  try{
   const response=await fetch(request);
   if(response&&response.ok&&response.type==='basic'){
    const cache=await caches.open(CACHE);
    cache.put(request,response.clone());
   }
   return response;
  }catch(error){
   if(request.mode==='navigate'){
    const fallback=await caches.match('./index.html');
    if(fallback)return fallback;
   }
   throw error;
  }
 })());
});
