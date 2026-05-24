(function () {
  "use strict";

  const SEARCH = {
    youtube: (q) => `https://www.youtube.com/results?search_query=${q}`,
    yandex: (q) => `https://music.yandex.ru/search?text=${q}`,
    spotify: (q) => `https://open.spotify.com/search/${q}`,
    web: (q) => `https://yandex.ru/search/?text=${q}`,
  };

  function queryFromItem(item) {
    if (item.dataset.query) return item.dataset.query;
    const artist = item.dataset.artist || "";
    const title = item.dataset.title || "";
    return `${artist} ${title}`.trim();
  }

  document.querySelectorAll("[data-service]").forEach((btn) => {
    const item = btn.closest(".track-item, .culture-item");
    if (!item) return;

    const service = btn.dataset.service;
    const builder = SEARCH[service];
    if (!builder) return;

    const q = encodeURIComponent(queryFromItem(item));
    btn.href = builder(q);
    btn.target = "_blank";
    btn.rel = "noopener noreferrer";
  });

  document.querySelectorAll(".media-slot, .photo-slot").forEach((slot) => {
    const img = slot.querySelector("img");
    if (!img) return;

    const markPlaceholder = () => slot.classList.add("is-placeholder");

    const markLoaded = () => {
      if (img.naturalWidth > 0) slot.classList.remove("is-placeholder");
    };

    img.addEventListener("error", markPlaceholder);
    img.addEventListener("load", markLoaded);

    if (img.complete) {
      if (img.naturalWidth > 0) markLoaded();
      else markPlaceholder();
    }
  });

  document.querySelectorAll(".track-audio audio").forEach((audio) => {
    const wrap = audio.closest(".track-audio");
    if (!wrap) return;

    const showHint = () => wrap.classList.add("has-no-file");

    audio.addEventListener("error", showHint);

    if (!audio.getAttribute("src")) showHint();
  });
})();
