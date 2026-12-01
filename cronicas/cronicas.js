/* ==========================================================================
   Crónicas ADL — Interacción progresiva sin dependencias externas
   - Barra de progreso de lectura
   - Cálculo real de tiempo de lectura (200 ppm español)
   - Modo claro / oscuro accesible con persistencia local
   - Compartir por WhatsApp y copiar enlace canónico
   - Resaltado activo del índice de lectura
   ========================================================================== */
(function () {
  "use strict";

  var THEME_KEY = "adl-cronicas-theme";
  var root = document.documentElement;

  /* 1. Tema claro / oscuro accesible */
  function getPreferredTheme() {
    try {
      var saved = window.localStorage.getItem(THEME_KEY);
      if (saved === "light" || saved === "dark") return saved;
    } catch (e) {
      /* localStorage no disponible */
    }
    if (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) {
      return "dark";
    }
    return "light";
  }

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    var btn = document.querySelector("[data-theme-toggle]");
    if (btn) {
      var isDark = theme === "dark";
      btn.setAttribute("aria-pressed", String(isDark));
      btn.setAttribute("aria-label", isDark ? "Cambiar a modo claro" : "Cambiar a modo oscuro");
      var label = btn.querySelector("[data-theme-label]");
      if (label) {
        label.textContent = isDark ? "Modo claro" : "Modo oscuro";
      }
    }
  }

  applyTheme(getPreferredTheme());

  var themeBtn = document.querySelector("[data-theme-toggle]");
  if (themeBtn) {
    themeBtn.hidden = false;
    themeBtn.addEventListener("click", function () {
      var current = root.getAttribute("data-theme") === "dark" ? "dark" : "light";
      var next = current === "dark" ? "light" : "dark";
      applyTheme(next);
      try {
        window.localStorage.setItem(THEME_KEY, next);
      } catch (e) {
        /* ignore */
      }
    });
  }

  /* 2. Cálculo real de palabras y tiempo de lectura (excluye citas duplicadas) */
  var articleBody = document.querySelector("[data-reading-body]");
  if (articleBody) {
    var clone = articleBody.cloneNode(true);
    var excluded = clone.querySelectorAll(".c-pullquote, .c-prose__kicker, .c-signature");
    for (var e = 0; e < excluded.length; e++) {
      excluded[e].remove();
    }
    var rawText = (clone.textContent || "").trim();
    var words = rawText ? rawText.split(/\s+/).filter(Boolean).length : 0;
    var minutes = Math.max(1, Math.round(words / 200));
    var timeEls = document.querySelectorAll("[data-reading-time]");
    for (var i = 0; i < timeEls.length; i++) {
      timeEls[i].textContent = minutes + " min de lectura (" + words + " palabras)";
    }
  }

  /* 3. Barra de progreso de lectura */
  var progressBar = document.querySelector("[data-reading-progress]");
  var progressFill = document.querySelector("[data-reading-progress-fill]");
  if (progressBar && progressFill && articleBody) {
    var updateProgress = function () {
      var rect = articleBody.getBoundingClientRect();
      var total = articleBody.offsetHeight - window.innerHeight * 0.65;
      var scrolled = -rect.top;
      var pct = 0;
      if (total > 0) {
        pct = Math.max(0, Math.min(100, Math.round((scrolled / total) * 100)));
      }
      progressFill.style.width = pct + "%";
      progressBar.setAttribute("aria-valuenow", String(pct));
    };
    window.addEventListener("scroll", updateProgress, { passive: true });
    window.addEventListener("resize", updateProgress, { passive: true });
    updateProgress();
  }

  /* 4. Compartir: copiar enlace canónico + WhatsApp */
  var canonicalLink = document.querySelector('link[rel="canonical"]');
  var canonicalUrl = (canonicalLink && canonicalLink.getAttribute("href")) || window.location.href;
  var shareTitle = document.title || "Crónicas ADL";

  var waBtn = document.querySelector("[data-share-whatsapp]");
  if (waBtn) {
    var waText = shareTitle + " — " + canonicalUrl;
    waBtn.setAttribute("href", "https://wa.me/?text=" + encodeURIComponent(waText));
  }

  var copyBtn = document.querySelector("[data-copy-link]");
  var copyFeedback = document.querySelector("[data-copy-feedback]");
  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      var done = function () {
        if (copyFeedback) {
          copyFeedback.textContent = "Enlace permanente copiado.";
          window.setTimeout(function () {
            copyFeedback.textContent = "";
          }, 3500);
        }
      };
      if (navigator.clipboard && typeof navigator.clipboard.writeText === "function") {
        navigator.clipboard.writeText(canonicalUrl).then(done).catch(function () {
          if (copyFeedback) copyFeedback.textContent = canonicalUrl;
        });
      } else if (copyFeedback) {
        copyFeedback.textContent = canonicalUrl;
      }
    });
  }

  /* 5. Resaltado activo del índice (TOC) */
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll(".c-toc-sidebar .c-toc-list a"));
  if (tocLinks.length > 0 && "IntersectionObserver" in window) {
    var sections = [];
    for (var j = 0; j < tocLinks.length; j++) {
      var hash = tocLinks[j].getAttribute("href");
      if (hash && hash.charAt(0) === "#") {
        var target = document.getElementById(hash.slice(1));
        if (target) sections.push({ id: target.id, el: target, link: tocLinks[j] });
      }
    }
    if (sections.length > 0) {
      var setActive = function (id) {
        for (var k = 0; k < sections.length; k++) {
          if (sections[k].id === id) {
            sections[k].link.classList.add("is-active");
          } else {
            sections[k].link.classList.remove("is-active");
          }
        }
      };
      var observer = new IntersectionObserver(
        function (entries) {
          for (var m = 0; m < entries.length; m++) {
            if (entries[m].isIntersecting) {
              setActive(entries[m].target.id);
              break;
            }
          }
        },
        { rootMargin: "-18% 0px -70% 0px", threshold: 0 }
      );
      for (var n = 0; n < sections.length; n++) {
        observer.observe(sections[n].el);
      }
    }
  }
})();
