/* ADRemedy — améliorations progressives : le site fonctionne aussi sans JavaScript. */
(function () {
  'use strict';
  document.documentElement.classList.add('js');

  function lire(cle) {
    try { return JSON.parse(window.localStorage.getItem(cle) || '{}') || {}; } catch (e) { return {}; }
  }
  function ecrire(cle, valeur) {
    try { window.localStorage.setItem(cle, JSON.stringify(valeur)); } catch (e) { /* stockage indisponible : suivi non conservé */ }
  }

  document.addEventListener('DOMContentLoaded', function () {
    /* Message d'erreur : le lecteur d'écran et le clavier y sont amenés directement. */
    var aFocaliser = document.querySelector('[data-focus]');
    if (aFocaliser) { aFocaliser.focus(); }

    /* --- Dépôt du rapport : glisser-déposer --- */
    var formulaire = document.querySelector('[data-depot]');
    if (formulaire) {
      var zone = formulaire.querySelector('[data-zone]');
      var champ = formulaire.querySelector('[data-fichier]');
      var nom = formulaire.querySelector('[data-nom]');
      var afficherNom = function () {
        nom.textContent = champ.files && champ.files.length ? 'Fichier choisi : ' + champ.files[0].name : '';
      };
      champ.addEventListener('change', afficherNom);
      ['dragenter', 'dragover'].forEach(function (type) {
        zone.addEventListener(type, function (e) { e.preventDefault(); zone.classList.add('est-survole'); });
      });
      ['dragleave', 'drop'].forEach(function (type) {
        zone.addEventListener(type, function (e) { e.preventDefault(); zone.classList.remove('est-survole'); });
      });
      zone.addEventListener('drop', function (e) {
        if (!e.dataTransfer || !e.dataTransfer.files.length) { return; }
        champ.files = e.dataTransfer.files;
        afficherNom();
      });
      formulaire.addEventListener('submit', function (e) {
        var bouton = e.submitter || formulaire.querySelector('[data-envoyer]');
        if (bouton && !bouton.name && !(champ.files && champ.files.length)) {
          e.preventDefault();
          nom.textContent = 'Choisissez d\'abord le fichier ad_hc_<domaine>.xml.';
          return;
        }
        formulaire.querySelectorAll('button').forEach(function (b) {
          window.setTimeout(function () { b.disabled = true; }, 0);
        });
        if (bouton) { bouton.textContent = 'Analyse en cours…'; }
      });
    }

    /* --- Suivi « Marquer comme fait » : conservé dans ce navigateur uniquement --- */
    var suivi = document.body.getAttribute('data-suivi');
    if (suivi) {
      var cle = 'adremedy:fait:' + suivi;
      var faits = lire(cle);
      var actualiser = function () {
        document.querySelectorAll('[data-fait]').forEach(function (c) {
          var id = c.getAttribute('data-fait');
          c.checked = !!faits[id];
          var carte = c.closest('.carte-action');
          if (carte) { carte.classList.toggle('est-fait', c.checked); }
        });
        document.querySelectorAll('[data-compteur]').forEach(function (el) {
          var ids = (el.getAttribute('data-compteur') || '').split(' ').filter(Boolean);
          var n = ids.filter(function (id) { return faits[id]; }).length;
          el.textContent = ids.length ? n + ' / ' + ids.length : '—';
        });
      };
      document.querySelectorAll('[data-fait]').forEach(function (c) {
        c.addEventListener('change', function () {
          var id = c.getAttribute('data-fait');
          if (c.checked) { faits[id] = new Date().toISOString(); } else { delete faits[id]; }
          ecrire(cle, faits);
          actualiser();
        });
      });
      actualiser();
    }

    /* --- Bascule Simulation / Exécution / Retour arrière --- */
    var bascule = document.querySelector('[data-bascule]');
    if (bascule) {
      var montrer = function () {
        var choix = bascule.querySelector('input:checked').value;
        document.querySelectorAll('[data-panneau]').forEach(function (p) {
          p.hidden = p.getAttribute('data-panneau') !== choix;
        });
      };
      bascule.addEventListener('change', montrer);
      montrer();
    }

    /* --- Boutons « Copier » --- */
    document.querySelectorAll('[data-copier]').forEach(function (bouton) {
      bouton.addEventListener('click', function () {
        var cible = document.getElementById(bouton.getAttribute('data-copier'));
        if (!cible) { return; }
        var texte = cible.textContent.replace(/^PS> /gm, '');
        var confirmer = function (message) {
          var ancien = bouton.parentNode.querySelector('.copie-ok');
          if (ancien) { ancien.remove(); }
          var info = document.createElement('span');
          info.className = 'copie-ok';
          info.setAttribute('role', 'status');
          info.textContent = message;
          bouton.insertAdjacentElement('afterend', info);
          window.setTimeout(function () { info.remove(); }, 2500);
        };
        if (navigator.clipboard && window.isSecureContext) {
          navigator.clipboard.writeText(texte).then(function () { confirmer('Copié'); }, function () { confirmer('Copie impossible : sélectionnez le texte.'); });
        } else {
          confirmer('Copie indisponible ici : sélectionnez le texte.');
        }
      });
    });
  });
}());
