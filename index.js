/* ================= UMUMIY SOZLAMALAR ================= */
const IMAGES_DIR = "";   // APK ichidagi rasmlar papkasi (masalan "images/")
// APK ichida rasm topilmasa, shu manzildan olinadi (oxirida / bo'lsin). Kerak bo'lmasa "" qiling.
const REMOTE_IMAGES_BASE = "https://github.com/XakimovAzizbek/DexoGallery/releases/download/1/";
// gallery.txt ni internetdan ham olish uchun to'g'ridan-to'g'ri havola (ixtiyoriy). Masalan raw.githubusercontent.com havolasi.
const REMOTE_GALLERY_URL = "";
const SAVED_KEY = "dexo_saved_pins";
const GALLERY_CACHE_KEY = "dexo_gallery_cache";

/* ================= YORDAMCHI FUNKSIYALAR ================= */
function isRemote(u) {
  return /^https?:\/\//i.test(u);
}

function resolveImageSrc(photo) {
  if (isRemote(photo)) return photo;
  return IMAGES_DIR + encodeURI(photo);
}

function remoteImageSrc(photo) {
  if (isRemote(photo)) return photo;
  return REMOTE_IMAGES_BASE ? REMOTE_IMAGES_BASE + encodeURI(photo) : "";
}

function lsGet(key) {
  try { return localStorage.getItem(key); } catch (e) { return null; }
}

function lsSet(key, value) {
  try { localStorage.setItem(key, value); } catch (e) {}
}

/* fetch() APK (file://) ichida ishlamaydi, shuning uchun XMLHttpRequest ishlatamiz */
function xhrText(url, timeout) {
  return new Promise((resolve, reject) => {
    const x = new XMLHttpRequest();
    x.open("GET", url, true);
    x.timeout = timeout || 10000;
    x.onload = () => {
      const ok = (x.status >= 200 && x.status < 300) || (x.status === 0 && x.responseText);
      if (ok) resolve(x.responseText);
      else reject(new Error("HTTP " + x.status));
    };
    x.onerror = () => reject(new Error("network"));
    x.ontimeout = () => reject(new Error("timeout"));
    x.send();
  });
}

function fetchBlob(url) {
  return new Promise((resolve, reject) => {
    const x = new XMLHttpRequest();
    x.open("GET", url, true);
    x.responseType = "blob";
    x.timeout = 20000;
    x.onload = () => {
      const ok = x.response && (x.status === 0 || (x.status >= 200 && x.status < 300));
      if (ok) resolve(x.response);
      else reject(new Error("HTTP " + x.status));
    };
    x.onerror = () => reject(new Error("network"));
    x.ontimeout = () => reject(new Error("timeout"));
    x.send();
  });
}

function parseGalleryText(text) {
  return text
    .replace(/^\uFEFF/, "")
    .replace(/\r/g, "")
    .split(/\n\s*\n/)
    .map(block => {
      const item = {};
      block.split("\n").forEach(line => {
        const idx = line.indexOf(":");
        if (idx === -1) return;
        const key = line.slice(0, idx).trim().toLowerCase();
        const value = line.slice(idx + 1).trim();
        if (key) item[key] = value;
      });
      return item;
    });
}

/* gallery.txt ni yuklash: 1) APK/lokal  2) internet  3) oxirgi saqlangan nusxa */
async function loadGallery() {
  const sources = ["gallery.txt"];
  if (REMOTE_GALLERY_URL) sources.push(REMOTE_GALLERY_URL);

  for (const src of sources) {
    try {
      let url = src;
      if (isRemote(src)) url += (src.includes("?") ? "&" : "?") + "t=" + Date.now();
      const text = await xhrText(url, 10000);
      if (text && text.trim()) {
        lsSet(GALLERY_CACHE_KEY, text);
        return parseGalleryText(text);
      }
    } catch (e) {}
  }

  const cached = lsGet(GALLERY_CACHE_KEY);
  if (cached) return parseGalleryText(cached);
  throw new Error("gallery.txt yuklanmadi");
}

function getSaved() {
  try {
    return JSON.parse(lsGet(SAVED_KEY)) || [];
  } catch (e) {
    return [];
  }
}

function setSaved(list) {
  lsSet(SAVED_KEY, JSON.stringify(list));
}

