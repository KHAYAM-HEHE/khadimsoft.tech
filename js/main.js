/* KhadimSoft: interactions & motion */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  /* ---------- Nav: scrolled state, progress bar, mobile menu ---------- */
  const nav = $(".nav");
  const progress = $(".progress");
  const onScroll = () => {
    const y = window.scrollY;
    if (nav) nav.classList.toggle("is-scrolled", y > 10);
    if (progress) {
      const max = document.documentElement.scrollHeight - window.innerHeight;
      progress.style.transform = `scaleX(${max > 0 ? Math.min(y / max, 1) : 0})`;
    }
  };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  const toggle = $(".nav__toggle");
  const menu = $("#nav-menu");
  if (toggle && menu) {
    const setOpen = (open) => {
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      menu.classList.toggle("is-open", open);
      nav.classList.toggle("is-open", open);
      document.body.style.overflow = open ? "hidden" : "";
    };
    toggle.addEventListener("click", () => setOpen(toggle.getAttribute("aria-expanded") !== "true"));
    menu.addEventListener("click", (e) => { if (e.target.closest("a")) setOpen(false); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") setOpen(false); });
    window.addEventListener("resize", () => { if (window.innerWidth > 860) setOpen(false); });
  }

  /* ---------- Reveal on scroll ---------- */
  const revealTargets = $$(".reveal, .process");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) { en.target.classList.add("is-visible"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -60px 0px" });
    revealTargets.forEach((el) => io.observe(el));
  } else {
    revealTargets.forEach((el) => el.classList.add("is-visible"));
  }

  /* ---------- Counters ---------- */
  const counters = $$("[data-count]");
  if (counters.length && "IntersectionObserver" in window && !reduceMotion) {
    const co = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        const el = en.target, target = +el.dataset.count, start = performance.now(), dur = 1400;
        const tick = (now) => {
          const p = Math.min((now - start) / dur, 1);
          el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3)));
          if (p < 1) requestAnimationFrame(tick);
        };
        el.textContent = "0";
        requestAnimationFrame(tick);
        co.unobserve(el);
      });
    }, { threshold: 0.6 });
    counters.forEach((el) => co.observe(el));
  }

  /* ---------- Rotating headline word ---------- */
  const rot = $(".rotator");
  if (rot) {
    const words = JSON.parse(rot.dataset.words || "[]");
    const wordEl = $(".rotator__word", rot);
    let i = 0;
    if (words.length > 1 && wordEl) {
      setInterval(() => {
        if (document.hidden) return;
        wordEl.classList.remove("is-in");
        wordEl.classList.add("is-out");
        wordEl.addEventListener("animationend", function swap() {
          wordEl.removeEventListener("animationend", swap);
          i = (i + 1) % words.length;
          wordEl.textContent = words[i];
          wordEl.classList.remove("is-out");
          void wordEl.offsetWidth;
          wordEl.classList.add("is-in");
        });
      }, 2800);
    }
  }

  /* ---------- Spotlight follow ---------- */
  if (finePointer) {
    document.addEventListener("pointermove", (e) => {
      const el = e.target.closest && e.target.closest(".spot");
      if (!el) return;
      const r = el.getBoundingClientRect();
      el.style.setProperty("--mx", `${e.clientX - r.left}px`);
      el.style.setProperty("--my", `${e.clientY - r.top}px`);
    }, { passive: true });
  }

  /* ---------- 3D tilt (product cards) ---------- */
  if (finePointer && !reduceMotion) {
    $$(".tilt").forEach((card) => {
      card.addEventListener("pointermove", (e) => {
        const r = card.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - 0.5;
        const y = (e.clientY - r.top) / r.height - 0.5;
        card.classList.add("is-tilting");
        card.style.setProperty("--ry", `${x * 10}deg`);
        card.style.setProperty("--rx", `${-y * 10}deg`);
      });
      card.addEventListener("pointerleave", () => {
        card.classList.remove("is-tilting");
        card.style.setProperty("--ry", "0deg");
        card.style.setProperty("--rx", "0deg");
      });
    });

    /* Magnetic buttons */
    $$(".magnetic").forEach((btn) => {
      btn.addEventListener("pointermove", (e) => {
        const r = btn.getBoundingClientRect();
        btn.style.setProperty("--bx", `${(e.clientX - r.left - r.width / 2) * 0.18}px`);
        btn.style.setProperty("--by", `${(e.clientY - r.top - r.height / 2) * 0.3}px`);
      });
      btn.addEventListener("pointerleave", () => {
        btn.style.setProperty("--bx", "0px");
        btn.style.setProperty("--by", "0px");
      });
    });
  }

  /* ---------- Hero network canvas ---------- */
  const canvas = $(".hero__canvas");
  if (canvas && canvas.getContext) {
    const ctx = canvas.getContext("2d");
    const colors = ["94,234,212", "56,189,248", "129,140,248"];
    let w = 0, h = 0, dpr = 1, nodes = [], running = false, raf = 0;
    const mouse = { x: -9999, y: -9999 };
    const LINK = 150;

    const resize = () => {
      const r = canvas.getBoundingClientRect();
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = r.width; h = r.height;
      canvas.width = w * dpr; canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const count = Math.min(110, Math.max(36, Math.floor((w * h) / 14000)));
      nodes = Array.from({ length: count }, () => ({
        x: Math.random() * w, y: Math.random() * h,
        vx: (Math.random() - 0.5) * 0.35, vy: (Math.random() - 0.5) * 0.35,
        r: Math.random() * 1.6 + 0.6, c: colors[(Math.random() * colors.length) | 0],
      }));
    };

    const draw = () => {
      ctx.clearRect(0, 0, w, h);
      for (let i = 0; i < nodes.length; i++) {
        const a = nodes[i];
        if (!reduceMotion) {
          a.x += a.vx; a.y += a.vy;
          if (a.x < 0 || a.x > w) a.vx *= -1;
          if (a.y < 0 || a.y > h) a.vy *= -1;
          const mdx = mouse.x - a.x, mdy = mouse.y - a.y, md = Math.hypot(mdx, mdy);
          if (md < 180 && md > 1) { a.x += (mdx / md) * 0.25; a.y += (mdy / md) * 0.25; }
        }
        for (let j = i + 1; j < nodes.length; j++) {
          const b = nodes[j];
          const dx = a.x - b.x, dy = a.y - b.y, d = dx * dx + dy * dy;
          if (d < LINK * LINK) {
            const alpha = (1 - Math.sqrt(d) / LINK) * 0.28;
            ctx.strokeStyle = `rgba(${a.c},${alpha})`;
            ctx.lineWidth = 0.8;
            ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
          }
        }
        const md2 = Math.hypot(mouse.x - a.x, mouse.y - a.y);
        if (md2 < 200) {
          ctx.strokeStyle = `rgba(${a.c},${(1 - md2 / 200) * 0.5})`;
          ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(mouse.x, mouse.y); ctx.stroke();
        }
        ctx.fillStyle = `rgba(${a.c},0.85)`;
        ctx.beginPath(); ctx.arc(a.x, a.y, a.r, 0, Math.PI * 2); ctx.fill();
      }
      // fade the network out toward the bottom-left where the text sits
      const g = ctx.createLinearGradient(0, 0, w * 0.75, 0);
      g.addColorStop(0, "rgba(7,9,13,0.75)");
      g.addColorStop(1, "rgba(7,9,13,0)");
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, w, h);
      if (running) raf = requestAnimationFrame(draw);
    };

    const start = () => { if (!running && !reduceMotion) { running = true; raf = requestAnimationFrame(draw); } };
    const stop = () => { running = false; cancelAnimationFrame(raf); };

    resize();
    draw();
    start();
    let rt;
    window.addEventListener("resize", () => { clearTimeout(rt); rt = setTimeout(() => { resize(); if (reduceMotion) draw(); }, 150); });
    const hero = canvas.parentElement;
    hero.addEventListener("pointermove", (e) => { const r = canvas.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; });
    hero.addEventListener("pointerleave", () => { mouse.x = mouse.y = -9999; });
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(([en]) => (en.isIntersecting ? start() : stop())).observe(hero);
    }
    document.addEventListener("visibilitychange", () => (document.hidden ? stop() : start()));
  }

  /* ---------- Services filter ---------- */
  const filters = $$(".filter");
  const grid = $("#svc-grid");
  if (filters.length && grid) {
    const cards = $$(".svc-card", grid);
    const apply = (cat, animate = true) => {
      filters.forEach((f) => f.classList.toggle("is-active", f.dataset.filter === cat));
      let n = 0;
      cards.forEach((c) => {
        const show = cat === "all" || c.dataset.cat === cat;
        c.classList.toggle("is-hidden", !show);
        c.classList.remove("is-filtered-in");
        if (show && animate) {
          c.classList.add("is-visible");
          c.style.setProperty("--i", n++);
          void c.offsetWidth;
          c.classList.add("is-filtered-in");
        }
      });
    };
    filters.forEach((f) => f.addEventListener("click", () => {
      apply(f.dataset.filter);
      history.replaceState(null, "", f.dataset.filter === "all" ? location.pathname : `#${f.dataset.filter}`);
    }));
    const fromHash = location.hash.slice(1);
    if (fromHash && filters.some((f) => f.dataset.filter === fromHash)) apply(fromHash, false);
  }

  /* ---------- Contact form (composes an email) ---------- */
  const form = $("#contact-form");
  if (form) {
    const params = new URLSearchParams(location.search);
    const pre = params.get("service");
    if (pre && form.service.querySelector(`option[value="${CSS.escape(pre)}"]`)) form.service.value = pre;
    const note = $(".form__note", form);
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      let ok = true;
      ["name", "email", "message"].forEach((k) => {
        const el = form[k];
        const valid = el.value.trim() && (k !== "email" || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value.trim()));
        el.closest(".field").classList.toggle("is-invalid", !valid);
        if (!valid) ok = false;
      });
      if (!ok) {
        note.textContent = "Please fill in your name, a valid email and a short message.";
        note.className = "form__note is-error";
        return;
      }
      const svc = form.service.selectedOptions[0];
      const service = form.service.value ? svc.textContent : "General enquiry";
      const subject = `Project enquiry: ${service} (${form.name.value.trim()})`;
      const body = [
        `Name: ${form.name.value.trim()}`,
        `Email: ${form.email.value.trim()}`,
        `Service: ${service}`,
        `Budget: ${form.budget.value || "Not sure yet"}`,
        "",
        form.message.value.trim(),
      ].join("\n");
      window.location.href = `mailto:hello@khadimsoft.tech?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      note.textContent = "Opening your email app… If nothing happens, email hello@khadimsoft.tech directly.";
      note.className = "form__note is-success";
    });
  }

  /* ---------- Footer year ---------- */
  $$("[data-year]").forEach((el) => { el.textContent = new Date().getFullYear(); });
})();
