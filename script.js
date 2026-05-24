(function () {
  "use strict";

  const header = document.querySelector(".site-header");
  const navToggle = document.querySelector(".nav-toggle");
  const siteNav = document.querySelector(".site-nav");

  if (header) {
    const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 24);
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  if (navToggle && siteNav) {
    navToggle.addEventListener("click", () => {
      const open = navToggle.getAttribute("aria-expanded") === "true";
      navToggle.setAttribute("aria-expanded", String(!open));
      siteNav.classList.toggle("is-open", !open);
    });

    siteNav.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        navToggle.setAttribute("aria-expanded", "false");
        siteNav.classList.remove("is-open");
      });
    });
  }

  const revealEls = document.querySelectorAll(".reveal");
  if (revealEls.length && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -40px 0px", threshold: 0.08 }
    );
    revealEls.forEach((el) => observer.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add("is-visible"));
  }

  const currentPage = document.body.dataset.page;
  if (currentPage) {
    document.querySelectorAll(`.site-nav a[data-nav="${currentPage}"]`).forEach((a) => {
      a.classList.add("is-active");
    });
  }

  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    const href = anchor.getAttribute("href");
    if (!href || href === "#") return;
    const target = document.querySelector(href);
    if (!target) return;

    anchor.addEventListener("click", (e) => {
      e.preventDefault();
      target.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });

  document.querySelectorAll(".audio-card audio").forEach((audio) => {
    audio.addEventListener("error", () => {
      const card = audio.closest(".audio-card");
      if (!card) return;
      const note = card.querySelector(".audio-card__note");
      if (note) {
        note.textContent =
          "Не удалось загрузить аудио. Используйте кнопку «Слушать» или ссылку на источник.";
      }
    });
  });

  // Gallery lightbox: opens photos inside the site without external navigation
  const lightboxTriggers = document.querySelectorAll(".gallery-lightbox-trigger");
  if (lightboxTriggers.length) {
    const modal = document.createElement("div");
    modal.className = "lightbox-modal";
    modal.setAttribute("aria-hidden", "true");
    modal.innerHTML = `
      <div class="lightbox-modal__content" role="dialog" aria-modal="true" aria-label="Просмотр фотографии">
        <button class="lightbox-modal__close" type="button" aria-label="Закрыть">×</button>
        <img class="lightbox-modal__image" src="" alt="" />
        <p class="lightbox-modal__caption"></p>
      </div>
    `;
    document.body.appendChild(modal);

    const modalImage = modal.querySelector(".lightbox-modal__image");
    const modalCaption = modal.querySelector(".lightbox-modal__caption");
    const closeButton = modal.querySelector(".lightbox-modal__close");

    const closeLightbox = () => {
      modal.classList.remove("is-open");
      modal.setAttribute("aria-hidden", "true");
      document.body.style.overflow = "";
      modalImage.src = "";
    };

    lightboxTriggers.forEach((button) => {
      button.addEventListener("click", () => {
        const src = button.dataset.full || button.querySelector("img")?.src;
        const caption = button.dataset.caption || button.querySelector("img")?.alt || "";
        if (!src) return;
        modalImage.src = src;
        modalImage.alt = caption;
        modalCaption.textContent = "";
        modal.classList.add("is-open");
        modal.setAttribute("aria-hidden", "false");
        document.body.style.overflow = "hidden";
      });
    });

    closeButton.addEventListener("click", closeLightbox);
    modal.addEventListener("click", (event) => {
      if (event.target === modal) closeLightbox();
    });
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && modal.classList.contains("is-open")) closeLightbox();
    });
  }

})();
