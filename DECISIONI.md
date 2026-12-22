# DECISIONI — Nerofumo Tattoo Atelier (demo)

Rileggere insieme a PROGRESSO.md dopo ogni pausa.

## Fase 0 · Cosa riprendo dai tuoi lavori

### Zeta Catering (SITI REALI/zanzibar catering)
- Hero a 100svh con il nome su UNA riga da bordo a bordo: misura con un canvas i bordi veri
  dell'inchiostro della prima e dell'ultima lettera (actualBoundingBoxLeft/Right), due passate
  di calcolo, crenatura ricalcolata tra coppie di lettere, margini uguali a destra e sinistra.
  Ripreso: stessa tecnica (funzione `adatta`), ricalcolata solo quando cambia la larghezza.
- Lettere chiuse in `.ch` con clip-path per l'entrata; titolo nascosto finché il font non è pronto
  (con un tempo massimo), poi visibile. Parallasse con il titolo che sale più lento del video.
- Video: loop con dissolvenza invisibile (xfade), H.264 CFR, senza audio, faststart, poster WebP,
  versione orizzontale e verticale 1080x1920. Lo strumento `_strumenti/video.mjs` è il modello.
- Il video gira solo quando la hero è visibile e la pagina non è nascosta.

### Villa Anna – La Teleferica (SITI REALI/bozza teleferica)
- Titolo maiuscolo spaziato al centro, velo scuro sopra la foto, entrata morbida a scaglioni
  (titolo → sottotitolo → pulsanti). Su computer titolo e pulsanti in basso per non coprire i soggetti.
  Ripreso: il velo graduato e l'entrata a scaglioni. Il soggetto del video (l'ago) resta sopra il testo.

### Velia Beauty Center (demo-centro-estetico)
- config.js unico con commenti in italiano, righe `// SEGNAPOSTO`, `demo: true`, dati legali
  separati (ragione sociale, P.IVA, sede, email privacy, data informativa).
- Agendo preparato ma spento: `agendo: { attivo: false, slug: "" }`, Firebase locale in js/vendor/firebase
  caricato SOLO quando serve, timeout 12 s e ripiego automatico su WhatsApp.
- Agendo gestisce più operatori (staff con staffIds per servizio, busySlots per staffId):
  quindi UNA sola attività Agendo per lo studio e un operatore per tatuatore.
  In config ogni tatuatore ha `agendoSlug: ""` richiesto dal brief: lo uso come "nome operatore
  in Agendo" (abbinamento per nome se vuoto) e, se è uno slug diverso da quello dello studio,
  come attività separata per quel tatuatore. Spiegato nei commenti di config.js.
- per-centri-estetici.html: apertura con esempio di messaggio WhatsApp, "Come funziona" in 4 passi,
  "Due modi di prenotare" (WhatsApp / Agendo), "Facili da cambiare", "Niente cookie", domande, invito
  a provare. Ripresa la stessa struttura per per-tatuatori.html, nello stile scenico di Nerofumo.
- Mappa Leaflet + OpenStreetMap locale, caricata solo al clic.

### Studio Riflesso (sito parrucchiere studio riflesso)
- Stati di Agendo: off / idle / loading / ready / failed. `watchBusy` legge `slots` e `busySlots`
  in tempo reale e li trasforma in blocchi da 5 minuti per operatore; `appointmentSlots` calcola
  gli orari liberi per servizio e operatore. Se Agendo non risponde entro 12 s o l'invio fallisce:
  avviso "Prenotazione online non disponibile" e si finisce su WhatsApp tenendo le scelte fatte.
  Ripreso: stessa macchina a stati; in demo (attivo: false) la disponibilità è dimostrativa.

## Direzione artistica
- "Galleria d'arte di notte + foglio di flash": nero inchiostro, bianco osso, grana di carta.
- Accento: ROSSO SANGUE SCURO (#8F1D1D, versione leggibile su nero #C23A2E solo per piccoli
  dettagli). Perché: è il secondo inchiostro dei flash tradizionali dopo il nero, ed è il colore
  del sigillo (hanko) con cui gli artisti giapponesi firmano i disegni. L'ocra avrebbe spinto
  verso "vintage/barbiere"; il rosso è più teso e più "galleria".
