const menuButton = document.querySelector(".menu-toggle");
const navigation = document.querySelector("#navigation");

if (menuButton && navigation) {
  menuButton.addEventListener("click", () => {
    const isOpen = menuButton.getAttribute("aria-expanded") === "true";
    menuButton.setAttribute("aria-expanded", String(!isOpen));
    menuButton.setAttribute("aria-label", isOpen ? "Ouvrir le menu" : "Fermer le menu");
    navigation.classList.toggle("is-open", !isOpen);
  });

  navigation.addEventListener("click", (event) => {
    if (event.target instanceof HTMLAnchorElement && window.matchMedia("(max-width: 680px)").matches) {
      menuButton.setAttribute("aria-expanded", "false");
      menuButton.setAttribute("aria-label", "Ouvrir le menu");
      navigation.classList.remove("is-open");
    }
  });
}

const year = document.querySelector("[data-year]");
if (year) {
  year.textContent = String(new Date().getFullYear());
}

// Liens internes (menu, « Découvrir », logo) : défilement vers la section SANS ajouter
// « #section » à l'adresse. Ainsi, un favori ou un lien partagé ouvre toujours le haut de la page.
const versHaut = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";

document.addEventListener("click", (event) => {
  const lien = event.target instanceof Element ? event.target.closest('a[href^="#"]') : null;
  if (!lien || event.ctrlKey || event.metaKey || event.shiftKey) return;
  const cible = document.getElementById(lien.getAttribute("href").slice(1));
  if (!cible) return;
  event.preventDefault();
  if (cible.id === "accueil") {
    window.scrollTo({ top: 0, behavior: versHaut });
  } else {
    cible.scrollIntoView({ behavior: versHaut, block: "start" });
  }
  if (lien.classList.contains("skip-link")) {             // lien d'accessibilité : déplacer aussi le focus
    cible.setAttribute("tabindex", "-1");
    cible.focus({ preventScroll: true });
  }
});

// Anciens favoris enregistrés avec « #section » : on nettoie l'adresse et on revient en haut.
if (window.location.hash) {
  history.replaceState(null, "", window.location.pathname + window.location.search);
  window.addEventListener("load", () => window.scrollTo(0, 0));
  window.scrollTo(0, 0);
}
