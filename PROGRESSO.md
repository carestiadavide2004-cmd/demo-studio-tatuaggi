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
- [x] 6. per-tatuatori.html, privacy.html, crediti.html, 404, robots, og.jpg
- [x] 7. Controlli: screenshot 390/768/1440 di ogni sezione e revisione critica
- [x] 8. Prove Playwright (console, richieste esterne, calendario, WhatsApp, puntatore, reduced-motion, lightbox)
- [x] 9. GitHub: repository demo-studio-tatuaggi, Pages su main, verifica online

## File di lavoro (fuori dal sito, da cancellare alla fine)
- File di lavoro temporanei (originali Pexels, prove): cartella temporanea della sessione, non nel progetto
  (orig/ foto originali, vsrc/ video sorgente, thumbs/ anteprime)

## Note fase 3-5 (20/12/2026)
- js/main.js: tutte le sezioni da config.js, nome gigante (tecnica Zeta), video solo se visibile,
  scene ferme, galleria + lightbox, pannelli tatuatori, filo, puntatore, pulsanti magnetici.
- js/prenota.js: 5 passi, calendario 6 settimane, "Il primo disponibile", WhatsApp, gestione
  appuntamento. js/agendo.js: si carica solo se agendo.attivo = true.
- Provato: nessun errore in console, nessuna richiesta esterna, niente scorrimento laterale a 390,
  giorni pieni disabilitati, messaggio WhatsApp completo e codificato.

## Esito prove (20/12/2026)
- 4 pagine × telefono e computer: 0 errori in console, 0 richieste esterne, 0 cookie, niente scorrimento laterale.
- Puntatore: assente in emulazione touch, presente col mouse.
- Movimento ridotto: tutti i testi e le foto visibili, niente video, niente punta del filo.
- Lightbox: frecce, Esc, scorrimento sbloccato alla chiusura.
- Calendario: giorni pieni e chiusi disabilitati; messaggi WhatsApp completi e codificati
  (tatuatore, giorno, ora, progetto); "Il primo disponibile" va al numero dello studio.
- Hero: NEROFUMO su una riga da 320 a 2560 px; la hero è alta quanto lo schermo e i pulsanti si vedono.
- Lo script controllo.mjs della skill segnala come "rotte" le foto che si caricano solo arrivandoci
  (ritratti e studio) e i font su file://: falsi allarmi, sul server è tutto a posto.

## Online
- https://carestiadavide2004-cmd.github.io/demo-studio-tatuaggi/ (Pages su main, verificato il 20/12/2026: prove ripetute online, tutte passate)

## Versione corta (20/12/2026)
- [x] Manifesto in 2 schermate, stili in griglia, lavori a mosaico, tatuatori in 4 schede, processo compatto
- [x] Controlli 390/768/1440: stili e tatuatori stanno in una schermata; lightbox dalle schede; console pulita
- Altezza della pagina (misurata): computer 1440 da 34 830 a 11 780 px; telefono 390 da 33 365 a 13 500 px.

## Tema chiaro (20/12/2026)
- [x] Avorio + grigio caldo, niente grana, 2 sezioni scure (appuntamento e footer), hero e foto più luminose
- [x] Controlli 390/1440 su tutte le sezioni, prenotazione, lightbox e pagine interne; console pulita

## Puntatore e lightbox (20/12/2026)
- [x] Puntatore al 64%, scia corta (0,3 s), vibrazione leggera; punta = punto del mouse (scarto < 0,2 px)
- [x] Lightbox: 10 clic su foto diverse (tutti, filtro Dario, filtro Giapponese, schede Teo e Mara) + frecce avanti/indietro: tutto giusto

## Riquadri stili e barra (20/12/2026)
- [x] Mouse sopra gli 11 riquadri a 1440, 1280 e 1024: nessuna sovrapposizione, tutto dentro il riquadro
- [x] Barra del menu con fondo pieno; griglia a 390 con solo numero e nome
