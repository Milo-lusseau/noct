/* Noct, site officiel. Vanilla JS, aucune dépendance, compatible CSP stricte (aucun script inline).
   Chaque bloc ne s'exécute que si la page contient les éléments concernés. */
(() => {
  'use strict';

  const root = document.documentElement;
  root.classList.add('js');

  const EN = (root.lang || '').toLowerCase().startsWith('en');
  const T = EN ? {
    onMac: 'a Mac', onWin: 'Windows',
    alt: (me, href, name, size) => [`On ${me}? This build is made for you. Also available for `, [href, `${name} (${size})`], '.'],
    copied: 'Link copied. Paste it into an email or a message.',
    shareTitle: 'Noct, free demo',
    shareText: 'Noct, a narrative pixel-art platformer. Free demo for Mac and Windows.',
    sizes: { mac: '56 MB', win: '48 MB' },
  } : {
    onMac: 'un Mac', onWin: 'Windows',
    alt: (me, href, name, size) => [`Vous êtes sur ${me}\u00a0? Cette version est faite pour vous. Aussi disponible pour `, [href, `${name} (${size})`], '.'],
    copied: 'Lien copié. Collez-le dans un mail ou un message.',
    shareTitle: 'Noct, démo gratuite',
    shareText: 'Noct, un jeu de plateforme narratif en pixel art. Démo gratuite pour Mac et Windows.',
    sizes: { mac: '56 Mo', win: '48 Mo' },
  };
  const NAMES = { mac: 'Mac', win: 'Windows' };

  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)');
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
  const homeUrl = EN ? 'https://noctgame.fr/en/' : 'https://noctgame.fr/';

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

  /* ---------- Menu mobile ---------- */
  const header = $('[data-header]');
  const menuBtn = $('[data-menu]');
  if (header && menuBtn) {
    const setMenu = (open) => {
      menuBtn.setAttribute('aria-expanded', String(open));
      header.classList.toggle('is-open', open);
    };
    menuBtn.addEventListener('click', () => setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'));
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && header.classList.contains('is-open')) { setMenu(false); menuBtn.focus(); }
    });
    $$('.nav a', header).forEach((a) => a.addEventListener('click', () => setMenu(false)));
    window.matchMedia('(min-width: 901px)').addEventListener('change', (m) => { if (m.matches) setMenu(false); });
  }

  /* ---------- Boutons de téléchargement ---------- */
  $$('[data-cta]').forEach((box) => {
    const alt = $('[data-cta-alt]', box.parentElement);
    if (isMobile) { box.hidden = true; if (alt) alt.hidden = true; return; }
    if (os === 'mac' || os === 'win') {
      const other = os === 'mac' ? 'win' : 'mac';
      const otherBtn = $(`[data-os="${other}"]`, box);
      if (!otherBtn) return;
      otherBtn.hidden = true;
      if (alt) {
        alt.textContent = '';
        T.alt(os === 'mac' ? T.onMac : T.onWin, otherBtn.getAttribute('href'), NAMES[other], T.sizes[other]).forEach((part) => {
          if (typeof part === 'string') { alt.append(part); return; }
          const a = document.createElement('a');
          a.className = 'link'; a.href = part[0]; a.textContent = part[1];
          alt.append(a);
        });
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
        const url = homeUrl;
        const data = { title: T.shareTitle, text: T.shareText, url };
        try {
          if (navigator.share) { await navigator.share(data); return; }
          await navigator.clipboard.writeText(url);
          status.textContent = T.copied;
        } catch (err) {
          if (err && err.name === 'AbortError') return;
          try {
            const t = document.createElement('textarea');
            t.value = url; t.setAttribute('readonly', ''); t.className = 'sr-only';
            document.body.appendChild(t); t.select(); document.execCommand('copy'); t.remove();
            status.textContent = T.copied;
          } catch (e) { status.textContent = url; }
        }
      });
    });
  }

  /* ---------- En-tête : solide après le hero (accueil) ---------- */
  const hero = $('.hero');
  const setHeader = () => { if (header && hero) header.classList.toggle('is-solid', window.scrollY > hero.offsetHeight * 0.55); };
  setHeader();
  window.addEventListener('scroll', setHeader, { passive: true });

  /* ---------- Ciel étoilé : canvas, en pause hors écran ---------- */
  const COLORS = ['255,243,220', '255,243,220', '255,243,220', '242,199,92', '159,240,255'];
  function sky(canvas) {
    const box = canvas.parentElement;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;
    let stars = [], W = 0, H = 0, dpr = 1, visible = true, raf = 0;
    function resize() {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = box.clientWidth; H = box.clientHeight;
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
      if (!visible || document.hidden || reduceMotion.matches) return;
      draw(t);
      raf = requestAnimationFrame(frame);
    }
    const start = () => { if (!raf && !reduceMotion.matches) raf = requestAnimationFrame(frame); };
    resize();
    let rw = window.innerWidth;
    window.addEventListener('resize', () => { if (window.innerWidth !== rw) { rw = window.innerWidth; resize(); } }, { passive: true });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) start(); }).observe(box);
    }
    document.addEventListener('visibilitychange', start);
    reduceMotion.addEventListener('change', () => { draw(performance.now()); start(); });
    start();
  }
  const skies = $$('canvas.stars');
  if (skies.length) {
    const go = () => skies.forEach(sky);
    if ('requestIdleCallback' in window) requestIdleCallback(go, { timeout: 600 }); else setTimeout(go, 200);
  }

  /* ---------- Hero : parallaxe légère du keyart ---------- */
  const art = $('.hero-art');
  if (hero && art) {
    const canvas = $('.stars', hero);
    let mx = 0, my = 0, tx = 0, ty = 0, easing = 0;
    const parallax = () => {
      const y = window.scrollY;
      if (y > hero.offsetHeight) return;
      const still = reduceMotion.matches;
      const px = still ? 0 : tx, py = still ? 0 : ty, sy = still ? 0 : y;
      art.style.transform = `translate3d(${(px * -10).toFixed(1)}px, ${(sy * 0.14 + py * -6).toFixed(1)}px, 0)`;
      if (canvas) canvas.style.transform = `translate3d(${(px * 5).toFixed(1)}px, ${(sy * 0.05 + py * 3).toFixed(1)}px, 0)`;
    };
    window.addEventListener('scroll', parallax, { passive: true });
    if (finePointer.matches) {
      const ease = () => {
        tx += (mx - tx) * 0.06; ty += (my - ty) * 0.06;
        parallax();
        easing = (Math.abs(mx - tx) > 0.001 || Math.abs(my - ty) > 0.001) ? requestAnimationFrame(ease) : 0;
      };
      hero.addEventListener('pointermove', (e) => {
        if (reduceMotion.matches) return;
        const r = hero.getBoundingClientRect();
        mx = (e.clientX - r.left) / r.width - 0.5; my = (e.clientY - r.top) / r.height - 0.5;
        if (!easing) easing = requestAnimationFrame(ease);
      }, { passive: true });
    }
  }

  /* ---------- Bestiaire : feuilles de sprites ---------- */
  const range = (s) => s.split('-').map(Number);
  const sprites = $$('.sprite').map((el) => {
    const [i0, i1] = range(el.dataset.idle), [a0, a1] = range(el.dataset.act);
    return { el, idle: [i0, i1], act: [a0, a1], mode: 'idle', f: i0, visible: false, acc: 0, ready: false };
  });
  // La page affiche d'abord une image fixe légère ; la planche complète se charge à l'approche.
  const loadSheet = (s) => {
    const img = s.el.querySelector('img');
    if (!img || s.loading) return;
    s.loading = true;
    const src = img.dataset.sheet;
    if (!src) { s.ready = true; return; }
    const pre = new Image();
    pre.decoding = 'async';
    pre.onload = () => { img.src = src; img.width = pre.naturalWidth; s.ready = true; s.el.style.setProperty('--x', s.f); wakeSprites(); };
    pre.src = src;
  };
  let wakeSprites = () => {};
  if (sprites.length) {
    const setFrame = (s, f) => { s.f = f; if (s.ready) s.el.style.setProperty('--x', f); else loadSheet(s); };
    const FPS = { idle: 6, act: 10 };
    let last = 0, spriteRaf = 0;

    const tick = (t) => {
      spriteRaf = 0;
      const dt = t - last; last = t;
      let any = false;
      for (const s of sprites) {
        if (!s.visible || !s.ready) continue;
        any = true;
        s.acc += dt;
        const step = 1000 / FPS[s.mode];
        if (s.acc >= step) {
          s.acc %= step;
          const [a, b] = s.mode === 'idle' ? s.idle : s.act;
          setFrame(s, s.f >= b || s.f < a ? a : s.f + 1);
        }
      }
      if (any && !document.hidden && !reduceMotion.matches) spriteRaf = requestAnimationFrame(tick);
    };
    const wake = () => { if (!spriteRaf && !reduceMotion.matches) { last = performance.now(); spriteRaf = requestAnimationFrame(tick); } };
    wakeSprites = wake;
    const setMode = (s, mode) => {
      s.mode = mode;
      const [a] = mode === 'idle' ? s.idle : s.act;
      s.acc = 0; setFrame(s, a);
    };

    sprites.forEach((s) => {
      const btn = s.el.closest('.boss');
      if (finePointer.matches) {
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
          if (s) { s.visible = e.isIntersecting; if (s.visible) loadSheet(s); }
        });
        wake();
      }, { rootMargin: '80px' });
      $$('.stage').forEach((st) => io.observe(st));
    } else sprites.forEach((s) => { s.visible = true; loadSheet(s); });
    document.addEventListener('visibilitychange', wake);
    reduceMotion.addEventListener('change', () => { if (reduceMotion.matches) sprites.forEach((s) => setMode(s, 'idle')); else wake(); });
  }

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
  const triggers = $$('[data-lightbox]');
  if (dlg && triggers.length) {
    const lbImg = $('.lb-img', dlg), lbCount = $('.lb-count', dlg);
    let idx = 0, opener = null;
    const show = (i) => {
      idx = (i + triggers.length) % triggers.length;
      const t = triggers[idx];
      lbImg.width = Number(t.dataset.w) || 1372;
      lbImg.height = Number(t.dataset.h) || 861;
      lbImg.src = t.dataset.full;
      lbImg.alt = t.dataset.alt || '';
      lbCount.textContent = `${idx + 1} / ${triggers.length}`;
    };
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
  }
})();
