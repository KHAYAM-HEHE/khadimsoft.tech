/* KhadimSoft: navigation, hero blade, planner, process line, service search, contact brief */
{
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const calm = window.matchMedia("(prefers-reduced-motion: reduce)");
  const json = (id) => { try { return JSON.parse($(id).textContent); } catch { return {}; } };
  const esc = (t) => t.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  /* Nav: rule under the bar once scrolled, mobile menu */
  const nav = $(".nav");
  const onScroll = () => nav && nav.classList.toggle("is-scrolled", window.scrollY > 8);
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
    menu.addEventListener("click", (ev) => { if (ev.target.closest("a")) setOpen(false); });
    document.addEventListener("keydown", (ev) => { if (ev.key === "Escape") setOpen(false); });
    window.addEventListener("resize", () => { if (window.innerWidth > 900) setOpen(false); });
  }

  /* Hero blade: a slow flutter, rippling harder when the pointer moves across the hero */
  const hero = $(".hero");
  const bladePath = $(".hero .blade path");
  if (hero && bladePath && !calm.matches) {
    const d = bladePath.getAttribute("d");
    const parts = d.split(/(-?\d*\.?\d+)/);           // odd indexes are numbers
    const nums = [];
    for (let i = 1; i < parts.length; i += 2) nums.push(i);
    let energy = 0, t = 0, last = 0, running = false, visible = true, lastX = null, px = 0;

    const frame = (now) => {
      if (!visible) { running = false; return; }
      const dt = last ? Math.min((now - last) / 1000, 0.05) : 0.016;
      last = now;
      t += dt * (1 + energy * 0.08);
      energy *= 0.95;
      const out = parts.slice();
      for (let k = 0; k < nums.length; k += 2) {
        const x = +parts[nums[k]], y = +parts[nums[k + 1]];
        const env = Math.pow(Math.min(Math.max((x - 60) / 500, 0), 1), 1.3);
        const near = Math.exp(-(((x - px) / 140) ** 2));
        const dy = env * ((5 + energy) * Math.sin(x * 0.012 - t * 1.6) + (2 + energy * 0.5) * Math.sin(x * 0.027 - t * 2.3))
                 + env * energy * 0.6 * near * Math.sin(t * 9);
        out[nums[k + 1]] = (y + dy).toFixed(1);
      }
      bladePath.setAttribute("d", out.join(""));
      requestAnimationFrame(frame);
    };
    const start = () => { if (!running) { running = true; last = 0; requestAnimationFrame(frame); } };

    const svg = bladePath.ownerSVGElement;
    hero.addEventListener("pointermove", (ev) => {
      if (lastX !== null) energy = Math.min(energy + Math.abs(ev.clientX - lastX) * 0.06, 16);
      lastX = ev.clientX;
      const r = svg.getBoundingClientRect();
      px = 18 + ((ev.clientX - r.left) / r.width) * 546;    // pointer position in path units
    });
    hero.addEventListener("pointerleave", () => { lastX = null; });
    new IntersectionObserver(([en]) => { visible = en.isIntersecting; if (visible) start(); }).observe(hero);
    start();
  }

  /* Process line: draws across in view; a marker travels to the step you point at */
  const routes = $$(".route");
  if ("IntersectionObserver" in window) {
    const routeObserver = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("on"); routeObserver.unobserve(en.target); } });
    }, { threshold: 0.4 });
    routes.forEach((r) => routeObserver.observe(r));
  } else {
    routes.forEach((r) => r.classList.add("on"));
  }
  routes.forEach((r) => {
    const steps = $$("li", r);
    const go = (li) => {
      steps.forEach((s) => s.classList.toggle("is-at", s === li));
      r.style.setProperty("--x", `${li.offsetLeft}px`);
      r.classList.add("is-live");
    };
    steps.forEach((li) => {
      li.tabIndex = 0;
      li.addEventListener("pointerenter", () => go(li));
      li.addEventListener("focus", () => go(li));
      li.addEventListener("click", () => go(li));
    });
    window.addEventListener("resize", () => { const at = $("li.is-at", r); if (at) go(at); });
  });

  /* Planner: goals in, ranked services out */
  const goalBtns = $$("#planner .chip");
  if (goalBtns.length) {
    const svc = json("#svc-data");
    const list = $("#plan-list"), count = $("#plan-n"), label = $("#plan-label"), send = $("#plan-send");
    const render = () => {
      const on = goalBtns.filter((b) => b.getAttribute("aria-pressed") === "true");
      const score = new Map();
      on.forEach((b) => b.dataset.services.split(" ").forEach((s) => score.set(s, (score.get(s) || 0) + 1)));
      const ranked = [...score.keys()].sort((a, b) => score.get(b) - score.get(a)).slice(0, 6);
      const top = Math.max(1, ...score.values());
      count.textContent = ranked.length;
      label.textContent = ranked.length === 1 ? "service fits" : "services fit";
      list.innerHTML = ranked.length
        ? ranked.map((s, i) => `<li style="--i:${i}"><a href="/services/${s}/"><span class="plan__bar" style="--w:${(score.get(s) / top).toFixed(3)}"></span><b>${esc(svc[s][0])}</b><span>${esc(svc[s][1])}</span></a></li>`).join("")
        : '<li class="plan__empty">Pick a goal on the left to see what fits.</li>';
      const q = new URLSearchParams();
      if (on.length) q.set("goals", on.map((b) => b.dataset.goal).join(","));
      if (ranked.length) q.set("services", ranked.slice(0, 4).join(","));
      send.href = `/contact/${q.toString() ? "?" + q.toString().replace(/%2C/g, ",") : ""}`;
    };
    goalBtns.forEach((b) => b.addEventListener("click", () => {
      b.setAttribute("aria-pressed", String(b.getAttribute("aria-pressed") !== "true"));
      render();
    }));
  }

  /* Services: practice tabs and search work together */
  const tabs = $$(".tab");
  const rows = $$("#svc-rows .row");
  if (tabs.length && rows.length) {
    const search = $("#svc-search"), empty = $("#svc-empty");
    let cat = "all";
    const apply = () => {
      const terms = (search ? search.value : "").toLowerCase().split(/\s+/).filter(Boolean);
      let shown = 0;
      rows.forEach((r) => {
        const hit = (cat === "all" || r.dataset.cat === cat) && terms.every((w) => r.dataset.words.includes(w));
        r.classList.toggle("is-hidden", !hit);
        if (hit) shown++;
      });
      tabs.forEach((t) => t.classList.toggle("is-active", t.dataset.filter === cat));
      if (empty) empty.hidden = shown > 0;
    };
    tabs.forEach((t) => t.addEventListener("click", () => {
      cat = t.dataset.filter;
      apply();
      history.replaceState(null, "", cat === "all" ? location.pathname : `#${cat}`);
    }));
    if (search) {
      search.addEventListener("input", apply);
      document.addEventListener("keydown", (ev) => {
        if (ev.key === "/" && document.activeElement === document.body) { ev.preventDefault(); search.focus(); }
      });
    }
    const fromHash = location.hash.slice(1);
    if (tabs.some((t) => t.dataset.filter === fromHash)) cat = fromHash;
    apply();
  }

  /* Contact form: chips, a live brief, and an email composed in the visitor's mail app */
  const form = $("#contact-form");
  if (form) {
    const boxes = $$('input[name="services"]', form);
    const params = new URLSearchParams(location.search);
    const wanted = [params.get("service"), ...(params.get("services") || "").split(",")].filter(Boolean);
    boxes.forEach((b) => { if (wanted.includes(b.value)) b.checked = true; });
    const goalNames = json("#goal-data");
    const goals = (params.get("goals") || "").split(",").map((g) => goalNames[g]).filter(Boolean);
    if (goals.length && !form.message.value) {
      form.message.value = `What I want to do: ${goals.map((g) => g[0].toLowerCase() + g.slice(1)).join(", ")}.\n\n`;
    }

    const picked = () => boxes.filter((b) => b.checked).map((b) => b.dataset.title);
    const budget = () => (form.querySelector('input[name="budget"]:checked') || {}).value || "Not sure yet";
    const set = (id, text) => {
      const el = $(id);
      if (!el) return;
      const value = text || el.dataset.empty || "";
      if (el.textContent !== value) {
        el.textContent = value;
        el.classList.toggle("is-empty", !text);
        el.classList.remove("flash"); void el.offsetWidth; el.classList.add("flash");
      }
    };
    const preview = () => {
      const name = form.name.value.trim(), email = form.email.value.trim();
      set("#b-from", name && email ? `${name} <${email}>` : name || email);
      set("#b-needs", picked().join(", "));
      set("#b-budget", budget());
      set("#b-msg", form.message.value.trim());
    };
    form.addEventListener("input", preview);
    form.addEventListener("change", preview);
    preview();

    const note = $(".form__note", form);
    form.addEventListener("submit", (ev) => {
      ev.preventDefault();
      let ok = true;
      ["name", "email", "message"].forEach((k) => {
        const el = form[k];
        const v = el.value.trim();
        const valid = v && (k !== "email" || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v));
        el.closest(".field").classList.toggle("is-invalid", !valid);
        if (!valid) ok = false;
      });
      if (!ok) {
        note.textContent = "Please add your name, a valid email and a short message.";
        note.className = "form__note is-error";
        return;
      }
      const services = picked();
      const subject = `Project enquiry: ${services.length ? services.slice(0, 2).join(" + ") + (services.length > 2 ? " +" : "") : "General"} (${form.name.value.trim()})`;
      const body = [
        `Name: ${form.name.value.trim()}`,
        `Email: ${form.email.value.trim()}`,
        `Services: ${services.join(", ") || "Not sure yet"}`,
        `Budget: ${budget()}`,
        "",
        form.message.value.trim(),
      ].join("\n");
      window.location.href = `mailto:hello@khadimsoft.tech?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      note.textContent = "Opening your email app. If nothing happens, email hello@khadimsoft.tech directly.";
      note.className = "form__note";
    });
  }

  $$("[data-year]").forEach((el) => { el.textContent = new Date().getFullYear(); });
}
