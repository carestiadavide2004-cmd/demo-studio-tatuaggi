# PROGRESSO — Nerofumo Tattoo Atelier (demo)

Se ti fermi: rileggi questo file e DECISIONI.md, poi riparti dalla prima fase non spuntata.
GitHub Pages si attiva SOLO alla fine (fase 9). Un commit per fase.

## Fasi
- [x] 0. Studio dei lavori (Zeta, Villa Anna, Velia, Studio Riflesso) → DECISIONI.md
- [x] 1. Base: cartelle, font locali, foto e video Pexels elaborati, credits.md
- [x] 2. config.js completo + logo SVG + monogramma + favicon
- [x] 3. index.html + CSS: hero, manifesto, stili, lavori, tatuatori, processo
- [x] 4. Prenotazione (5 passi, calendario 6 settimane, WhatsApp) + gestione appuntamento + Agendo spento
- [x] 5. FAQ, studio con mappa al clic, footer, puntatore a macchinetta, filo d'inchiostro, magnetici (fatti dentro main.js con la fase 3)
- [ ] 6. per-tatuatori.html, privacy.html, crediti.html, 404, robots, og.jpg
- [ ] 7. Controlli: screenshot 390/768/1440 di ogni sezione e revisione critica
- [ ] 8. Prove Playwright (console, richieste esterne, calendario, WhatsApp, puntatore, reduced-motion, lightbox)
- [ ] 9. GitHub: repository demo-studio-tatuaggi, Pages su main, verifica online

## File di lavoro (fuori dal sito, da cancellare alla fine)
- Scratchpad della sessione: /private/tmp/claude-501/s/173314804115/scratchpad
  (orig/ foto originali, vsrc/ video sorgente, thumbs/ anteprime)

## Note fase 3-5 (20/12/2026)
- js/main.js: tutte le sezioni da config.js, nome gigante (tecnica Zeta), video solo se visibile,
  scene ferme, galleria + lightbox, pannelli tatuatori, filo, puntatore, pulsanti magnetici.
- js/prenota.js: 5 passi, calendario 6 settimane, "Il primo disponibile", WhatsApp, gestione
  appuntamento. js/agendo.js: si carica solo se agendo.attivo = true.
- Provato: nessun errore in console, nessuna richiesta esterna, niente scorrimento laterale a 390,
  giorni pieni disabilitati, messaggio WhatsApp completo e codificato.
