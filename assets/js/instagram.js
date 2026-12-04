(function () {
  const raster = document.querySelector('[data-instagram-feed]');
  const vorlage = document.getElementById('instagram-kartenvorlage');
  const stand = document.getElementById('instagram-stand');
  if (!raster || !vorlage || !stand || !raster.dataset.instagramFeed) return;

  function istBeitrag(beitrag) {
    if (!beitrag || typeof beitrag !== 'object') return false;
    return /^https:\/\/www\.instagram\.com\/p\/[A-Za-z0-9_-]+\/$/.test(beitrag.url) &&
      /^data:image\/webp;base64,[A-Za-z0-9+/]+={0,2}$/.test(beitrag.bild) &&
      typeof beitrag.bildAlt === 'string' && beitrag.bildAlt.length <= 300 &&
      typeof beitrag.text === 'string' && beitrag.text.length <= 200 &&
      typeof beitrag.video === 'boolean';
  }

  async function aktualisieren() {
    const abbruch = new AbortController();
    const zeit = setTimeout(() => abbruch.abort(), 8000);
    try {
      const antwort = await fetch(raster.dataset.instagramFeed, {
        cache: 'no-cache',
        credentials: 'omit',
        referrerPolicy: 'no-referrer',
        signal: abbruch.signal,
      });
      if (!antwort.ok) return;
      const feed = await antwort.json();
      const datum = new Date(feed.stand);
      if (!Number.isFinite(datum.getTime()) || !Array.isArray(feed.beitraege) ||
          !feed.beitraege.length || feed.beitraege.length > 4 || !feed.beitraege.every(istBeitrag)) return;

      const karten = feed.beitraege.map((beitrag) => {
        const karte = vorlage.content.cloneNode(true);
        karte.querySelector('a').href = beitrag.url;
        const bild = karte.querySelector('img');
        bild.src = beitrag.bild;
        bild.alt = beitrag.bildAlt;
        karte.querySelector('.instabeitrag__text').textContent = beitrag.text;
        if (!beitrag.video) karte.querySelector('.instabeitrag__plakette').remove();
        return karte;
      });

      const datumstext = new Intl.DateTimeFormat('de-DE', {
        dateStyle: 'long', timeZone: 'Europe/Berlin',
      }).format(datum);
      const einsetzen = function () {
        raster.replaceChildren(...karten);
        stand.textContent = `Stand: ${datumstext}. Die neuesten Beiträge werden automatisch geladen.`;
      };

      // Tastaturfokus auf einer sichtbaren Karte beim Nachladen nicht verlieren.
      if (raster.contains(document.activeElement)) {
        raster.addEventListener('focusout', function spaeter(event) {
          if (raster.contains(event.relatedTarget)) return;
          raster.removeEventListener('focusout', spaeter);
          einsetzen();
        });
        return;
      }
      einsetzen();
    } catch {
      // Wenn der Feed nicht verfügbar ist, bleiben die Karten aus dem HTML sichtbar.
    } finally {
      clearTimeout(zeit);
    }
  }

  if (!('IntersectionObserver' in window)) {
    aktualisieren();
    return;
  }
  const beobachter = new IntersectionObserver((eintraege) => {
    if (!eintraege.some((eintrag) => eintrag.isIntersecting)) return;
    beobachter.disconnect();
    aktualisieren();
  }, { rootMargin: '400px' });
  beobachter.observe(raster);
})();
