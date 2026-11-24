# JW Time 4.5.0 — Mappa delle modifiche al sito italiano

Stato: **nuova versione del manuale approvata; stile delle pagine italiane uniformato in locale**. Aggiornata il 23 ottobre 2026.

Questa mappa conserva la ricognizione iniziale e le decisioni concordate. Lo stato corrente è nella sezione 14. Le traduzioni inizieranno dopo l’approvazione della versione italiana completa.

## 1. Base di partenza e decisioni già concordate

- Versione Store indicata dall'utente: **4.2.2**. La nuova versione sarà **4.5.0**.
- App: repository `JW_Time_App`, ramo `codex/recording-local-transfer`, commit di partenza `fc586edec68bcdb4e19066f3ba22eda21c82da59`.
- Sito: repository Git separato in `website`, ramo `codex/manuale-media-remoti`, commit di partenza `62fbd848e3212d61189638abc5740284314e08da`.
- Fonte delle novità: le 45 voci italiane delle sezioni 4.2.3–4.2.9 del precedente `resources/release_notes/current.json`, recuperabile dal commit dell'app indicato sopra.
- Il nuovo `current` riunisce queste versioni in **nove punti**; la cronologia pubblica continua direttamente con la 4.2.2 e le versioni precedenti.
- Nella pagina Novità, ogni funzione di ciascuna versione mantiene un badge **NUOVO** o **MIGLIORATO**, usando lo stile esistente. Anche i nove punti della 4.5.0 seguono questo criterio.
- Il controllo dei media dal Monitor Web è **una funzione aggiunta** rispetto alla 4.2.2. La modalità Presentatore è inclusa nello stesso punto delle novità, ma avrà una spiegazione dedicata nel manuale.
- Nel manuale, **8.2 · Timer e programma** e **8.3 · Media** sono voci allo stesso livello, con immagini distinte. Seguono 8.4 Presentatore, 8.5 Aspetto e condivisione, 8.6 Accesso remoto fuori rete. Il punto **16.3 · Controllo remoto di timer e media** riassume i due ambiti con rimandi alle istruzioni operative.
- L’immagine introduttiva del capitolo Monitor Web mostra programma e timer a sinistra e media a destra, con anteprime sfocate, per rendere subito visibili entrambe le funzioni.
- La scelta fra conteggio crescente e decrescente rientra nel punto sul timer.
- OBS è un capitolo autonomo, allo stesso livello di Zoom: **14 · Zoom, 15 · OBS, 16 · Connessione e Server, 17 · Registrazioni, 18 · Pacchetti e backup offline**. Indice, sottopunti e rimandi del manuale italiano seguono questa numerazione.
- Nessun punto autonomo nelle novità per trasparenza dello Schermo Pubblico o singole piccole correzioni. Il manuale deve comunque descrivere il comportamento corrente dove serve.
- Le immagini delle vecchie sezioni Novità sono documentazione storica: conservarle senza modificarne i file o i riferimenti. Per la 4.5.0 aggiungere immagini distinte. Se un asset storico è usato anche dal manuale, creare un nuovo file per il manuale aggiornato.
- Il codice dell'app include 411 lingue in `VERIFIED_WRITTEN_CONTENT_CODES`: la formulazione concordata è **«oltre 400 lingue per i contenuti JW»**. Distinguere sempre lingua dell'interfaccia e lingua dei contenuti; non promettere ogni singolo media in ogni lingua.
- Le pagine presentano le funzioni della 4.5.0 senza indicare disponibilità o date di rilascio nello Store, come richiesto. Il feed delle comunicazioni dell’app è distinto e non viene modificato da una revisione grafica del sito.

## 2. Mappa delle pagine italiane

| Pagina | Stato osservato nei sorgenti locali | Modifica proposta |
| --- | --- | --- |
| [Novità](it/news.html) | Presenta la 4.2.2 come ultima versione Store, con la cronologia precedente. | Aggiungere la 4.5.0 con i nove argomenti concordati, approfondimenti brevi, immagini mirate e collegamenti al manuale. Conservare la cronologia dalla 4.2.2 in giù. |
| [Manuale](it/manual.html) | Indice e introduzione richiamano la 4.2.2. Timer e Monitor Web conservano immagini precedenti. Esiste già un breve paragrafo su Controller e Presentatore. | Aggiornare istruzioni e immagini, ampliare i capitoli esistenti e aggiungere le sezioni sotto elencate. Aggiornare indice, badge, riepilogo iniziale e rimandi. |
| [Home](it/index.html) | Richiamo alla 4.2.2 e presentazione generale per addetto al contatempo, oratori e presidente. | Aggiornare il richiamo alla versione e valorizzare timer personalizzabile, gestione media dal Web, Presentatore, OBS e lingue. Selezionare pochi richiami; i dettagli restano in Novità e Manuale. |
| [FAQ](it/faq.html) | Domande generali su contenuti, connessioni, cache e uso offline. | Aggiungere risposte pratiche su registrazioni in attesa, cartelle sincronizzate, ruoli Web, necessità di OBS e differenza fra lingue dell'interfaccia e dei contenuti. |
| [Comunicazioni](it/communications.html) | Banner e metadati indirizzati alla 4.2.2. | Quando si annuncia la release: versione 4.5.0, identificativo coerente con il `current` e testo breve. Mantenere il collegamento alle novità e la compatibilità con le app precedenti. |
| [Privacy](it/privacy-policy.html) | Descrizione generale di dati locali e accesso remoto; data riportata: 20 giugno 2026. | Rivedere l'accuratezza tecnica per browser privato, dati dei media accessibili ai ruoli autorizzati, registrazioni temporanee e destinazione sincronizzata scelta dall'utente. Adeguare i passaggi effettivamente interessati. |
| [Contatti](it/contacts.html) | Nessun nuovo contenuto richiesto dai nove punti. | Controllare collegamenti e navigazione comuni; nessuna riscrittura specifica proposta. |