/* Rasmni avval lokal, xato bo'lsa internetdan yuklaydi */
function setupImage(img, photo) {
  const local = resolveImageSrc(photo);
  const remote = remoteImageSrc(photo);
  let triedRemote = isRemote(photo) || !remote || local === remote;

  img.onerror = () => {
    if (!triedRemote) {
      triedRemote = true;
      img.src = remote;
    } else {
      img.onerror = null;
      img.style.minHeight = "140px";
      img.style.background = "#222";
    }
  };
  img.src = local;
}

/* Rasmni telefon galereyasiga saqlash */
async function downloadImage(item) {
  const local = resolveImageSrc(item.photo);
  const remote = remoteImageSrc(item.photo);
  const httpUrl = isRemote(local) ? local : remote;
  const fileName = (item.photo.split("/").pop().split("?")[0]) || "image.jpg";

  // 1) APK (native) ko'prik bo'lsa: Android.saveImage(url, fileName)
  try {
    if (window.Android && typeof window.Android.saveImage === "function") {
      const abs = new URL(httpUrl || local, location.href).href;
      window.Android.saveImage(abs, fileName);
      showToast(t("toast_saving_native"));
      return;
    }
  } catch (e) {}

  // 2) Telegram Mini App
  try {
    const tg = window.Telegram && window.Telegram.WebApp;
    if (tg && typeof tg.downloadFile === "function" && httpUrl &&
        tg.isVersionAtLeast && tg.isVersionAtLeast("8.0")) {
      tg.downloadFile({ url: httpUrl, file_name: fileName });
      return;
    }
  } catch (e) {}

  // 3) Brauzer / WebView: blob olib, ulashish yoki yuklab olish
  showToast(t("toast_saving"));
  for (const url of [local, remote].filter(Boolean)) {
    try {
      const blob = await fetchBlob(url);
      let file = null;
      try { file = new File([blob], fileName, { type: blob.type || "image/jpeg" }); } catch (e) {}

      if (file && navigator.canShare && navigator.canShare({ files: [file] })) {
        await navigator.share({ files: [file] });
        return;
      }

      const objUrl = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = objUrl;
      a.download = fileName;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(objUrl), 10000);
      showToast(t("toast_saved"));
      return;
    } catch (e) {
      if (e && e.name === "AbortError") return;
    }
  }

  // 4) Oxirgi chora: rasmni ochish (bosib turib saqlash mumkin)
  const openUrl = httpUrl || local;
  if (!window.open(openUrl, "_blank")) location.href = openUrl;
  showToast(t("toast_opened"));
}

function showToast(msg) {
  const toast = document.getElementById("toast");
  if (!toast) return;
  toast.textContent = msg;
  toast.classList.add("show");
  clearTimeout(showToast._t);
  showToast._t = setTimeout(() => toast.classList.remove("show"), 1800);
}

function closeAllPopups() {
  document.querySelectorAll(".pin-popup").forEach(p => (p.hidden = true));
}

/* ================= INTRO VIDEO ================= */
(function initIntroSplash() {
  const splash = document.getElementById("introSplash");
  const video = document.getElementById("introVideo");
  if (!splash || !video) return;

  let dismissed = false;

  function dismiss() {
    if (dismissed) return;
    dismissed = true;
    splash.classList.add("hide");
    setTimeout(() => splash.remove(), 450);
  }

  const fallbackTimer = setTimeout(dismiss, 4000);

  video.addEventListener("ended", () => {
    clearTimeout(fallbackTimer);
    dismiss();
  });

  video.addEventListener("error", () => {
    clearTimeout(fallbackTimer);
    dismiss();
  });

  video.muted = false;
  const playPromise = video.play();
  if (playPromise && playPromise.catch) {
    playPromise.catch(() => {
      video.muted = true;
      video.play().catch(() => dismiss());
    });
  }
})();

/* ================= SAQLASH ================= */
function savePin(item) {
  const saved = getSaved();
  if (saved.some(p => p.photo === item.photo)) {
    showToast(t("toast_already"));
    return;
  }
  saved.unshift(item);
  setSaved(saved);
  showToast(t("toast_pin_saved"));
}

/* ================= REKLAMA ================= */
const AD_LINK = "https://asiafilm.org/4/a60a6b2653d0de75838037d5fa8d667d";

