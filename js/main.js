// ELITE PERFORMANCE — shared site behaviour
(function () {
  'use strict';

  // ---- Mobile menu drawer ----
  function initMenu() {
    var toggle = document.querySelector('[data-menu-toggle]');
    var drawer = document.querySelector('[data-drawer]');
    var overlay = document.querySelector('[data-overlay]');
    var closeBtn = document.querySelector('[data-drawer-close]');
    if (!toggle || !drawer) return;

    function open() { drawer.classList.add('open'); overlay && overlay.classList.add('open'); toggle.setAttribute('aria-expanded', 'true'); document.body.style.overflow = 'hidden'; }
    function close() { drawer.classList.remove('open'); overlay && overlay.classList.remove('open'); toggle.setAttribute('aria-expanded', 'false'); document.body.style.overflow = ''; }

    toggle.addEventListener('click', function () { drawer.classList.contains('open') ? close() : open(); });
    if (overlay) overlay.addEventListener('click', close);
    if (closeBtn) closeBtn.addEventListener('click', close);
    drawer.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', close); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  }

  // ---- Active nav link from <body data-page> ----
  function initActiveNav() {
    var page = document.body.getAttribute('data-page');
    if (!page) return;
    document.querySelectorAll('[data-nav="' + page + '"]').forEach(function (el) {
      el.classList.add('text-primary', 'font-bold');
      el.style.borderBottom = '2px solid #f2ca50';
      el.style.paddingBottom = '4px';
    });
  }

  // ---- Reveal on scroll ----
  function initReveal() {
    var els = document.querySelectorAll('.ep-reveal');
    if (!els.length || !('IntersectionObserver' in window)) { els.forEach(function (e) { e.classList.add('in'); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { threshold: 0.12 });
    els.forEach(function (e) { io.observe(e); });
  }

  // ---- Contact form (demo handler) ----
  function initForm() {
    var form = document.querySelector('[data-lead-form]');
    if (!form) return;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var note = form.querySelector('[data-form-note]');
      if (note) {
        note.textContent = 'Application received. Our team will review and contact you within 24 hours.';
        note.style.display = 'block';
      }
      form.reset();
    });
  }

  // ---- Footer year ----
  function initYear() {
    document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
  }

  document.addEventListener('DOMContentLoaded', function () {
    initMenu();
    initActiveNav();
    initReveal();
    initForm();
    initYear();
  });
})();