Questa è una ricognizione dei sorgenti locali, non una verifica di ciò che è attualmente distribuito online. La lettura del sito pubblico con lo strumento Web non è riuscita.

## 3. Dai nove punti ai capitoli del manuale

Gli identificativi P1–P9 corrispondono all'ordine approvato nel `current`. I nuovi titoli sono proposte; la numerazione definitiva si decide prima di riscrivere l'indice. Conservare, dove possibile, gli ancoraggi esistenti per non interrompere i collegamenti dall'app o da altre pagine.

| Punto | Dove intervenire | Contenuto da spiegare | Immagini necessarie |
| --- | --- | --- | --- |
| **P1 — Interfaccia del timer migliorata e personalizzabile** | [Schermata principale](it/manual.html#schermata-principale), [Manipolazione dei timer](it/manual.html#manipolazione-timer), [Generale](it/manual.html#impostazioni-generale). | Tabella, parte attiva, avanzamento e fine; conteggio crescente/decrescente; vista ridotta; parte attiva fissa durante lo scorrimento e ritorno alla sua posizione; pausa; personalizzazione di testo, spazi e trasparenza con preferenze distinte per tipo di programma. | Nuova panoramica annotata, dettagli della parte attiva e della pausa, vista ridotta, personalizzazione, confronto dei due conteggi. Rivedere i ritagli numerati. |
| **P2 — Nuove funzionalità del Monitor Web** | [Monitor Web](it/manual.html#monitor-web), [Controllo remoto](it/manual.html#monitor-web-controllo-remoto), [Controller e Presentatore](it/manual.html#monitor-web-media), [Connessioni](it/manual.html#impostazioni-connessioni). | Distinguere ruoli e permessi. Spiegare il nuovo controllo dei media: gruppi, riproduzione, volume, immagini e pagine PDF. Mostrare programma e media affiancati, Osservatore compatto, aspetto, schermo intero, QR e copia link dal dispositivo. Aggiungere una sezione Presentatore: richiesta, assegnazione e ordine, autorizzazione, controllo e revoca. | Monitor Web reale su desktop/tablet e telefono, controlli media/PDF, Osservatore compatto, QR/link, assegnazione dal PC e telecomando Presentatore. |
| **P3 — Integrazione con OBS** | Nuova sezione operativa accanto a [Finestra Media](it/manual.html#finestra-media) e capitolo autonomo di configurazione [15 · OBS](it/manual.html#impostazioni-obs). | Collegamento a OBS e scene già configurate; pannello manuale; cambio automatico; modalità semi-automatica e conferma; scena di ritorno. Chiarire che con OBS viene nascosto Zoom Auto, mentre restano disponibili i comandi manuali previsti dalle preferenze. Indicare cosa resta locale al PC e cosa segue il profilo/backup. | Pannello scene, configurazione OBS, scelta automatica/semi-automatica e conferma immagini/PDF. |
| **P4 — Oltre 400 lingue per i contenuti JW** | [Primo avvio](it/manual.html#primo-avvio-guidato), [Generale](it/manual.html#impostazioni-generale), [Media](it/manual.html#impostazioni-media), [Schermo](it/manual.html#impostazioni-schermo). | Distinzione interfaccia/contenuti; selettore con ricerca, recenti e preferiti; programmi, media, cantici e scrittura dell'anno. Spiegare la disponibilità effettiva dei contenuti. Mostrare un esempio di alfabeto non latino o scrittura da destra a sinistra. | Selettore aperto con ricerca e preferiti; eventuale esempio dello Schermo Pubblico in altra scrittura. Rivedere wizard e impostazioni Generale. |
| **P5 — Browser integrato e JW Stream** | Nuova sottosezione di [Finestra Media](it/manual.html#finestra-media); aggiornare la nota già presente in [Media](it/manual.html#impostazioni-media). | Aprire una pagina, navigare, preparare e presentare un video o JW Stream; spiegare il rapporto fra finestra operatore e Schermo Pubblico. Integrare le indicazioni già presenti sulla sessione privata con il flusso pratico. | Finestra browser con i comandi correnti e relativa presentazione pubblica; usare dati dimostrativi senza credenziali personali. |
| **P6 — Salvataggio delle registrazioni audio migliorato** | [REC](it/manual.html#rec-button), [Registrazioni](it/manual.html#impostazioni-registrazioni), FAQ. | Preparazione locale, conversione e trasferimento finale; cartelle sincronizzate; registrazioni in attesa, nuovo tentativo e apertura della cartella; segnaposti; spazio locale. Spiegare che cambiando destinazione o congregazione i file già in attesa conservano quella originale. | Impostazioni aggiornate, avviso registrazioni in attesa e relativi comandi; dettaglio spazio disponibile se utile. |
| **P7 — Resoconto dell'adunanza** | Nuova sottosezione dopo [Manipolazione dei timer](it/manual.html#manipolazione-timer), con rimando dal Monitor Web. | Consultare gli orari dopo Stop, aprire il riepilogo PDF, copiare gli orari; copia e stampa dal Web. Distinguere il resoconto conclusivo dalla semplice stampa di una scaletta. | Comando/pannello resoconto, esempio PDF e riepilogo dal Web. |
| **P8 — Media e transizioni migliorati** | [Finestra Media](it/manual.html#finestra-media), [Programmi manuali](it/manual.html#navigazione-settimanale), [Zoom](it/manual.html#impostazioni-zoom). | Descrivere l'uso corrente di playlist e JWPUB, gruppi, copertine, video associabili a un file locale e gallerie con più immagini. Aggiornare istruzioni su download e ritorno all'oratore quando cambiano il percorso operativo. | Nuova finestra Media annotata, galleria con riferimenti e indicatore di posizione, associazione del file locale se richiede un passaggio non ovvio. Le transizioni si spiegano nel testo; una coppia di immagini statiche non ne dimostra la fluidità. |
| **P9 — Miglioramenti e correzioni di bug** | Breve chiusura in Novità; aggiornamenti mirati in [Ripristino](it/manual.html#ripristino-adunanza), [Schermi](it/manual.html#schermi-contatempo-pubblico), REC e impostazioni. | Nel riepilogo mantenere la formulazione generica concordata. Nel manuale correggere le istruzioni interessate: ripristino dei media usati, conservazione dei media nascosti, trasparenza e puntatore, errori persistenti di salvataggio. | Nessuna immagine obbligatoria per ogni bug. Aggiornare quelle che descrivono comportamenti cambiati. |

## 4. Indice operativo proposto

Mantenere la distinzione attuale fra uso dell'app e pannelli delle impostazioni. Ampliare il manuale con queste sezioni riconoscibili:

1. Timer: vista completa, vista ridotta e personalizzazione; scelta del conteggio.
2. Monitor Web: visualizzazione, controllo del programma e nuovo controllo dei media.
3. Modalità Presentatore: preparazione della sequenza, autorizzazione e uso dal telefono.
4. OBS: configurazione e gestione delle scene, con rimandi ai comandi Media e Zoom.
5. Lingue dei contenuti: ricerca, preferiti e rapporto con la lingua dell'interfaccia.
6. Browser e JW Stream: preparazione e presentazione dei contenuti.
7. Registrazioni: salvataggio locale, trasferimento e file in attesa.
8. Resoconto dell'adunanza: consultazione, PDF, copia e stampa.

Sono sezioni del sito italiano esistente. La scelta di eventuali pagine autonome per i capitoli più lunghi resta da discutere; questa mappa non introduce una nuova struttura di navigazione.

## 5. Piano delle immagini

### Censimento e metodo

- Il manuale italiano richiama **50 screenshot distinti da rivedere**, oltre al logo. La pagina Novità richiama altri **2 screenshot storici da conservare invariati**, esclusi dal lavoro di rigenerazione. I file riferiti risultano presenti. Le nuove immagini della sezione Novità 4.5.0 saranno aggiunte separatamente. Questo conteggio riguarda le immagini usate nelle pagine, non tutti i file archiviati.
- Il manifest `screenshot-fixtures/v4/manifest.json` contiene 69 definizioni di cattura, di cui 60 con un file di uscita; dichiara ancora `app_version: 4.2.0`.
- Il manuale e le novità usano anche tre file Media `v4-1` che non corrispondono ai nomi `v4` prodotti dalle rispettive catture del manifest. Per gli asset da aggiornare nel manuale, riallineare ricetta, nuovo file generato e riferimento HTML. Conservare i file e i riferimenti delle Novità storiche.
- La [guida screenshot](SCREENSHOT_GUIDE_IT.md) e il runner dell'app `scripts/run_website_screenshots.py` forniscono la procedura esistente. Occorre aggiornare scenari, ritagli, annotazioni e versione; lanciare il vecchio manifest non basta a documentare la 4.5.0.
- Nel runner corrente le viste del Monitor Web sono disegnate da `_draw_monitor_web_page`, non catturate dal browser reale. Per il nuovo sito proporre catture dell'interfaccia Web effettiva con dati dimostrativi controllati, così da mostrare fedelmente le nuove funzioni.
- Definire prima i testi e gli stati da mostrare. Poi produrre e verificare le immagini italiane; replicare il metodo nelle altre lingue dopo l'approvazione.
- Le catture native vanno programmate concordando disponibilità del desktop e durata. Usare profili isolati e l'area esterna validata per i temporanei. Gli asset finali appartengono al repository del sito.

### Immagini esistenti: decisione preliminare

| Famiglia | Azione proposta | Motivo |
| --- | --- | --- |
| Schermata principale, aree numerate, tabella, parte attiva, pausa, orari | **Sostituire** | Interfaccia e organizzazione visiva del timer cambiate. Rivedere anche numerazione e didascalie. |
| Finestra Media e pannello musica | **Aggiornare la panoramica; verificare il pannello musica** | Nuovi controlli e integrazione OBS. Ricontrollare le aree annotate. |
| Monitor Web e Controller | **Sostituire** | Nuova interfaccia e nuovi media/ruoli da rappresentare con il prodotto reale. |
| Generale, Media, Connessioni, Registrazioni | **Aggiornare** | Nuove opzioni e percorsi operativi. |
| Primo avvio, Programma/Manuale, Adunanze, Schermo, Zoom, Backup | **Confrontare con la 4.5.0 e aggiornare le differenze** | Possibili nuovi selettori, testi e comandi; il solo nome `v4` non dimostra che un'immagine sia superata. |
| Editor Contatempo, messaggi, profili, protezione Impostazioni, schermi di esempio | **Rivedere tutte; conservare quelle ancora fedeli** | Verificare aspetto, terminologia, titoli di versione e riferimenti, senza rifare immagini corrette solo per cambiare il nome. |
| Immagini della cronologia precedente nelle Novità | **Conservare invariate** | Documentano la versione presentata. Non sovrascrivere i file, anche se un'altra pagina li riutilizza. La sezione 4.5.0 avrà immagini nuove e distinte. |

### Stati aggiuntivi da mostrare

| Scenario | Obiettivo della nuova immagine |
| --- | --- |
| Timer ridotto e parte attiva fissa | Capire cosa rimane visibile e come tornare alla riga attiva. |
| Personalizzazione del timer | Individuare controlli e differenze fra parte attiva e altre righe. |
| Conteggio crescente/decrescente | Vedere la stessa parte nelle due modalità. |
| Web con programma e media affiancati | Comprendere la nuova organizzazione su schermo ampio. |
| Web su telefono con media/PDF attivo | Individuare comandi e cambio pagina. |
| Osservatore compatto | Riconoscere la visualizzazione dedicata. |
| Presentatore: assegnazione e telecomando | Mostrare i due lati del flusso, regia e oratore. |
| QR e link dal Monitor Web | Trovare i nuovi comandi di condivisione. |
| Pannello e impostazioni OBS | Configurare il collegamento e riconoscere scena attiva/ritorno. |
| Conferma semi-automatica OBS | Capire il passaggio richiesto per immagini e PDF. |
| Selettore delle lingue | Mostrare ricerca, recenti, preferiti e ampiezza del catalogo. |
| Browser/JW Stream | Preparare e presentare il contenuto con i comandi correnti. |
| Registrazioni in attesa | Capire lo stato e come riprovare o trovare i file. |
| Resoconto: app, PDF e Web | Distinguere apertura, copia e stampa. |
| Galleria delle pubblicazioni | Riconoscere riferimenti, ordine e posizione nella galleria. |

Ogni scenario può richiedere più di un'immagine o essere riunito con un altro: non è ancora una stima definitiva del numero di catture.

## 6. Tracciabilità delle 45 voci precedenti

L'identificativo `versione/n` indica la posizione, a partire da 1, nel `current` italiano al commit app di partenza. La tabella conserva gli argomenti da consultare durante la scrittura; non impone di riportare ogni correzione singolarmente nel sito. I dettagli tecnici di diagnostica restano interni se non cambiano un'azione dell'utente.

| Voce | Contenuto precedente | Destinazione |
| --- | --- | --- |
| 4.2.3/1 | Lingue dei contenuti, ricerca, recenti, preferiti, alfabeti e direzione del testo | P4; Generale, primo avvio e Schermo |
| 4.2.3/2 | Browser, JW Stream, presentazione pubblica e puntatore | P5; browser e Schermi |
| 4.2.3/3 | Catalogo e gruppi Media, riproduzione, volume e PDF dal Controller | P2; controllo media Web |
| 4.2.3/4 | Assegnazione, ordine, autorizzazione e revoca del Presentatore | P2; sezione Presentatore |
| 4.2.3/5 | Scene OBS, automazione, ritorno, preferite e comandi manuali | P3; OBS |
| 4.2.3/6 | Conteggio crescente/decrescente, fine, compensazioni, recupero e cambi dell'ora | P1 per il conteggio; P9 per correzioni; Timer e Ripristino |
| 4.2.3/7 | Playlist/JWPUB, gruppi, ordine, copertine e associazione di video locali | P8; Media e Programma manuale |
| 4.2.3/8 | Nuovi tentativi e priorità download, transizioni, riproduzione e ritorno Zoom | P8; Media e Zoom |
| 4.2.3/9 | Avvio Web, riconnessione, account Windows e messaggi di errore | P2/P9; Monitor Web e FAQ |
| 4.2.3/10 | Audio, PIN, salvataggi, backup, comandi, musica, layout e traduzioni | P9; solo istruzioni interessate |
| 4.2.4/1 | Annullamento immediato della registrazione senza avvisi inutili | P6/P9; REC se utile |
| 4.2.4/2 | Log audio e tutela delle registrazioni recuperabili | P6/P9; recupero nel manuale, diagnostica tecnica interna |
| 4.2.4/3 | Avvio/ripristino video, chiusura attività e OBS nei nuovi profili | P3/P8/P9; descrizione generale |
| 4.2.5/1 | Pannello scene OBS compatto e stato attiva/ritorno | P3; pannello OBS |
| 4.2.5/2 | Automatica/semi-automatica, conferma e comportamento del media già aperto | P3; modalità OBS |
| 4.2.5/3 | OBS nasconde Zoom Auto, mantenendo i comandi Zoom manuali | P3; OBS e Zoom |
| 4.2.5/4 | Verifica scene, preferenze, backup, porta e password locali | P3/P9; configurazione OBS e profili |
| 4.2.6/1 | Reset, ripartenza e tempo dello studio biblico | P9; istruzioni Timer |
| 4.2.6/2 | Ricerca dispositivi e cambi di parte durante avvio registrazione | P6/P9; REC |
| 4.2.6/3 | Copie di recupero illeggibili e ripristino della tabella | P9; Ripristino |
| 4.2.6/4 | Connessione Web e ripristino della fonte ufficiale senza azzerare il programma | P2/P9; Connessioni |
| 4.2.6/5 | Gallerie con più immagini, riferimenti e posizione | P8; Media, nuova spiegazione illustrata |
| 4.2.6/6 | Transizioni e pulizia cache con tutela dei media protetti | P8/P9; Media e FAQ cache |
| 4.2.7/1 | Scheda attiva, avanzamento, fine, pausa e adattamento dei comandi | P1; Timer |
| 4.2.7/2 | Testo, spazi, trasparenza e preferenze per tipo di programma | P1; Personalizzazione |
| 4.2.7/3 | Vista ridotta, parte attiva fissa e navigazione | P1; Timer |
| 4.2.7/4 | Web programma/media, Osservatore, aspetto, telefono e schermo intero | P2; Monitor Web |
| 4.2.7/5 | Orari dopo Stop, PDF, copia e stampa del riepilogo | P7; nuovo Resoconto |
| 4.2.7/6 | Attese ricerca dispositivi e conteggio spazio delle registrazioni | P6/P9; Registrazioni |
| 4.2.7/7 | Indicatori download dopo completamento, annullamento o errore | P8/P9; Media |
| 4.2.7/8 | Compensazione studio biblico, testi, server e avviso bozza manuale | P9; aggiornamenti mirati alle istruzioni |
| 4.2.7/9 | Salvataggi di profili, disposizione media e recupero durante brevi accessi esterni | P9; affidabilità generale |
| 4.2.8/1 | Audio e MP3 preparati localmente prima del trasferimento | P6; Registrazioni |
| 4.2.8/2 | File in attesa, tentativi automatici, riprova e apertura cartella | P6; Registrazioni e FAQ |
| 4.2.8/3 | Segnaposti, vecchie registrazioni e conservazione destinazione originale | P6; dettagli Registrazioni |
| 4.2.8/4 | Avviso sotto 2 GB e aggiornamento conteggio file/spazio | P6; Registrazioni |
| 4.2.8/5 | Minori interferenze dei controlli in background sui salvataggi | P9; affidabilità generale |
| 4.2.9/1 | Durata pausa nelle viste completa, ridotta e fissa; indicatori | P1; Timer |
| 4.2.9/2 | Freccia di ritorno, modifica della scheda fissa e selezione righe | P1/P2; Timer e Monitor Web |
| 4.2.9/3 | Mostrare/salvare QR e copiare link dal dispositivo Web | P2; Monitor Web |
| 4.2.9/4 | Trasparenza pubblica, visibilità e protezione del puntatore | P9; Schermi, senza voce autonoma nelle novità |
| 4.2.9/5 | Recupero media usati, azzeramento al nuovo avvio e media nascosti | P9; Ripristino e Media |
| 4.2.9/6 | Nome registrazione dopo recupero e annullamento in pausa iniziale | P6/P9; REC |
| 4.2.9/7 | Posizione dei campi cantici della Commemorazione | P9; rivedere l'immagine solo se rappresenta quei campi |
| 4.2.9/8 | Stabilità Media/Impostazioni e salvataggi senza ripetere download | P8/P9; affidabilità generale |

## 7. Ordine di lavoro da valutare

1. Concordare questa mappa e l'organizzazione dei capitoli, soprattutto Presentatore, OBS e Resoconto.
2. Scrivere la pagina Novità italiana e i capitoli del manuale, usando la stessa terminologia del `current` e dell'app.
3. Fissare per ogni capitolo gli stati da illustrare; aggiornare la ricetta delle catture.
4. Produrre e controllare le immagini italiane; completare didascalie, testi alternativi e rimandi.
5. Allineare home, FAQ e passaggi tecnici della privacy. Rivedere insieme il sito italiano completo, anche su telefono.
6. Dopo l'approvazione italiana, tradurre e replicare struttura e immagini nelle altre dieci lingue, verificando testi e impaginazione.
7. Allineare metadati di release, README e `scripts/audit_site_release.py`; verificare link, ancoraggi, immagini e coerenza di versione. Pubblicare gli annunci quando la 4.5.0 è disponibile nello Store.

Il vecchio `SITE_UPDATE_HANDOFF.md` resta un riferimento storico della 4.0: non usare i suoi numeri di versione, elenco ridotto di lingue o rami come istruzioni operative attuali.

## 8. Verifiche di questa mappa

Ricognizione eseguita su pagine HTML, riferimenti alle immagini, manifest delle catture e punti di ingresso del runner. La selezione definitiva delle immagini da conservare richiede ancora il confronto visivo con l'app 4.5.0. La ricognizione iniziale non comprendeva catture o modifiche alle pagine. Il primo intervento sul timer è ora descritto nella sezione 10. Traduzioni del sito, build e pubblicazione restano da affrontare nelle fasi successive.

## 9. Stima preliminare per completare la versione italiana

Stima di pianificazione, non durata misurata: **8–14 ore di lavoro effettivo**, escluse le attese per le revisioni dell'utente. Include una normale tornata di correzioni, mantenendo l'impostazione grafica del sito esistente.

| Attività | Stima |
| --- | --- |
| Testi e HTML: Novità, capitoli del manuale, home, FAQ e passaggi tecnici interessati | 3–4 ore |
| Adeguamento degli scenari e della procedura di cattura, inclusi i nuovi flussi | 1–2 ore |
| Catture, ritagli, annotazioni, inserimento e revisione delle immagini italiane | 2–4 ore |
| Verifica su desktop e telefono, link, ancoraggi, immagini e coerenza dei testi | 1–2 ore |
| Normali correzioni dopo la revisione italiana | 1–2 ore |

L'incertezza principale riguarda l'adattamento del vecchio runner e le nuove catture reali del Monitor Web, del Presentatore e di OBS. Dopo il primo capitolo completo, con le sue immagini, aggiornare la stima in base ai tempi effettivi. Se emergono difetti dell'app o modifiche sostanziali alla struttura del sito, valutarne separatamente l'impatto.

Le 2 immagini storiche delle Novità sono escluse dalla rigenerazione; i 50 screenshot del manuale vanno confrontati, ma non necessariamente rifatti tutti. La quantità definitiva delle immagini nuove dipende dai capitoli approvati. L'uso del desktop sarà limitato a sessioni di cattura concordate.

Questa stima riguarda il sito italiano completo e pronto per la revisione finale; traduzioni nelle altre lingue, build dell'app e pubblicazione restano fasi separate.


## 10. Primo capitolo italiano pronto per la revisione — Timer

Aggiornati i capitoli 1 (Schermata principale) e 3 (Gestione e personalizzazione dei timer), con i rimandi pertinenti da indice e Impostazioni → Generale. Il capitolo 3 comprende avvio e pausa, scelta crescente/decrescente, aspetto della tabella, vista ridotta, scheda fissa e ritorno alla parte attiva, modifica delle righe, orari di fine e adattivi.

La ricetta produce 19 immagini reali dell’app, acquisite fuori schermo con profilo isolato e dati dimostrativi. Dopo la revisione sono state ripristinate le otto schede originali, la panoramica numerata e le sfocature nei dettagli. I bordi mantengono i colori precedenti. Le frecce di Successiva usano il font verificato nell’app Windows; sono illustrati separatamente i comandi con pausa manuale e automatica. La panoramica non annotata resta il sorgente per i ritagli e per le anteprime Store. Su richiesta dell’utente, le catture sono state poi rifatte con una finestra di 680 × 760 pixel, più compatta in larghezza e con spazio sufficiente per la barra Novità. Tutti i dettagli e le annotazioni sono stati ricalcolati, mantenendo la struttura delle otto schede. La ricetta `screenshot-fixtures/v4.5/manifest.json` e `SCREENSHOT_GUIDE_IT.md` entrano nel versionamento del sito.

Pulizia concordata: eliminate 16 immagini italiane obsolete, compresi tre derivati non più necessari, e la vecchia galleria locale di lavoro v4. Prima della rimozione sono stati controllati i lettori e la recuperabilità in Git. I tre riferimenti della procedura per le anteprime Store ora risolvono alle nuove immagini italiane; le altre lingue mantengono i propri asset. Le immagini storiche delle Novità sono identiche a Git HEAD. Il manuale italiano richiama ora 55 screenshot distinti, oltre al logo; il precedente conteggio di 50 descriveva la situazione iniziale.

Verifiche aggiornate: 48 test delle catture e 6 casi sentinella superati; dopo l’isolamento del fallback del font, 37 test timer/font superati. Ruff e Mypy superati. Acquisite 19 immagini con chiusura pulita dell’app; verificati numerazione, otto dettagli sfocati, comandi reali, collegamenti e file presenti. Le immagini richiamate dalle Novità nelle 11 lingue restano identiche a Git HEAD. Il controllo metadati passa ancora sulla versione pubblicata 4.2.2: questo intervento prepara il timer 4.5.0 senza anticipare l’annuncio del rilascio. La prima verifica visiva non aveva rilevato le frecce errate né preservato le schede; la correzione e un errore di fixture risolto sono documentati in diagnostica.

La revisione riguarda testi, quantità e taglio delle immagini e organizzazione del capitolo. Gli altri capitoli, le traduzioni e la pubblicazione attendono la revisione italiana. La stima generale di 8–14 ore resta preliminare: le catture Qt fuori schermo sono rapide, ma Monitor Web, Presentatore e OBS richiederanno scenari differenti e non sono ancora stati misurati.

## 11. Correzioni mirate alle immagini Media e Schermo Pubblico

Su richiesta dell'utente, sostituita la panoramica Media con la sua schermata reale del 19–25 ottobre 2026:
sei anteprime sfocate, quattro riferimenti numerati conservati, pannello musica ricavato dalla stessa cattura.
Adeguati soltanto i riferimenti e i brevi testi necessari a descrivere queste immagini. Nei tre esempi dello
Schermo Pubblico, sostituito `JW` con `LOGO` senza cambiare il quadratino di 84 × 84 pixel o il resto dell'immagine.
La ricetta riproducibile è indicata nella guida screenshot. Le immagini storiche delle Novità restano invariate.

Queste correzioni non completano la revisione dei capitoli 4 e 5 per la 4.5.0: rimangono da trattare le nuove
funzionalità previste nella mappa. Sono pronti per la revisione i capitoli 1 e 3 del timer; gli altri capitoli
e le altre pagine italiane restano da aggiornare. Traduzioni e pubblicazione non sono iniziate.


## 12. Bozza italiana estesa e indice compatto

Dopo l'autorizzazione «procedi anche con le altre aree», aggiornati Manuale, Home, Novità, FAQ
e descrizioni tecniche della Privacy. Le sezioni 2–11 sopra registrano il piano e le tappe precedenti;
le frasi «da aggiornare» in quelle ricognizioni non rappresentano più lo stato complessivo.

- Manuale: browser/JW Stream, importazioni e gallerie, OBS operativo e configurazione, Monitor Web
  con media e Presentatore, condivisione, registrazioni in attesa, resoconto, lingue dei contenuti.
- Impostazioni: dieci nuove viste con OBS nella barra laterale e Novità 4.5.0 in blu in Generale;
  aggiornati anche wizard, protezione e pannelli inferiori. Numerazione e vecchi ancoraggi preservati.
- Indice: otto capitoli principali della Parte I, sottoargomenti a comparsa, un gruppo aperto alla volta;
  apertura con mouse, clic, tocco e tastiera. Nuovi ancoraggi per i sottoargomenti prima senza link.
- Novità: anteprima con i nove punti concordati e collegamenti al manuale. Home e FAQ richiamano
  le nuove funzioni. Comunicazioni e metadati Store restano sulla versione pubblicata 4.2.2.
- Il manuale usa 65 screenshot distinti oltre al logo. Nove immagini delle viste Schermo/Messaggi
  e dell'editor sono state conservate; la loro conservazione non equivale a una nuova cattura della 4.5.0.
- Le 23 immagini referenziate dalle Novità storiche nelle undici lingue sono identiche a Git HEAD.
  Ritirati altri 23 file italiani sostituiti e un output dimostrativo inutilizzato; aggiornati i lettori
  italiani delle anteprime Store. Gli asset delle altre lingue rimangono al loro posto.

Verifiche: collegamenti locali e ancoraggi italiani, riferimenti immagine, tastiera/clic dell'indice,
resa desktop e telefono. 69 test mirati e sentinelle passati; dettagli, limiti e ricevute in diagnostica.
Un gruppo di sei catture ha scritto tutti i PNG ma il processo è terminato con codice 1;
si conservano rapporto e profilo minimo, senza dichiararlo riuscito o attribuirlo a un difetto dell'app.

Da valutare con l'utente: testi, ordine dei capitoli, quantità/taglio delle immagini e nuovo indice.
Solo dopo l'approvazione si preparano le traduzioni; pubblicazione e annuncio Store sono fasi successive.

## 13. Nuova lettura guidata estesa a tutto il manuale italiano

Approvata l'impostazione della prova Timer, la nuova pagina `it/manuale-anteprima.html`
la estende a tutti i capitoli: configurazione iniziale, interfaccia e funzioni, impostazioni.
Ogni argomento presenta il punto di accesso e i primi passaggi; le spiegazioni dettagliate
e le schermate più lunghe si aprono quando servono. L'indice laterale mostra i capitoli
principali con sottoargomenti a comparsa; su telefono parte chiuso. I collegamenti diretti
aprono gli approfondimenti che contengono la destinazione.

Il manuale attuale `it/manual.html` e la prova `it/prova-timer.html` restano identici
alla situazione precedente a questa estensione, disponibili per il confronto.
Anche i 65 screenshot distinti restano identici: numeri, bordi e sfocature sono conservati.
La nuova pagina conserva tutti gli 84 identificatori precedenti e permette di aprire
le immagini a dimensione intera. Ogni capitolo rimanda al corrispondente del manuale attuale.

File specifici: `css/manuale-guida.css` e `js/manuale-guida.js`. Il foglio di stile riusa
`css/prova-timer.css`; l'indice dell'anteprima è gestito da `js/manuale-guida.js`.
`js/manual-index.js` resta in uso nel manuale di confronto. Queste dipendenze vanno mantenute.
La pagina è un'anteprima locale esclusa dall'indicizzazione: i collegamenti del sito
continuano a portare al manuale attuale, in attesa della revisione italiana.

Verificati 307 riferimenti locali, apertura dei 105 approfondimenti, caricamento di tutte
le 68 immagini presenti nella pagina (incluse ripetizioni e logo), navigazione con tastiera
e collegamenti diretti. Nessuno scorrimento orizzontale a 320, 390, 768 e 1440 pixel,
anche con tutti gli approfondimenti aperti. Controllati i temi chiaro e scuro.
Confronto SHA-256: tutti i 726 file HTML/CSS/JS e immagini preesistenti verificati sono invariati.
Ricevuta: `diagnostica/timer-manuale-it-450-20261023/revisione-lettura-manuale.json` nel repository app.
Nessuna nuova cattura dell'app, traduzione o pubblicazione in questa fase.

Revisione visiva successiva: su richiesta dell'utente, le 13 panoramiche di Media,
editor Contatempo, Protezione e pannelli delle Impostazioni sono ora sempre visibili
prima dei passaggi iniziali. Le 8 aree della schermata principale e le 4 aree Media
richiamano nei titoli apribili il numero e lo stesso colore dell'immagine; i sottoargomenti
dell'indice usano il relativo bordo colorato. Restano 92 approfondimenti apribili.
Immagini, numerazione, sfocature e versioni di confronto non cambiano. La ricevuta
registra questa revisione separatamente dalla verifica iniziale dei 105 approfondimenti.

Affiancamento della panoramica Media: con spazio sufficiente, passaggi iniziali e quattro
aree numerate stanno a sinistra, mentre l'immagine resta a destra, intera e ingrandibile.
Quando lo spazio non basta, la panoramica visibile precede le istruzioni in una colonna.
Testi, immagini, colori e altri capitoli restano invariati. Verificata l'assenza di
scorrimento orizzontale a 320, 390, 768, 900, 1024, 1280 e 1440 pixel.

Revisione di navigazione e leggibilità: nell'anteprima i sottoargomenti si aprono soltanto
con clic/tocco sulla freccia o con la tastiera. Ogni gruppo resta aperto fino alla sua
chiusura esplicita; seguire un collegamento o aprire un altro gruppo non ne modifica
l'altezza. Esc chiude il gruppo corrente e riporta il focus alla freccia. Su telefono
la scelta di un argomento richiude l'indice generale, mantenendo i gruppi scelti.

L'area di lettura ha uno sfondo leggermente più chiaro, con sfumatura discreta; il menu
mantiene lo sfondo precedente. I Controlli prima dell'adunanza sono una scheda azzurra
più chiara, distinta dai capitoli. Nei dettagli 1.3, 1.4, 1.5 e 1.7 testo e ritaglio
sono affiancati quando lo spazio basta, con l'immagine a destra. Le immagini larghe
1.1, 1.2, 1.6 e 1.8 conservano la disposizione verticale e la larghezza disponibile.
Immagini, sfocature e versioni di confronto restano invariate. L'assenza di colori
segnalata in Firefox è stata ricondotta dall'utente alla sua personalizzazione/estensione
del browser; non è stata modificata la gestione dei colori del sito per aggirarla.

Revisione successiva dell'aspetto: dopo il confronto, la sfumatura dell'area di lettura
è stata resa più trasparente (30% di opacità sul solo sfondo); testi e immagini restano
opachi. Primo avvio e Controlli prima dell'adunanza condividono la scheda azzurra,
mentre gli altri 21 titoli di capitolo hanno una fascia discreta e maggiore separazione.
Il menu desktop è circa il 17% più compatto in altezza, con gli stessi caratteri e
aperture indipendenti a clic. Su telefono le frecce hanno un'area di 44 × 44 pixel.
Gli approfondimenti hanno bordo e freccia blu; le 12 aree numerate conservano i colori
associati alle immagini.

Revisione dei contenuti apribili: controllati i capitoli e rimossi i doppioni più evidenti
in 15 sezioni. «Per iniziare» conserva la sequenza operativa; gli approfondimenti
aggiungono comportamenti, opzioni, limiti e casi particolari. Per esempio, la Protezione
spiega ora il blocco alla chiusura, la gestione delle credenziali e l'esclusione dai backup,
senza ripetere la procedura di attivazione. Conservati immagini, riferimenti e contenuti
specifici; il manuale di confronto rimane invariato. Verificati 307 riferimenti locali,
91 identificatori e 92 approfondimenti, oltre all'indice. Ricevuta e schermate aggiornate
nel percorso diagnostico esistente.

Ultime correzioni concordate: «Indice del manuale» è un titolo fisso, sempre visibile
anche su telefono; restano apribili solo i sottoargomenti. Eliminata la frase sulla
futura disponibilità nello Store da manuale, anteprima e pagina Novità italiani.
Il confronto conserva la propria impaginazione; queste correzioni esplicitamente
richieste e gli asset condivisi sono aggiornati anche nella versione di confronto.

I pannelli Programma, Manuale, Messaggio (due destinazioni) e REC includono ora la
barra dei pulsanti superiore, con la selezione reale visibile. Sostituiti i cinque PNG
esistenti senza aggiungere copie. Nella panoramica del timer i numeri 3 e 4 sono sopra
le cornici: cambiano solo i 264 pixel prima attraversati dal bordo. Le immagini delle
Novità storiche e delle altre lingue restano identiche.

Verifica finale: 307 riferimenti locali validi, 54 casi automatici pertinenti passati
(6 casi delle sentinelle e 48 del generatore), gruppo offscreen completato in 10,82 secondi
e profilo pulito. Il controllo tipi del vecchio generatore segnala gli stessi 117 errori
prima e dopo la modifica; nessun errore in `feature_capture.py`. Non è una verifica
completa dell'app o del pacchetto. Ricevuta aggiornata in `revisione-lettura-manuale.json`.


## 14. Manuale approvato, navigazione e stile comune italiano

- L’utente ha confermato l’adozione della nuova lettura guidata. `it/manual.html` contiene ora questa versione, con tutti i 23 capitoli, 92 approfondimenti, immagini, riferimenti numerati e sfocature già concordati.
- `it/manuale-anteprima.html` e `it/prova-timer.html` reindirizzano al manuale principale, mantenendo query e capitolo. La versione precedente resta consultabile in `it/manuale-confronto.html`, esclusa dall’indicizzazione.
- Barra comune: Home, Manuale, Novità, FAQ, Contatti, selettore della lingua e cambio tema. Privacy resta nel piè di pagina. `css/site-it.css` e `js/site-it.js` sono caricati solo dalle sei pagine italiane aggiornate.
- Fino a 980 pixel i collegamenti alle pagine sono nel pannello «Menu»; nel manuale il pulsante separato «Indice» apre i capitoli a sinistra. Nessuna apertura al passaggio del mouse, nessuna chiusura automatica dei capitoli vicini. Focus da tastiera contenuto nel pannello, chiusura con Escape e ripristino della navigazione al ridimensionamento.
- Home, Novità, FAQ, Contatti e Privacy riprendono fasce blu, sfumatura discreta, schede semplici e spaziature del manuale. Le immagini storiche delle Novità e i file delle altre lingue non cambiano. Il feed `it/communications.html` resta invariato.
- Nessuna pubblicazione online, traduzione o modifica al codice di cattura dell’app in questo passaggio. I file modificati appartengono al repository del sito; le ricevute restano nella diagnostica già indicizzata dell’app.
- Verifica: 723 riferimenti locali validi, 84 ancoraggi precedenti conservati, immagini del manuale identiche a quelle della versione approvata. Verifiche browser su sei pagine a 320, 390, 839 e 1440 pixel senza overflow orizzontale; controllati menu, tastiera, collegamenti, tema chiaro/scuro e ridimensionamento.
