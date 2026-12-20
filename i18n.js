/* ================= TIL (i18n) ================= */
const LANG_KEY = "dexo_lang";
const DEFAULT_LANG = "en";

const LANGUAGES = [
  { code: "en", flag: "🇬🇧", name: "English" },
  { code: "uz", flag: "🇺🇿", name: "O'zbekcha" },
  { code: "ru", flag: "🇷🇺", name: "Русский" },
  { code: "tr", flag: "🇹🇷", name: "Türkçe" },
  { code: "es", flag: "🇪🇸", name: "Español" },
  { code: "fr", flag: "🇫🇷", name: "Français" },
  { code: "de", flag: "🇩🇪", name: "Deutsch" },
  { code: "it", flag: "🇮🇹", name: "Italiano" },
  { code: "pt", flag: "🇵🇹", name: "Português" },
  { code: "ar", flag: "🇸🇦", name: "العربية", rtl: true },
  { code: "hi", flag: "🇮🇳", name: "हिन्दी" },
  { code: "zh", flag: "🇨🇳", name: "中文" },
  { code: "ja", flag: "🇯🇵", name: "日本語" },
  { code: "ko", flag: "🇰🇷", name: "한국어" }
];

const TRANSLATIONS = {
  en: {
    home_empty: "No pictures yet.",
    load_error: "Failed to load pictures.",
    nav_home: "Home", nav_search: "Search", nav_saved: "Saved",
    search_placeholder: "Search...",
    search_empty: "Nothing found.",
    saved_title: "Saved Pins",
    saved_empty: "No saved pins yet.",
    menu_save_gallery: "Save image to gallery",
    menu_save_pin: "Save pin",
    menu_remove_pin: "Remove pin",
    toast_saving_native: "Saving image to gallery",
    toast_saving: "Saving image...",
    toast_saved: "Image downloaded",
    toast_opened: "Image opened. Long-press to save",
    toast_already: "This image is already saved",
    toast_pin_saved: "Pin saved",
    toast_pin_removed: "Pin removed",
    ad_label: "advertisement",
    view_download: "Download 4K Wallpaper",
    title_search: "Search — DexoGallery",
    title_saved: "Saved — DexoGallery",
    lang_title: "Language"
  },
  uz: {
    home_empty: "Hozircha rasmlar yo'q.",
    load_error: "Rasmlarni yuklashda xatolik.",
    nav_home: "Bosh sahifa", nav_search: "Qidiruv", nav_saved: "Saqlanganlar",
    search_placeholder: "Qidirish...",
    search_empty: "Hech narsa topilmadi.",
    saved_title: "Saqlangan pinlar",
    saved_empty: "Hozircha saqlangan pinlar yo'q.",
    menu_save_gallery: "Rasmni galereyaga saqlash",
    menu_save_pin: "Pinni saqlash",
    menu_remove_pin: "Pinni o'chirish",
    toast_saving_native: "Rasm galereyaga saqlanmoqda",
    toast_saving: "Rasm saqlanmoqda...",
    toast_saved: "Rasm yuklab olindi",
    toast_opened: "Rasm ochildi. Bosib turib saqlang",
    toast_already: "Bu rasm allaqachon saqlangan",
    toast_pin_saved: "Pin saqlandi",
    toast_pin_removed: "Pin o'chirildi",
    ad_label: "reklama",
    view_download: "4K oboyni yuklab olish",
    title_search: "Qidiruv — DexoGallery",
    title_saved: "Saqlanganlar — DexoGallery",
    lang_title: "Til"
  },
  ru: {
    home_empty: "Пока нет изображений.",
    load_error: "Не удалось загрузить изображения.",
    nav_home: "Главная", nav_search: "Поиск", nav_saved: "Сохранённые",
    search_placeholder: "Поиск...",
    search_empty: "Ничего не найдено.",
    saved_title: "Сохранённые пины",
    saved_empty: "Сохранённых пинов пока нет.",
    menu_save_gallery: "Сохранить в галерею",
    menu_save_pin: "Сохранить пин",
    menu_remove_pin: "Удалить пин",
    toast_saving_native: "Изображение сохраняется в галерею",
    toast_saving: "Сохранение изображения...",
    toast_saved: "Изображение загружено",
    toast_opened: "Изображение открыто. Удерживайте, чтобы сохранить",
    toast_already: "Это изображение уже сохранено",
    toast_pin_saved: "Пин сохранён",
    toast_pin_removed: "Пин удалён",
    ad_label: "реклама",
    view_download: "Скачать обои 4K",
    title_search: "Поиск — DexoGallery",
    title_saved: "Сохранённые — DexoGallery",
    lang_title: "Язык"
  },
  tr: {
    home_empty: "Henüz resim yok.",
    load_error: "Resimler yüklenemedi.",
    nav_home: "Ana sayfa", nav_search: "Ara", nav_saved: "Kaydedilenler",
    search_placeholder: "Ara...",
    search_empty: "Hiçbir şey bulunamadı.",
    saved_title: "Kaydedilen Pinler",
    saved_empty: "Henüz kaydedilmiş pin yok.",
    menu_save_gallery: "Resmi galeriye kaydet",
    menu_save_pin: "Pini kaydet",
    menu_remove_pin: "Pini kaldır",
    toast_saving_native: "Resim galeriye kaydediliyor",
    toast_saving: "Resim kaydediliyor...",
    toast_saved: "Resim indirildi",
    toast_opened: "Resim açıldı. Kaydetmek için basılı tutun",
    toast_already: "Bu resim zaten kayıtlı",
    toast_pin_saved: "Pin kaydedildi",
    toast_pin_removed: "Pin kaldırıldı",
    ad_label: "reklam",
    view_download: "4K Duvar Kağıdını İndir",
    title_search: "Ara — DexoGallery",
    title_saved: "Kaydedilenler — DexoGallery",
    lang_title: "Dil"
  },
  es: {
    home_empty: "Aún no hay imágenes.",
    load_error: "No se pudieron cargar las imágenes.",
    nav_home: "Inicio", nav_search: "Buscar", nav_saved: "Guardados",
    search_placeholder: "Buscar...",
    search_empty: "No se encontró nada.",
    saved_title: "Pines guardados",
    saved_empty: "Aún no hay pines guardados.",
    menu_save_gallery: "Guardar imagen en la galería",
    menu_save_pin: "Guardar pin",
    menu_remove_pin: "Eliminar pin",
    toast_saving_native: "Guardando imagen en la galería",
    toast_saving: "Guardando imagen...",
    toast_saved: "Imagen descargada",
    toast_opened: "Imagen abierta. Mantén pulsado para guardar",
    toast_already: "Esta imagen ya está guardada",
    toast_pin_saved: "Pin guardado",
    toast_pin_removed: "Pin eliminado",
    ad_label: "publicidad",
    view_download: "Descargar fondo 4K",
    title_search: "Buscar — DexoGallery",
    title_saved: "Guardados — DexoGallery",
    lang_title: "Idioma"
  },
  fr: {
    home_empty: "Aucune image pour le moment.",
    load_error: "Impossible de charger les images.",
    nav_home: "Accueil", nav_search: "Recherche", nav_saved: "Enregistrés",
    search_placeholder: "Rechercher...",
    search_empty: "Aucun résultat.",
    saved_title: "Pins enregistrés",
    saved_empty: "Aucun pin enregistré pour le moment.",
    menu_save_gallery: "Enregistrer dans la galerie",
    menu_save_pin: "Enregistrer le pin",
    menu_remove_pin: "Supprimer le pin",
    toast_saving_native: "Enregistrement dans la galerie",
    toast_saving: "Enregistrement de l'image...",
    toast_saved: "Image téléchargée",
    toast_opened: "Image ouverte. Appuyez longuement pour enregistrer",
    toast_already: "Cette image est déjà enregistrée",
    toast_pin_saved: "Pin enregistré",
    toast_pin_removed: "Pin supprimé",
    ad_label: "publicité",
    view_download: "Télécharger le fond d'écran 4K",
    title_search: "Recherche — DexoGallery",
    title_saved: "Enregistrés — DexoGallery",
    lang_title: "Langue"
  },
  de: {
    home_empty: "Noch keine Bilder.",
    load_error: "Bilder konnten nicht geladen werden.",
    nav_home: "Start", nav_search: "Suche", nav_saved: "Gespeichert",
    search_placeholder: "Suchen...",
    search_empty: "Nichts gefunden.",
    saved_title: "Gespeicherte Pins",
    saved_empty: "Noch keine gespeicherten Pins.",
    menu_save_gallery: "Bild in Galerie speichern",
    menu_save_pin: "Pin speichern",
    menu_remove_pin: "Pin entfernen",
    toast_saving_native: "Bild wird in der Galerie gespeichert",
    toast_saving: "Bild wird gespeichert...",
    toast_saved: "Bild heruntergeladen",
    toast_opened: "Bild geöffnet. Zum Speichern gedrückt halten",
    toast_already: "Dieses Bild ist bereits gespeichert",
    toast_pin_saved: "Pin gespeichert",
    toast_pin_removed: "Pin entfernt",
    ad_label: "Werbung",
    view_download: "4K-Hintergrund herunterladen",
    title_search: "Suche — DexoGallery",
    title_saved: "Gespeichert — DexoGallery",
    lang_title: "Sprache"
  },
  it: {
    home_empty: "Ancora nessuna immagine.",
    load_error: "Impossibile caricare le immagini.",
    nav_home: "Home", nav_search: "Cerca", nav_saved: "Salvati",
    search_placeholder: "Cerca...",
    search_empty: "Nessun risultato.",
    saved_title: "Pin salvati",
    saved_empty: "Ancora nessun pin salvato.",
    menu_save_gallery: "Salva immagine nella galleria",
    menu_save_pin: "Salva pin",
    menu_remove_pin: "Rimuovi pin",
    toast_saving_native: "Salvataggio nella galleria",
    toast_saving: "Salvataggio immagine...",
    toast_saved: "Immagine scaricata",
    toast_opened: "Immagine aperta. Tieni premuto per salvare",
    toast_already: "Questa immagine è già salvata",
    toast_pin_saved: "Pin salvato",
    toast_pin_removed: "Pin rimosso",
    ad_label: "pubblicità",
    view_download: "Scarica sfondo 4K",
    title_search: "Cerca — DexoGallery",
    title_saved: "Salvati — DexoGallery",
    lang_title: "Lingua"
  },
  pt: {
    home_empty: "Ainda não há imagens.",
    load_error: "Falha ao carregar as imagens.",
    nav_home: "Início", nav_search: "Pesquisar", nav_saved: "Salvos",
    search_placeholder: "Pesquisar...",
    search_empty: "Nada encontrado.",
    saved_title: "Pins salvos",
    saved_empty: "Ainda não há pins salvos.",
    menu_save_gallery: "Salvar imagem na galeria",
    menu_save_pin: "Salvar pin",
    menu_remove_pin: "Remover pin",
    toast_saving_native: "Salvando imagem na galeria",
    toast_saving: "Salvando imagem...",
    toast_saved: "Imagem baixada",
    toast_opened: "Imagem aberta. Mantenha pressionado para salvar",
    toast_already: "Esta imagem já está salva",
    toast_pin_saved: "Pin salvo",
    toast_pin_removed: "Pin removido",
    ad_label: "publicidade",
    view_download: "Baixar papel de parede 4K",
    title_search: "Pesquisar — DexoGallery",
    title_saved: "Salvos — DexoGallery",
    lang_title: "Idioma"
  },
  ar: {
    home_empty: "لا توجد صور بعد.",
    load_error: "فشل تحميل الصور.",
    nav_home: "الرئيسية", nav_search: "بحث", nav_saved: "المحفوظات",
    search_placeholder: "بحث...",
    search_empty: "لم يتم العثور على شيء.",
    saved_title: "الدبابيس المحفوظة",
    saved_empty: "لا توجد دبابيس محفوظة بعد.",
    menu_save_gallery: "حفظ الصورة في المعرض",
    menu_save_pin: "حفظ الدبوس",
    menu_remove_pin: "إزالة الدبوس",
    toast_saving_native: "جارٍ حفظ الصورة في المعرض",
    toast_saving: "جارٍ حفظ الصورة...",
    toast_saved: "تم تنزيل الصورة",
    toast_opened: "تم فتح الصورة. اضغط مطولاً للحفظ",
    toast_already: "هذه الصورة محفوظة بالفعل",
    toast_pin_saved: "تم حفظ الدبوس",
    toast_pin_removed: "تمت إزالة الدبوس",
    ad_label: "إعلان",
    view_download: "تنزيل خلفية 4K",
    title_search: "بحث — DexoGallery",
    title_saved: "المحفوظات — DexoGallery",
    lang_title: "اللغة"
  },
  hi: {
    home_empty: "अभी तक कोई तस्वीर नहीं है।",
    load_error: "तस्वीरें लोड नहीं हो सकीं।",
    nav_home: "होम", nav_search: "खोजें", nav_saved: "सहेजे गए",
    search_placeholder: "खोजें...",
    search_empty: "कुछ नहीं मिला।",
    saved_title: "सहेजे गए पिन",
    saved_empty: "अभी तक कोई पिन सहेजा नहीं गया।",
    menu_save_gallery: "तस्वीर गैलरी में सहेजें",
    menu_save_pin: "पिन सहेजें",
    menu_remove_pin: "पिन हटाएँ",
    toast_saving_native: "तस्वीर गैलरी में सहेजी जा रही है",
    toast_saving: "तस्वीर सहेजी जा रही है...",
    toast_saved: "तस्वीर डाउनलोड हो गई",
    toast_opened: "तस्वीर खुल गई। सहेजने के लिए देर तक दबाएँ",
    toast_already: "यह तस्वीर पहले से सहेजी हुई है",
    toast_pin_saved: "पिन सहेजा गया",
    toast_pin_removed: "पिन हटा दिया गया",
    ad_label: "विज्ञापन",
    view_download: "4K वॉलपेपर डाउनलोड करें",
    title_search: "खोजें — DexoGallery",
    title_saved: "सहेजे गए — DexoGallery",
    lang_title: "भाषा"
  },
  zh: {
    home_empty: "暂无图片。",
    load_error: "图片加载失败。",
    nav_home: "首页", nav_search: "搜索", nav_saved: "已保存",
    search_placeholder: "搜索...",
    search_empty: "未找到任何内容。",
    saved_title: "已保存的图钉",
    saved_empty: "暂无已保存的图钉。",
    menu_save_gallery: "保存图片到相册",
    menu_save_pin: "保存图钉",
    menu_remove_pin: "移除图钉",
    toast_saving_native: "正在保存图片到相册",
    toast_saving: "正在保存图片...",
    toast_saved: "图片已下载",
    toast_opened: "图片已打开，长按可保存",
    toast_already: "此图片已保存",
    toast_pin_saved: "图钉已保存",
    toast_pin_removed: "图钉已移除",
    ad_label: "广告",
    view_download: "下载 4K 壁纸",
    title_search: "搜索 — DexoGallery",
    title_saved: "已保存 — DexoGallery",
    lang_title: "语言"
  },
  ja: {
    home_empty: "まだ画像がありません。",
    load_error: "画像を読み込めませんでした。",
    nav_home: "ホーム", nav_search: "検索", nav_saved: "保存済み",
    search_placeholder: "検索...",
    search_empty: "見つかりませんでした。",
    saved_title: "保存したピン",
    saved_empty: "保存したピンはまだありません。",
    menu_save_gallery: "画像をギャラリーに保存",
    menu_save_pin: "ピンを保存",
    menu_remove_pin: "ピンを削除",
    toast_saving_native: "画像をギャラリーに保存中",
    toast_saving: "画像を保存中...",
    toast_saved: "画像をダウンロードしました",
    toast_opened: "画像を開きました。長押しで保存できます",
    toast_already: "この画像はすでに保存されています",
    toast_pin_saved: "ピンを保存しました",
    toast_pin_removed: "ピンを削除しました",
    ad_label: "広告",
    view_download: "4K壁紙をダウンロード",
    title_search: "検索 — DexoGallery",
    title_saved: "保存済み — DexoGallery",
    lang_title: "言語"
  },
  ko: {
    home_empty: "아직 이미지가 없습니다.",
    load_error: "이미지를 불러오지 못했습니다.",
    nav_home: "홈", nav_search: "검색", nav_saved: "저장됨",
    search_placeholder: "검색...",
    search_empty: "결과가 없습니다.",
    saved_title: "저장된 핀",
    saved_empty: "저장된 핀이 아직 없습니다.",
    menu_save_gallery: "이미지를 갤러리에 저장",
    menu_save_pin: "핀 저장",
    menu_remove_pin: "핀 삭제",
    toast_saving_native: "이미지를 갤러리에 저장하는 중",
    toast_saving: "이미지 저장 중...",
    toast_saved: "이미지를 다운로드했습니다",
    toast_opened: "이미지가 열렸습니다. 길게 눌러 저장하세요",
    toast_already: "이미 저장된 이미지입니다",
    toast_pin_saved: "핀이 저장되었습니다",
    toast_pin_removed: "핀이 삭제되었습니다",
    ad_label: "광고",
    view_download: "4K 배경화면 다운로드",
    title_search: "검색 — DexoGallery",
    title_saved: "저장됨 — DexoGallery",
    lang_title: "언어"
  }
};

