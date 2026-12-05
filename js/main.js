/* KhadimSoft: navigation, process line, service filter, contact form */
{
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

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

  /* Process line draws across when it comes into view (content is visible regardless) */
  const routes = $$(".route");
  if ("IntersectionObserver" in window) {
    const routeObserver = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("on"); routeObserver.unobserve(en.target); } });
    }, { threshold: 0.4 });
    routes.forEach((r) => routeObserver.observe(r));
  } else {
    routes.forEach((r) => r.classList.add("on"));
  }

  /* Services filter */
  const tabs = $$(".tab");
  const rows = $$("#svc-rows .row");
  if (tabs.length && rows.length) {
    const apply = (cat) => {
      tabs.forEach((t) => t.classList.toggle("is-active", t.dataset.filter === cat));
      rows.forEach((r) => r.classList.toggle("is-hidden", cat !== "all" && r.dataset.cat !== cat));
    };
    tabs.forEach((t) => t.addEventListener("click", () => {
      apply(t.dataset.filter);
      history.replaceState(null, "", t.dataset.filter === "all" ? location.pathname : `#${t.dataset.filter}`);
    }));
    const fromHash = location.hash.slice(1);
    if (tabs.some((t) => t.dataset.filter === fromHash)) apply(fromHash);
  }

  /* Contact form: composes an email in the visitor's mail app */
  const form = $("#contact-form");
  if (form) {
    const pre = new URLSearchParams(location.search).get("service");
    if (pre && Array.from(form.service.options).some((o) => o.value === pre)) form.service.value = pre;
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
      const service = form.service.value ? form.service.selectedOptions[0].textContent : "General enquiry";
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
      note.textContent = "Opening your email app. If nothing happens, email hello@khadimsoft.tech directly.";
      note.className = "form__note";
    });
  }

  $$("[data-year]").forEach((el) => { el.textContent = new Date().getFullYear(); });
}
