(function () {
  "use strict";
  var button = document.getElementById("menu-btn");
  var nav = document.getElementById("main-nav");
  var mobile = window.matchMedia("(max-width: 760px)");
  if (!button || !nav) return;

  function setMenu(open) {
    nav.classList.toggle("open", open);
    button.setAttribute("aria-expanded", String(open));
  }

  button.parentElement.classList.add("enhanced-menu");
  button.addEventListener("click", function () {
    setMenu(button.getAttribute("aria-expanded") !== "true");
  });
  button.parentElement.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && mobile.matches && nav.classList.contains("open")) {
      setMenu(false);
      button.focus();
    }
  });
  nav.addEventListener("click", function (event) {
    if (!mobile.matches || !event.target.closest("a")) return;
    var link = event.target.closest("a");
    var target = link.hash && link.pathname === location.pathname && document.getElementById(link.hash.slice(1));
    setMenu(false);
    if (target) {
      target.tabIndex = -1;
      target.focus({ preventScroll: true });
    } else {
      button.focus();
    }
  });

  function resetMenu() {
    if (mobile.matches && nav.contains(document.activeElement)) button.focus();
    else if (!mobile.matches && document.activeElement === button) nav.querySelector("a").focus();
    setMenu(false);
  }
  if (mobile.addEventListener) mobile.addEventListener("change", resetMenu);
  else if (mobile.addListener) mobile.addListener(resetMenu);
})();