function lsGetLang() {
  try { return localStorage.getItem(LANG_KEY); } catch (e) { return null; }
}
function lsSetLang(code) {
  try { localStorage.setItem(LANG_KEY, code); } catch (e) {}
}

/* Saqlangan til; birinchi kirishda — ingliz tili */
function getLang() {
  const saved = lsGetLang();
  return LANGUAGES.some(l => l.code === saved) ? saved : DEFAULT_LANG;
}

function t(key) {
  const dict = TRANSLATIONS[getLang()] || TRANSLATIONS[DEFAULT_LANG];
  return dict[key] !== undefined ? dict[key] : (TRANSLATIONS[DEFAULT_LANG][key] || key);
}

/* data-i18n, data-i18n-html, data-i18n-placeholder, data-i18n-aria atributlarini qo'llaydi */
function fillTpl(str, el) {
  return str.replace(/\{(\w+)\}/g, function (m, k) {
    return el.dataset && el.dataset[k] !== undefined ? el.dataset[k] : m;
  });
}

function applyTranslations() {
  const info = LANGUAGES.find(l => l.code === getLang()) || LANGUAGES[0];
  document.documentElement.lang = info.code;
  document.documentElement.dir = info.rtl ? "rtl" : "ltr";

  document.querySelectorAll("[data-i18n]").forEach(el => {
    el.textContent = fillTpl(t(el.dataset.i18n), el);
  });
  document.querySelectorAll("[data-i18n-html]").forEach(el => {
    el.innerHTML = t(el.dataset.i18nHtml);
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach(el => {
    el.placeholder = t(el.dataset.i18nPlaceholder);
  });
  document.querySelectorAll("[data-i18n-aria]").forEach(el => {
    el.setAttribute("aria-label", t(el.dataset.i18nAria));
  });
  if (document.body && document.body.dataset.titleKey) {
    document.title = t(document.body.dataset.titleKey) + (document.body.dataset.titleSuffix || "");
  }
}

function setLang(code) {
  if (!LANGUAGES.some(l => l.code === code)) return;
  lsSetLang(code);
  applyTranslations();
}

/* Bosh sahifadagi til tanlash tugmasi */
function initLangPicker(container) {
  if (!container) return;
  container.classList.add("lang-picker");

  const btn = document.createElement("button");
  btn.type = "button";
  btn.className = "lang-btn";

  const menu = document.createElement("div");
  menu.className = "lang-menu";
  menu.hidden = true;

  function refreshButton() {
    const info = LANGUAGES.find(l => l.code === getLang()) || LANGUAGES[0];
    btn.innerHTML = `<span class="lang-flag">${info.flag}</span><span class="lang-code">${info.code.toUpperCase()}</span>`;
    btn.setAttribute("aria-label", t("lang_title"));
    menu.querySelectorAll(".lang-item").forEach(it => {
      it.classList.toggle("active", it.dataset.code === info.code);
    });
  }

  LANGUAGES.forEach(l => {
    const item = document.createElement("button");
    item.type = "button";
    item.className = "lang-item";
    item.dataset.code = l.code;
    item.innerHTML = `<span class="lang-flag">${l.flag}</span><span class="lang-name">${l.name}</span>`;
    item.onclick = e => {
      e.stopPropagation();
      setLang(l.code);
      menu.hidden = true;
      refreshButton();
    };
    menu.appendChild(item);
  });

  btn.onclick = e => {
    e.stopPropagation();
    menu.hidden = !menu.hidden;
  };
  menu.addEventListener("click", e => e.stopPropagation());
  document.addEventListener("click", () => { menu.hidden = true; });

  container.append(btn, menu);
  refreshButton();
}

function bootI18n() {
  applyTranslations();
  initLangPicker(document.getElementById("langPicker"));
}
if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", bootI18n);
} else {
  bootI18n();
}