function fitAdFrame(box, frame) {
  const boxW = box.clientWidth;
  const boxH = box.clientHeight;
  if (!boxW || !boxH) return;

  const virtualW = 380;
  const scale = Math.min(1, boxW / virtualW);
  frame.style.width = virtualW + "px";
  frame.style.height = (boxH / scale) + "px";
  frame.style.transform = `scale(${scale})`;
}

function createAdPinCard() {
  const pin = document.createElement("div");
  pin.className = "pin ad-pin";

  const box = document.createElement("div");
  box.className = "ad-box ad-link";

  const label = document.createElement("span");
  label.className = "ad-label";
  label.dataset.i18n = "ad_label";
  label.textContent = t("ad_label");

  const frame = document.createElement("iframe");
  frame.className = "ad-frame";
  frame.src = AD_LINK;
  frame.loading = "lazy";
  frame.title = "Advertisement";
  frame.setAttribute("scrolling", "auto");
  frame.setAttribute("sandbox", "allow-scripts allow-same-origin allow-forms");

  box.append(label, frame);
  pin.appendChild(box);

  requestAnimationFrame(() => fitAdFrame(box, frame));
  window.addEventListener("resize", () => fitAdFrame(box, frame));

  return pin;
}

/* ================= PIN KARTA ================= */
/* Rasmni view.html da ochish */
function openView(item) {
  const src = isRemote(item.photo)
    ? item.photo
    : (remoteImageSrc(item.photo) || resolveImageSrc(item.photo));
  location.href = "view.html?img=" + encodeURIComponent(src);
}

function createPinCard(item) {
  const pin = document.createElement("div");
  pin.className = "pin";

  const img = document.createElement("img");
  img.loading = "lazy";
  img.alt = item.name || "";
  img.draggable = false;
  setupImage(img, item.photo);

  const menuBtn = document.createElement("button");
  menuBtn.className = "pin-menu-btn";
  menuBtn.setAttribute("aria-label", "...");
  menuBtn.innerHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><line x1="4" y1="6" x2="20" y2="6"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="18" x2="20" y2="18"/></svg>`;

  const popup = document.createElement("div");
  popup.className = "pin-popup";
  popup.hidden = true;

  const saveGalleryBtn = document.createElement("button");
  saveGalleryBtn.dataset.i18n = "menu_save_gallery";
  saveGalleryBtn.textContent = t("menu_save_gallery");
  saveGalleryBtn.onclick = e => {
    e.stopPropagation();
    downloadImage(item);
    closeAllPopups();
  };

  const savePinBtn = document.createElement("button");
  savePinBtn.dataset.i18n = "menu_save_pin";
  savePinBtn.textContent = t("menu_save_pin");
  savePinBtn.onclick = e => {
    e.stopPropagation();
    savePin(item);
    closeAllPopups();
  };

  popup.append(saveGalleryBtn, savePinBtn);

  menuBtn.onclick = e => {
    e.stopPropagation();
    const wasHidden = popup.hidden;
    closeAllPopups();
    popup.hidden = !wasHidden;
  };

  const caption = document.createElement("div");
  caption.className = "pin-caption";
  caption.textContent = item.name || "";

  pin.append(img, menuBtn, popup, caption);

  // Uzoq bosganda link/menyu chiqmasin
  pin.addEventListener("contextmenu", e => e.preventDefault());
  pin.addEventListener("dragstart", e => e.preventDefault());

  // Bir marta bosilganda rasm view.html da ochiladi
  pin.addEventListener("click", e => {
    if (e.target.closest(".pin-menu-btn, .pin-popup")) return;
    openView(item);
  });

  return pin;
}

/* ================= BOSHLASH ================= */
async function init() {
  const feed = document.getElementById("feed");
  const empty = document.getElementById("emptyState");
  try {
    const items = (await loadGallery()).filter(item => item.photo || item.ads);
    if (!items.length) {
      empty.hidden = false;
      return;
    }
    items.forEach(item => {
      if (item.ads && item.ads.toLowerCase() === "on") {
        feed.appendChild(createAdPinCard());
      } else if (item.photo) {
        feed.appendChild(createPinCard(item));
      }
    });
  } catch (err) {
    empty.hidden = false;
    empty.dataset.i18n = "load_error";
    empty.textContent = t("load_error");
  }
}

document.addEventListener("click", closeAllPopups);
initLangPicker(document.getElementById("langPicker"));
init();