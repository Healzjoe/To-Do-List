(function () {
  // Apply the saved theme immediately, so the page doesn't flash white
  var saved = null;
  try { saved = localStorage.getItem("theme"); } catch (e) {}
  if (!saved) {
    saved = window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  } //tenary operator
  document.documentElement.setAttribute("data-theme", saved);

  document.addEventListener("DOMContentLoaded", function () {

    // Hide flash messages after 5 seconds
    document.querySelectorAll(".flash").forEach(function (el) {
      setTimeout(function () {
        el.style.transition = "opacity 0.5s";
        el.style.opacity = "0";
        setTimeout(function () { el.remove(); }, 500);
      }, 5000);
    });

    // Dark mode toggle
    var btn = document.getElementById("theme-toggle");
    if (!btn) return;

    function refresh() {
      var theme = document.documentElement.getAttribute("data-theme");
      btn.textContent = theme === "dark" ? "☀️" : "🌙";
    }
    refresh();

    btn.addEventListener("click", function () {
      var next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      try { localStorage.setItem("theme", next); } catch (e) {}
      refresh();
    });
  });
})();