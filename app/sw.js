/* HSK Từng Bước: service worker giúp app mở được khi mất mạng.
   Nguyên tắc: luôn ưu tiên bản mới trên mạng (để bản cập nhật tới người học ngay),
   chỉ dùng bản đã lưu khi không có mạng. Riêng file âm thanh và thư viện có số phiên bản cố định thì dùng bản đã lưu cho nhanh. */
const VER = "v1";
const PAGES = "hsk-pages-" + VER, AUDIO = "hsk-audio-" + VER, LIBS = "hsk-libs-" + VER;
const KEEP = [PAGES, AUDIO, LIBS];
const SHELL = ["./", "manifest.webmanifest", "logo.svg", "apple-touch-icon.png", "icons/icon-192.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(PAGES).then(c => c.addAll(SHELL)).catch(() => {}).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("hsk-") && !KEEP.includes(k)).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

// Trang gửi danh sách file vừa tải lần đầu để lưu sẵn, lần sau mất mạng vẫn mở được
self.addEventListener("message", e => {
  const d = e.data || {};
  if (d.type === "warm" && Array.isArray(d.urls)) {
    e.waitUntil(caches.open(PAGES).then(c => Promise.all(d.urls.slice(0, 60).map(u =>
      c.match(u).then(hit => hit || fetch(u).then(r => r.ok ? c.put(u, r) : 0)).catch(() => {})))));
  }
});

const LIB_HOSTS = ["fonts.googleapis.com", "fonts.gstatic.com", "cdn.jsdelivr.net"];

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin === location.origin) {
    if (!url.pathname.startsWith(new URL("./", self.registration.scope).pathname)) return;
    if (url.pathname.endsWith("/sw.js")) return;
    if (url.pathname.includes("/audio/")) { e.respondWith(cacheFirst(req, AUDIO, 800)); return; }
    if (req.headers.has("range")) return;
    e.respondWith(networkFirst(req));
    return;
  }
  if (LIB_HOSTS.includes(url.hostname)) e.respondWith(cacheFirst(req, LIBS, 80));
  // Đăng nhập, lưu tiến độ, dịch… luôn đi thẳng lên mạng, không lưu
});

async function networkFirst(req) {
  const c = await caches.open(PAGES);
  try {
    const r = await fetch(req);
    if (r.ok && r.type === "basic") c.put(req, r.clone()).catch(() => {});
    return r;
  } catch (err) {
    const hit = await c.match(req, { ignoreSearch: req.mode === "navigate" }) || (req.mode === "navigate" && await c.match("./"));
    if (hit) return hit;
    throw err;
  }
}
async function cacheFirst(req, name, max) {
  const c = await caches.open(name);
  const hit = await c.match(req);
  if (hit) return hit;
  const r = await fetch(req);
  if (r.ok || r.type === "opaque") {
    c.put(req, r.clone()).then(() => trim(c, max)).catch(() => {});
  }
  return r;
}
async function trim(c, max) {
  const ks = await c.keys();
  for (let i = 0; i < ks.length - max; i++) await c.delete(ks[i]);
}