- Font (OFL, woff2 locali): Gloock per titoli (serif display ad alto contrasto, grazie taglienti
  come una lama: perfetto per il nome da bordo a bordo e per i nomi degli stili in outline),
  Instrument Sans per i testi, DM Mono per etichette e didascalie come i cartellini dei flash.
  Scartati: Bodoni Moda (già in Zeta), Cormorant (Villa Anna), Playfair (troppo comune).
- Firma visiva: il "filo d'inchiostro" che scende lungo la pagina e si disegna con clip-path;
  il sigillo rosso con la N come timbro sui flash; numerazione "N. 03 / 11" stile cartellino.

## Foto e video
- Video hero: Pexels 4125984 (cottonbro studio), guanti neri e ago su pelle, molto scuro.
- Foto: Pexels, scelte scure e coerenti; trattamento unico (leggera desaturazione, contrasto,
  neri profondi, tono caldo); ritratti in bianco e nero.
- Ricerca: il sito Pexels blocca gli script (Cloudflare): ID trovati con la ricerca web,
  anteprime scaricate da images.pexels.com e guardate a fogli di confronto.

## Costruzione (fasi 3-5)
- Filo d'inchiostro: un unico SVG sopra la pagina che passa per le etichette delle sezioni e i
  cerchi dei passi; tra due tappe lontane scende lungo il margine (a sinistra e a destra a turno),
  così non attraversa mai testi e foto. Si rivela con clip-path: inset() (rettangolo: il browser
  lo ritaglia senza ridisegnare) e una punta che segue lo scorrimento. Finisce sotto "Lo studio".
- Immagini dietro un clip-path pieno (ritratti dei tatuatori): non uso loading="lazy" del
  browser, perché un'immagine tutta ritagliata risulta "invisibile" e non viene mai scaricata.
  Le carico io quando il contenitore si avvicina.
- Pannelli tatuatori: fissi uno sopra l'altro (sticky) solo su schermi alti almeno 760px;
  su schermi bassi scorrono normali, così niente viene tagliato.
- Disponibilità demo: numero fisso per (tatuatore, giorno), uguale a ogni visita; più giorni pieni
  di esempio in config.js. "Quasi pieno" = meno del 40% degli orari liberi.
- Agendo: una sola attività per lo studio con un operatore per tatuatore (Agendo gestisce più
  operatori), abbinati per nome; agendoSlug del tatuatore se ha un'attività sua. Solo lettura:
  la richiesta parte sempre su WhatsApp e la conferma la dà il tatuatore.
- Testi neutri ("Vedi i giorni liberi di Livia", "trovate insieme il giorno giusto") per non
  dare per scontato il genere di nessuno.

## Versione corta (20/12/2026, richiesta: "più corto e funzionale")
- Manifesto: una sola scena ferma alta 2 schermate (1 di scorrimento); le 4 frasi si danno il
  cambio nello stesso punto in base allo scorrimento, con 4 trattini che segnano il punto.
  Con movimento ridotto le frasi sono tutte visibili, una sotto l'altra.
- Stili: griglia di 11 riquadri + un dodicesimo rosso "Non sai quale?" che porta alla consulenza
  (così la griglia 4×3 / 3×4 / 2×6 è piena). Al passaggio del mouse: "per chi è" e chi lo fa.
  Il clic apre la galleria già filtrata per quello stile.
- Lavori: mosaico a righe come la galleria di Villa Anna (ogni foto cresce in base alla sua forma,
  righe di 7/6 foto su computer, 5/4 su tablet, 2 colonne su telefono con "Vedi tutti").
  L'ultima riga corta ha uno spazio vuoto, così le foto non diventano giganti.
