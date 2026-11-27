/* Noct, page de la démo. Vanilla JS, aucune dépendance. */
(() => {
  'use strict';

  const SITE_URL = 'https://moonlight4320.github.io/noct/';
  const root = document.documentElement;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));

  /* ---------- Environnement : système et appareil ---------- */
  const ua = navigator.userAgent || '';
  const platform = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || '';
  const touchy = navigator.maxTouchPoints > 1;
  const isMobile = /Android|iPhone|iPad|iPod|Mobile/i.test(ua) || (/Mac/i.test(platform) && touchy);
  let os = 'other';
  if (!isMobile) {
    if (/Win/i.test(platform) || /Windows/i.test(ua)) os = 'win';
    else if (/Mac/i.test(platform) || /Macintosh/i.test(ua)) os = 'mac';
  }
  root.dataset.os = os;
  root.dataset.device = isMobile ? 'mobile' : 'desktop';

  /* ---------- Boutons de téléchargement ---------- */
  const NAMES = { mac: 'Mac', win: 'Windows' };
  const SIZES = { mac: '56 Mo', win: '48 Mo' };

  $$('[data-cta]').forEach((box) => {
    const alt = $('[data-cta-alt]', box.parentElement);
    if (isMobile) { box.hidden = true; if (alt) alt.hidden = true; return; }
    if (os === 'mac' || os === 'win') {
      const other = os === 'mac' ? 'win' : 'mac';
      const otherBtn = $(`[data-os="${other}"]`, box);
      otherBtn.hidden = true;
      if (alt) {
        const href = otherBtn.getAttribute('href');
        alt.innerHTML = `Vous êtes sur ${os === 'mac' ? 'un Mac' : 'Windows'} ? Cette version est faite pour vous. Aussi disponible pour <a class="link" href="${href}">${NAMES[other]} (${SIZES[other]})</a>.`;
        alt.hidden = false;
      }
    }
  });

  if (os === 'mac' || os === 'win') {
    const mine = $(`[data-platforms] [data-os="${os}"]`);
    if (mine) {
      mine.classList.add('is-recommended');
      mine.parentElement.prepend(mine);
    }
  }

  /* ---------- Mobile : « m'envoyer le lien » ---------- */
  if (isMobile) {
    $$('[data-share]').forEach((el) => { el.hidden = false; });
    $$('[data-share-btn]').forEach((btn) => {
      btn.addEventListener('click', async () => {
        const status = $('[data-share-status]', btn.closest('[data-share]'));
        const data = { title: 'Noct, démo gratuite', text: 'Noct, un jeu de plateforme narratif en pixel art. Démo gratuite pour Mac et Windows.', url: SITE_URL };
        try {
          if (navigator.share) { await navigator.share(data); return; }
          await navigator.clipboard.writeText(SITE_URL);
          status.textContent = 'Lien copié. Collez-le dans un mail ou un message.';
        } catch (err) {
          if (err && err.name === 'AbortError') return;
          try {
            const t = document.createElement('textarea');
            t.value = SITE_URL; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0';
            document.body.appendChild(t); t.select(); document.execCommand('copy'); t.remove();
            status.textContent = 'Lien copié. Collez-le dans un mail ou un message.';
          } catch (e) { status.textContent = SITE_URL; }
        }
      });
    });
  }

  /* ---------- En-tête : solide après le hero, section active ---------- */
  const header = $('#top-bar');
  const hero = $('.hero');
  const setHeader = () => header.classList.toggle('is-solid', window.scrollY > hero.offsetHeight * 0.55);
  setHeader();

  const navLinks = $$('.nav a');
  const sections = navLinks.map((a) => $(a.getAttribute('href'))).filter(Boolean);
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        navLinks.forEach((a) => a.setAttribute('aria-current', String(a.getAttribute('href') === '#' + e.target.id)));
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    sections.forEach((s) => io.observe(s));
  }

  /* ---------- Hero : étoiles et parallaxe légère ---------- */
  const canvas = $('.hero-stars');
  const art = $('.hero-art');
  const ctx = canvas.getContext('2d');
  let stars = [], W = 0, H = 0, dpr = 1, heroVisible = true, raf = 0, mx = 0, my = 0, tx = 0, ty = 0;
  const COLORS = ['255,243,220', '255,243,220', '255,243,220', '242,199,92', '159,240,255'];

  function resize() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = hero.clientWidth; H = hero.clientHeight;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    const n = Math.round((W * H) / 7000);
    stars = Array.from({ length: n }, () => ({
      x: Math.random() * W, y: Math.random() * H * 0.92,
      s: Math.random() < 0.18 ? 3 : 2,
      c: COLORS[(Math.random() * COLORS.length) | 0],
      p: Math.random() * Math.PI * 2, v: 0.4 + Math.random() * 1.4,
      b: 0.25 + Math.random() * 0.5,
    }));
    draw(performance.now());
  }

  function draw(t) {
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    const still = reduceMotion.matches;
    for (const s of stars) {
      const tw = still ? 0.75 : 0.5 + 0.5 * Math.sin(t / 1000 * s.v + s.p);
      ctx.fillStyle = `rgba(${s.c},${(s.b * (0.35 + 0.65 * tw)).toFixed(3)})`;
      ctx.fillRect(Math.round(s.x), Math.round(s.y), s.s, s.s);
    }
  }

  function frame(t) {
    raf = 0;
    if (!heroVisible || document.hidden) return;
    draw(t);
    raf = requestAnimationFrame(frame);
  }
  const startStars = () => { if (!raf && !reduceMotion.matches) raf = requestAnimationFrame(frame); };

  resize();
  window.addEventListener('resize', () => { resize(); setHeader(); }, { passive: true });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([e]) => { heroVisible = e.isIntersecting; if (heroVisible) startStars(); }).observe(hero);
  }
  document.addEventListener('visibilitychange', startStars);
  startStars();

  function parallax() {
    const y = window.scrollY;
    if (y > hero.offsetHeight) return;
    const px = reduceMotion.matches ? 0 : tx, py = reduceMotion.matches ? 0 : ty;
    const sy = reduceMotion.matches ? 0 : y;
    art.style.transform = `translate3d(${(px * -10).toFixed(1)}px, ${(sy * 0.14 + py * -6).toFixed(1)}px, 0)`;
    canvas.style.transform = `translate3d(${(px * 5).toFixed(1)}px, ${(sy * 0.05 + py * 3).toFixed(1)}px, 0)`;
  }
  window.addEventListener('scroll', () => { setHeader(); parallax(); }, { passive: true });
  if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    hero.addEventListener('pointermove', (e) => {
      const r = hero.getBoundingClientRect();
      mx = (e.clientX - r.left) / r.width - 0.5; my = (e.clientY - r.top) / r.height - 0.5;
    }, { passive: true });
    (function ease() {
      tx += (mx - tx) * 0.06; ty += (my - ty) * 0.06;
      if (!reduceMotion.matches && heroVisible) parallax();
      requestAnimationFrame(ease);
    })();
  }
  parallax();

  /* ---------- Bestiaire : feuilles de sprites ---------- */
  const range = (s) => s.split('-').map(Number);
  const sprites = $$('.sprite').map((el) => {
    const [i0, i1] = range(el.dataset.idle), [a0, a1] = range(el.dataset.act);
    return { el, idle: [i0, i1], act: [a0, a1], mode: 'idle', f: i0, visible: false, acc: 0 };
  });
  const setFrame = (s, f) => { s.f = f; s.el.style.setProperty('--x', f); };
  const FPS = { idle: 6, act: 10 };
  let last = 0, spriteRaf = 0;

  function tick(t) {
    spriteRaf = 0;
    const dt = t - last; last = t;
    let any = false;
    for (const s of sprites) {
      if (!s.visible) continue;
      any = true;
      s.acc += dt;
      const step = 1000 / FPS[s.mode];
      if (s.acc >= step) {
        s.acc %= step;
        const [a, b] = s.mode === 'idle' ? s.idle : s.act;
        setFrame(s, s.f >= b || s.f < a ? a : s.f + 1);
      }
    }
    if (any && !document.hidden) spriteRaf = requestAnimationFrame(tick);
  }
  const wake = () => { if (!spriteRaf && !reduceMotion.matches) { last = performance.now(); spriteRaf = requestAnimationFrame(tick); } };

  function setMode(s, mode) {
    s.mode = mode;
    const [a] = mode === 'idle' ? s.idle : s.act;
    s.acc = 0; setFrame(s, a);
  }

  sprites.forEach((s) => {
    const btn = s.el.closest('.boss');
    const hoverable = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
    if (hoverable) {
      btn.addEventListener('pointerenter', () => setMode(s, 'act'));
      btn.addEventListener('pointerleave', () => { if (btn.getAttribute('aria-pressed') !== 'true') setMode(s, 'idle'); });
    }
    btn.addEventListener('focus', () => setMode(s, 'act'));
    btn.addEventListener('blur', () => { if (btn.getAttribute('aria-pressed') !== 'true') setMode(s, 'idle'); });
    btn.addEventListener('click', () => {
      const on = btn.getAttribute('aria-pressed') !== 'true';
      btn.setAttribute('aria-pressed', String(on));
      setMode(s, on ? 'act' : 'idle');
    });
  });

  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        const s = sprites.find((x) => x.el === e.target.querySelector('.sprite'));
        if (s) s.visible = e.isIntersecting;
      });
      wake();
    }, { rootMargin: '80px' });
    $$('.stage').forEach((st) => io.observe(st));
  }
  document.addEventListener('visibilitychange', wake);
  reduceMotion.addEventListener('change', () => { if (reduceMotion.matches) sprites.forEach((s) => setMode(s, 'idle')); else wake(); });

  /* ---------- Les huit lettres : une fois, quand on les voit ---------- */
  const letters = $('[data-letters]');
  if (letters) {
    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { letters.classList.add('is-lit'); io.disconnect(); } }, { threshold: 0.6 });
      io.observe(letters);
    } else letters.classList.add('is-lit');
  }

  /* ---------- Lightbox accessible ---------- */
  const dlg = $('#lightbox');
  const lbImg = $('.lb-img', dlg), lbCount = $('.lb-count', dlg);
  const triggers = $$('[data-lightbox]');
  let idx = 0, opener = null;

  function show(i) {
    idx = (i + triggers.length) % triggers.length;
    const t = triggers[idx];
    lbImg.src = t.dataset.full;
    lbImg.alt = t.dataset.alt;
    lbCount.textContent = `${idx + 1} / ${triggers.length}`;
  }
  triggers.forEach((t, i) => t.addEventListener('click', () => {
    opener = t; show(i);
    if (typeof dlg.showModal === 'function') dlg.showModal(); else dlg.setAttribute('open', '');
    root.style.overflow = 'hidden';
    $('.lb-close', dlg).focus();
  }));
  const close = () => { if (dlg.open) dlg.close(); };
  dlg.addEventListener('close', () => { root.style.overflow = ''; if (opener) opener.focus(); });
  $('.lb-close', dlg).addEventListener('click', close);
  $('.lb-prev', dlg).addEventListener('click', () => show(idx - 1));
  $('.lb-next', dlg).addEventListener('click', () => show(idx + 1));
  dlg.addEventListener('click', (e) => { if (e.target === dlg || e.target.classList.contains('lb-frame')) close(); });
  dlg.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') { e.preventDefault(); show(idx - 1); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); show(idx + 1); }
  });
})();
