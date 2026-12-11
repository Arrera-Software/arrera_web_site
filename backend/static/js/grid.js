/*
 * Grille d'arrière-plan destructible.
 *
 * Reprend la grille du site actuel (cases de 30 px, inclinée à -45°, qui défile
 * en continu), mais dessinée dans un <canvas> pour pouvoir la casser : chaque
 * segment touché par la souris se détache, tombe et s'efface, puis la grille se
 * répare au bout de quelques secondes.
 *
 * Réglages possibles sur le <canvas> (attributs data-*) :
 *   data-cell="30"        taille d'une case (px)
 *   data-speed="30"       vitesse de défilement (px/s)
 *   data-radius="44"      rayon de destruction autour du curseur (px)
 *   data-repair="5000"    délai avant réparation (ms) ; 0 = jamais réparée
 *
 * Couleurs lues dans le CSS : --grid-line (grille) et --grid-debris (débris).
 * Respecte prefers-reduced-motion : la grille ne défile plus et les segments
 * s'effacent sur place au lieu de tomber.
 */
(() => {
  "use strict";

  const canvas = document.getElementById("arrera-grid");
  if (!canvas || !canvas.getContext) return;
  const ctx = canvas.getContext("2d");

  const num = (name, fallback) => {
    const v = parseFloat(canvas.dataset[name]);
    return Number.isFinite(v) ? v : fallback;
  };
  const CELL = num("cell", 30);
  const SPEED = num("speed", 30);
  const RADIUS = num("radius", 44);
  const REPAIR = num("repair", 5000);
  const FADE_IN = 900;     // durée de la réparation (ms)
  const GRAVITY = 1600;    // px/s²
  const MAX_DEBRIS = 600;

  // Rotation de -45° : écran = centre + R · (gx, gy - scroll)
  const COS = Math.SQRT1_2;
  const SIN = -Math.SQRT1_2;

  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const darkScheme = window.matchMedia("(prefers-color-scheme: dark)");

  let width = 0, height = 0, dpr = 1, cx = 0, cy = 0, reach = 0;
  let scroll = 0;
  let lineColor = "rgba(0,0,0,.07)";
  let debrisColor = "rgba(10,75,242,.6)";

  /** Segments cassés : clé -> { i, j, o, repairAt } (o : 0 = horizontal, 1 = vertical). */
  const broken = new Map();
  /** Morceaux qui tombent, en coordonnées écran. */
  const debris = [];

  const pointer = { x: 0, y: 0, vx: 0, vy: 0, t: 0, active: false, prevX: 0, prevY: 0, moved: false };

  const key = (i, j, o) => o + 2 * (i + 4096) + 16384 * j;

  function readColors() {
    const style = getComputedStyle(canvas);
    lineColor = style.getPropertyValue("--grid-line").trim() || lineColor;
    debrisColor = style.getPropertyValue("--grid-debris").trim() || lineColor;
  }

  function resize() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    width = window.innerWidth;
    height = window.innerHeight;
    canvas.width = Math.round(width * dpr);
    canvas.height = Math.round(height * dpr);
    cx = width / 2;
    cy = height / 2;
    reach = Math.hypot(width, height) / 2 + CELL;
  }

  function toGrid(x, y) {
    const dx = x - cx, dy = y - cy;
    // Rotation inverse (+45°)
    return { gx: dx * COS + dy * SIN, gy: -dx * SIN + dy * COS + scroll };
  }

  function toScreen(gx, gy) {
    const y = gy - scroll;
    return { x: cx + gx * COS - y * SIN, y: cy + gx * SIN + y * COS };
  }

  function spawnDebris(i, j, o, from) {
    if (debris.length >= MAX_DEBRIS) debris.shift();
    const mid = o === 0
      ? toScreen((i + 0.5) * CELL, j * CELL)
      : toScreen(i * CELL, (j + 0.5) * CELL);
    const angle = Math.atan2(SIN, COS) + (o === 1 ? Math.PI / 2 : 0);

    if (reducedMotion.matches) {
      debris.push({ x: mid.x, y: mid.y, a: angle, vx: 0, vy: 0, va: 0, life: 0, ttl: 0.5 });
      return;
    }
    let dx = mid.x - from.x, dy = mid.y - from.y;
    const d = Math.hypot(dx, dy) || 1;
    dx /= d; dy /= d;
    const push = 140 + Math.random() * 220;
    debris.push({
      x: mid.x,
      y: mid.y,
      a: angle,
      vx: dx * push + pointer.vx * 0.35,
      vy: dy * push + pointer.vy * 0.35 - 120 - Math.random() * 160,
      va: (Math.random() - 0.5) * 14,
      life: 0,
      ttl: 1.1 + Math.random() * 0.8,
    });
  }

  /** Casse les segments dont le milieu est à moins de RADIUS du point écran (x, y). */
  function breakAt(x, y, now) {
    const { gx, gy } = toGrid(x, y);
    const i0 = Math.floor((gx - RADIUS) / CELL) - 1, i1 = Math.ceil((gx + RADIUS) / CELL) + 1;
    const j0 = Math.floor((gy - RADIUS) / CELL) - 1, j1 = Math.ceil((gy + RADIUS) / CELL) + 1;
    const r2 = RADIUS * RADIUS;
    const repairAt = REPAIR > 0 ? now + REPAIR : Infinity;

    for (let j = j0; j <= j1; j++) {
      for (let i = i0; i <= i1; i++) {
        for (let o = 0; o < 2; o++) {
          const mx = o === 0 ? (i + 0.5) * CELL : i * CELL;
          const my = o === 0 ? j * CELL : (j + 0.5) * CELL;
          if ((mx - gx) ** 2 + (my - gy) ** 2 > r2) continue;
          const k = key(i, j, o);
          const seg = broken.get(k);
          if (seg) {
            // Déjà cassé : s'il était en train de se réparer, on le recasse.
            if (now >= seg.repairAt) spawnDebris(i, j, o, { x, y });
            seg.repairAt = repairAt;
          } else {
            broken.set(k, { i, j, o, repairAt });
            spawnDebris(i, j, o, { x, y });
          }
        }
      }
    }
  }

  function drawGrid(now) {
    ctx.setTransform(dpr * COS, dpr * SIN, -dpr * SIN, dpr * COS, dpr * cx, dpr * cy);
    ctx.translate(0, -scroll);
    ctx.lineWidth = 1;
    ctx.strokeStyle = lineColor;

    const i0 = Math.floor(-reach / CELL), i1 = Math.ceil(reach / CELL);
    const j0 = Math.floor((scroll - reach) / CELL), j1 = Math.ceil((scroll + reach) / CELL);
    const hasHoles = broken.size > 0;

    ctx.beginPath();
    // Lignes horizontales (dans le repère de la grille)
    for (let j = j0; j <= j1; j++) {
      const y = j * CELL;
      if (!hasHoles) {
        ctx.moveTo(i0 * CELL, y);
        ctx.lineTo(i1 * CELL, y);
        continue;
      }
      let open = false;
      for (let i = i0; i < i1; i++) {
        if (broken.has(key(i, j, 0))) { open = false; continue; }
        if (!open) { ctx.moveTo(i * CELL, y); open = true; }
        ctx.lineTo((i + 1) * CELL, y);
      }
    }
    // Lignes verticales
    for (let i = i0; i <= i1; i++) {
      const x = i * CELL;
      if (!hasHoles) {
        ctx.moveTo(x, j0 * CELL);
        ctx.lineTo(x, j1 * CELL);
        continue;
      }
      let open = false;
      for (let j = j0; j < j1; j++) {
        if (broken.has(key(i, j, 1))) { open = false; continue; }
        if (!open) { ctx.moveTo(x, j * CELL); open = true; }
        ctx.lineTo(x, (j + 1) * CELL);
      }
    }
    ctx.stroke();

    // Segments en cours de réparation (fondu) + nettoyage
    for (const [k, seg] of broken) {
      if (seg.j < j0 - 2 || seg.j > j1 + 2) { broken.delete(k); continue; }
      if (now < seg.repairAt) continue;
      const t = (now - seg.repairAt) / FADE_IN;
      if (t >= 1) { broken.delete(k); continue; }
      ctx.globalAlpha = t;
      ctx.beginPath();
      if (seg.o === 0) {
        ctx.moveTo(seg.i * CELL, seg.j * CELL);
        ctx.lineTo((seg.i + 1) * CELL, seg.j * CELL);
      } else {
        ctx.moveTo(seg.i * CELL, seg.j * CELL);
        ctx.lineTo(seg.i * CELL, (seg.j + 1) * CELL);
      }
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
  }

  function drawDebris(dt) {
    if (!debris.length) return;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.lineWidth = 1.5;
    ctx.lineCap = "round";
    ctx.strokeStyle = debrisColor;
    const half = CELL / 2;
    for (let n = debris.length - 1; n >= 0; n--) {
      const p = debris[n];
      p.life += dt;
      if (p.life >= p.ttl || p.y > height + CELL) { debris.splice(n, 1); continue; }
      p.vy += GRAVITY * dt * (reducedMotion.matches ? 0 : 1);
      p.x += p.vx * dt;
      p.y += p.vy * dt;
      p.a += p.va * dt;
      const ux = Math.cos(p.a) * half, uy = Math.sin(p.a) * half;
      ctx.globalAlpha = 1 - p.life / p.ttl;
      ctx.beginPath();
      ctx.moveTo(p.x - ux, p.y - uy);
      ctx.lineTo(p.x + ux, p.y + uy);
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
  }

  let last = performance.now();
  function frame(now) {
    const dt = Math.min((now - last) / 1000, 0.05);
    last = now;
    if (!reducedMotion.matches) scroll += SPEED * dt;

    // Destruction le long du trajet du curseur (pas de trous si la souris va vite)
    if (pointer.active && pointer.moved) {
      const dx = pointer.x - pointer.prevX, dy = pointer.y - pointer.prevY;
      const steps = Math.max(1, Math.ceil(Math.hypot(dx, dy) / (RADIUS / 2)));
      for (let s = 1; s <= steps; s++) {
        breakAt(pointer.prevX + (dx * s) / steps, pointer.prevY + (dy * s) / steps, now);
      }
      pointer.prevX = pointer.x;
      pointer.prevY = pointer.y;
      pointer.moved = false;
    }

    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    drawGrid(now);
    drawDebris(dt);
    requestAnimationFrame(frame);
  }

  window.addEventListener("pointermove", (e) => {
    const t = e.timeStamp;
    if (pointer.active && t > pointer.t) {
      const k = 1000 / Math.max(t - pointer.t, 8);
      pointer.vx = (e.clientX - pointer.x) * k;
      pointer.vy = (e.clientY - pointer.y) * k;
    } else {
      pointer.prevX = e.clientX;
      pointer.prevY = e.clientY;
    }
    pointer.x = e.clientX;
    pointer.y = e.clientY;
    pointer.t = t;
    pointer.active = true;
    pointer.moved = true;
  }, { passive: true });

  const release = () => { pointer.active = false; pointer.vx = pointer.vy = 0; };
  document.documentElement.addEventListener("pointerleave", release);
  window.addEventListener("blur", release);
  window.addEventListener("resize", resize);
  darkScheme.addEventListener("change", readColors);
  // Docs MkDocs : le bouton clair/sombre de Material change un attribut de <body>.
  new MutationObserver(readColors).observe(document.body, { attributes: true });

  readColors();
  resize();
  requestAnimationFrame(frame);
})();
