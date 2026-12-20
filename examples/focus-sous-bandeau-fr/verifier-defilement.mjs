// Banc d'essai préparé par l’assistant IA d’Edward Amirain pour Vaynerov Technologies.
// Usage dans un projet équipé de Playwright : node verifier-defilement.mjs webkit
import assert from 'node:assert/strict';
import { chromium, firefox, webkit } from 'playwright';

const moteurs = { chromium, firefox, webkit };
const nom = process.argv[2] ?? 'chromium';
if (!Object.hasOwn(moteurs, nom)) throw new Error('Moteur attendu : chromium, firefox ou webkit.');

const styles = {
  'Aucune réserve': '',
  'Marge du champ': '#salle { scroll-margin-top: 80px; }',
  'Réserve du document': 'html { scroll-padding-top: 80px; }',
};

function pageDeTest(style) {
  return `<!doctype html>
    <html lang="fr"><meta charset="utf-8"><title>Retour au champ Salle</title>
    <style>
      body { margin: 0; font: 16px system-ui; }
      header { position: fixed; inset: 0 0 auto; height: 56px; background: #234437; color: white; z-index: 1; }
      main { padding: 610px 24px 1000px; }
      label, input { display: block; }
      input { box-sizing: border-box; width: 240px; height: 44px; margin-bottom: 28px; }
      ${style}
    </style>
    <header>Réservation</header><main>
      <label for="salle">Salle</label><input id="salle">
      <label for="creneau">Créneau</label><input id="creneau">
    </main></html>`;
}

async function attendreAffichage(page) {
  // Laisser le navigateur terminer le défilement associé au focus.
  await page.evaluate(() => new Promise(resolve =>
    requestAnimationFrame(() => requestAnimationFrame(() => requestAnimationFrame(resolve)))));
}

async function mesurer(page) {
  return page.evaluate(() => {
    const champ = document.querySelector('#salle').getBoundingClientRect();
    const basDuBandeau = document.querySelector('header').getBoundingClientRect().bottom;
    const hauteurVisible = Math.max(0, Math.min(champ.bottom, innerHeight) - Math.max(champ.top, basDuBandeau));
    return { haut: champ.top, hauteurVisible, focus: document.activeElement.id };
  });
}

const navigateur = await moteurs[nom].launch();
try {
  const page = await navigateur.newPage({ viewport: { width: 1100, height: 720 }, reducedMotion: 'reduce' });
  const resultats = [];
  for (const [regle, style] of Object.entries(styles)) {
    for (const geste of ['Maj + Tab', 'focus()', 'scrollIntoView(nearest)']) {
      await page.goto('data:text/html;charset=utf-8,' + encodeURIComponent(pageDeTest(style)));
      await page.locator('#creneau').evaluate(champ => champ.focus({ preventScroll: true }));
      await attendreAffichage(page);
      await page.locator('#salle').evaluate(champ => {
        scrollTo({ top: scrollY + champ.getBoundingClientRect().top - 2, behavior: 'instant' });
      });
      await attendreAffichage(page);
      assert.deepEqual(await mesurer(page), { haut: 2, hauteurVisible: 0, focus: 'creneau' });

      const salle = page.locator('#salle');
      if (geste === 'Maj + Tab') {
        await page.keyboard.press('Shift+Tab');
      } else if (geste === 'focus()') {
        await salle.evaluate(champ => champ.focus());
      } else {
        await salle.evaluate(champ => champ.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: 'instant' }));
      }
      await attendreAffichage(page);
      const { haut, hauteurVisible, focus } = await mesurer(page);
      assert.equal(focus, geste === 'scrollIntoView(nearest)' ? 'creneau' : 'salle');
      resultats.push({ règle: regle, geste, focus, 'haut (px)': haut, 'hauteur visible (px)': hauteurVisible });
    }
  }
  console.log(nom, navigateur.version());
  console.table(resultats);
} finally {
  await navigateur.close();
}
