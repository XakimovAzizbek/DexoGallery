/* Rasm sahifasi: yuklab olish va pinga saqlash */
(function () {
  var SAVED_KEY = "dexo_saved_pins";
  var main = document.getElementById("pic");
  if (!main) return;
  var item = {};
  try { item = JSON.parse(main.dataset.item); } catch (e) {}

  function toast(msg) {
    var el = document.getElementById("toast");
    if (!el) return;
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { el.classList.remove("show"); }, 1800);
  }
  function getSaved() {
    try { return JSON.parse(localStorage.getItem(SAVED_KEY)) || []; } catch (e) { return []; }
  }

  document.getElementById("savePin").addEventListener("click", function () {
    var list = getSaved();
    if (list.some(function (p) { return p.photo === item.photo; })) { toast(t("toast_already")); return; }
    list.unshift(item);
    try { localStorage.setItem(SAVED_KEY, JSON.stringify(list)); } catch (e) {}
    toast(t("toast_pin_saved"));
  });

  document.getElementById("dlBtn").addEventListener("click", async function () {
    var url = item.photo;
    var name = (url.split("?")[0].split("/").pop()) || "picture.jpg";
    try {
      var tg = window.Telegram && window.Telegram.WebApp;
      if (tg && tg.downloadFile && tg.isVersionAtLeast && tg.isVersionAtLeast("8.0")) {
        tg.downloadFile({ url: url, file_name: name });
        return;
      }
    } catch (e) {}
    try {
      toast(t("toast_saving"));
      var r = await fetch(url);
      var b = await r.blob();
      var a = document.createElement("a");
      a.href = URL.createObjectURL(b);
      a.download = name;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 10000);
      toast(t("toast_saved"));
    } catch (e) {
      window.open(url, "_blank", "noopener");
      toast(t("toast_opened"));
    }
  });
})();
