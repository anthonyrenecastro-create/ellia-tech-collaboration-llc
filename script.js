// Axiom Zeta Innovations — corporate site behaviour.
// Mobile navigation, contact-form mailto composition, and a restrained
// recursive data-flow canvas in the hero (disabled for reduced motion).
(function () {
  "use strict";
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Close navigation" : "Open navigation");
    });
  }
  var form = document.getElementById("contact-form");
  if (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var data = new FormData(form);
      var subject = data.get("type") + " inquiry — Axiom Zeta Innovations";
      var body = [
        "Name: " + (data.get("name") || ""),
        "Organization: " + (data.get("org") || ""),
        "Inquiry type: " + (data.get("type") || ""),
        "",
        data.get("message") || ""
      ].join("\n");
      window.location.href =
        "mailto:anthony.castro@axiomzetainnovations.com" +
        "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(body);
    });
  }

  document.querySelectorAll("form.waitlist").forEach(function (f) {
    f.addEventListener("submit", function (event) {
      event.preventDefault();
      var data = new FormData(f);
      var body = ["Name: " + (data.get("name") || ""), "Email: " + (data.get("email") || ""), "",
        "Please add me to the list for: " + f.getAttribute("data-subject")].join("\n");
      window.location.href = "mailto:anthony.castro@axiomzetainnovations.com" +
        "?subject=" + encodeURIComponent(f.getAttribute("data-subject")) +
        "&body=" + encodeURIComponent(body);
    });
  });
  var canvas = document.getElementById("flow");
  if (!canvas || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var ctx = canvas.getContext("2d");
  var nodes = [], raf = null;
  function resize() {
    var rect = canvas.parentElement.getBoundingClientRect();
    canvas.width = Math.max(1, Math.floor(rect.width));
    canvas.height = Math.max(1, Math.floor(rect.height));
    var count = Math.min(64, Math.floor(canvas.width / 22));
    nodes = [];
    for (var i = 0; i < count; i++) {
      nodes.push({
        x: Math.random() * canvas.width,
        y: Math.random() * canvas.height,
        vx: (Math.random() - 0.5) * 0.22,
        vy: (Math.random() - 0.5) * 0.22,
        r: Math.random() * 1.6 + 0.6,
        violet: Math.random() < 0.35
      });
    }
  }
  function frame() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    var i, j, a, b, dx, dy, d2;
    for (i = 0; i < nodes.length; i++) {
      a = nodes[i];
      a.x += a.vx; a.y += a.vy;
      if (a.x < 0 || a.x > canvas.width) a.vx *= -1;
      if (a.y < 0 || a.y > canvas.height) a.vy *= -1;
      for (j = i + 1; j < nodes.length; j++) {
        b = nodes[j]; dx = a.x - b.x; dy = a.y - b.y; d2 = dx * dx + dy * dy;
        if (d2 < 15000) {
          ctx.strokeStyle = "rgba(201,162,39," + (0.14 * (1 - d2 / 15000)).toFixed(3) + ")";
          ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
        }
      }
      ctx.fillStyle = a.violet ? "rgba(196,181,253,.85)" : "rgba(236,203,122,.85)";
      ctx.beginPath(); ctx.arc(a.x, a.y, a.r, 0, Math.PI * 2); ctx.fill();
    }
    raf = requestAnimationFrame(frame);
  }
  function start() { if (!raf) raf = requestAnimationFrame(frame); }
  function stop() { if (raf) { cancelAnimationFrame(raf); raf = null; } }
  resize(); start();
  window.addEventListener("resize", resize);
  document.addEventListener("visibilitychange", function () {
    if (document.hidden) stop(); else start();
  });
})();