- Tatuatori: 4 schede in una schermata (4 colonne su computer, 2×2 con foto a sinistra su tablet,
  schede che scorrono di lato su telefono: una scheda intera alla volta è più comoda di un 2×2
  minuscolo). Pulsante "Vedi quando è disponibile": parola neutra, va bene per tutti i nomi.
- Stili e tatuatori occupano esattamente lo schermo meno l'header (e meno la barra sotto 960px).
- "Come funziona": 4 colonne con polaroid; su telefono righe compatte. I cerchi dei passi non sono
  più tappe del filo (in fila orizzontale lo facevano passare sopra titolo e foto).
- Spazio tra le sezioni ridotto (--sez 72–128px invece di 96–200px).

## Tema chiaro (20/12/2026, richiesta: "più chiaro e pulito")
- Sfondo avorio #FAF6EF in tinta unita, sezioni alterne in grigio caldo #F1ECE4, riquadri e campi #FFFDF9,
  testo nero inchiostro #17130F, accento rosso invariato (#8F1D1D; #A3261F per le scritte piccole sul chiaro).
- Tolte grana e quadretti: nessuna texture. I token hanno gli stessi nomi di prima (--nero = sfondo,
  --osso = testo), così tutte le regole si sono adattate da sole.
- Sezioni scure solo due: "Hai già un appuntamento?" (con il biglietto chiaro sopra) e il footer.
  Le stesse tinte scure valgono per i testi sopra le foto (hero, riquadri degli stili, didascalie) e per la
  barra in basso del telefono, che resta scura per far vedere bene Chiama/WhatsApp/Prenota.
- Hero: velo molto più leggero. Manifesto: foto con velo avorio e frasi in nero. Studio: la foto si vede
  in pieno sotto il titolo, che sta su una sfumatura avorio.
- Logo: aggiunto assets/logo-scuro.svg per l'header chiaro; quello chiaro resta sopra il video e nel footer.
- Prenotazione, calendario, lightbox e puntatore adattati al chiaro (punta della macchinetta ora scura).

## Puntatore e lightbox (20/12/2026)
- Puntatore a macchinetta da 56 a 36 px (64%). La punta dell'ago resta il punto del clic: il calcolo usa
  LATO = 36 in main.js, che deve restare uguale alla larghezza di .macchinetta nel CSS.
  Scia sottile (0,4–1 px), al massimo 12 punti, sparisce in 0,3 s. Vibrazione sui pulsanti più leggera.
- Bug lightbox: galleria e schede dei tatuatori usavano la stessa lista (LB.lista). Dopo aver aperto una
  miniatura di un tatuatore, le foto della galleria cercavano il loro numero nella lista sbagliata e si
  rivedeva sempre l'ultima foto. Ora la galleria ha la sua lista (listaMosaico) e apriLB ne fa una copia.

## Riquadri degli stili e barra del menu (20/12/2026)
- Con il mouse: il blocco nome + frase + "Lo fa" sta in basso; a riposo è spinto giù (transform) di
  quanto sono alte frase e "Lo fa" (--giu, misurato da JS), così si vede solo il nome. Al passaggio sale
  e frase e "Lo fa" compaiono SOTTO il nome. Velatura scura dal basso solo al passaggio.
- Riquadri bassi (es. Dotwork e geometrico a 1440×900): classe "stretta" = a riposo resta il nome grande
  come negli altri, col mouse sfuma e compare una versione più piccola che lascia spazio alla frase.
  Se ancora non basta ("strettissima") la frase va su una riga.
- Numeri 01–11 su una piccola etichetta scura: si leggono su qualsiasi foto.
- Telefono e tablet senza mouse: solo numero e nome.
- Barra del menu scorsa: fondo avorio pieno (prima era al 97% e i titoli grandi trasparivano).

## Puntatore a macchinetta spento (22/12/2026)
- A volte andava a scatti: spento con puntatoreMacchinetta: false in config.js. Il codice resta in main.js
  e nel CSS; per riaccenderlo basta mettere true (prima va sistemata la fluidità).
- Da spento non si crea niente (SVG, canvas, listener). Le regole "cursor: none" le aggiunge main.js solo da acceso.
