# Immagini del manuale italiano

## Riepilogo WAV nelle Registrazioni dalla 4.5.8

Per riprodurre la schermata dalla radice dell’app usa un profilo di prova
isolato, la piattaforma Qt `offscreen`, `QT_SCREEN_SCALE_FACTORS=1.5`
e Python di `.venv-pyside6`. Usa un nuovo identificativo di prova
`JW_TIME_TEST_RUN_ID` per l’area temporanea di `scripts.test_workspace`.
Il codice seguente mostra il pannello effettivo con un solo elemento
dimostrativo. Non occorre creare né aprire alcun file audio.

```python
from pathlib import Path
import json
from PySide6.QtCore import QRect, QPoint, QCoreApplication, QEvent, QLocale, QTranslator
from PySide6.QtWidgets import QApplication
from scripts.test_workspace import run_path
from tests.test_paused_recordings import _Window, _form
from ui.widgets.paused_recordings import PausedWav, RecoveryAttempts, WavRetention
from utils.screenshot_runtime import load_runtime_fonts

app = QApplication([])
assert app.platformName() == "offscreen"
app.setStyle("Fusion")
load_runtime_fonts(app, screenshot_mode=True)
for lang in json.loads(Path("resources/release_notes/current.json").read_bytes())["notes"]:
    tr = QTranslator()
    assert tr.load(str(Path("translations") / (lang + ".qm")))
    app.installTranslator(tr)
    QLocale.setDefault(QLocale(lang))
    root = run_path("wav-sample", lang)
    window = _Window(root)
    form, panel = _form(window)
    model = panel.model
    name = "02 - 2026-12-16_20-20-00.wav"
    attempt = RecoveryAttempts(root / "demo", b"sample")
    size = 180 * 1024**2
    model.items = (PausedWav(attempt, name, str(root / name), retention=WavRetention(attempt, size)),)
    model.wav_usage = ((size, False),)
    model.changed.emit()
    from theme.utils import color
    window.setStyleSheet('QWidget#capture { background: '+color('background_main')+'; }')
    window.setObjectName('capture')
    form.resize(744, 820)
    window.resize(744, 820)
    window.show()
    app.processEvents()
    panel.setFixedWidth(690)
    panel.setFixedHeight(panel.sizeHint().height() + 6)
    app.processEvents()
    assert panel.isVisible() and panel.summary.isVisible() and "180" in panel.summary.text()
    assert all(button.isVisible() and button.width() >= button.sizeHint().width() for button in panel.buttons)
    assert panel.files.width() > panel.files.fontMetrics().horizontalAdvance(name) + 35
    area = QRect(panel.mapTo(window, QPoint()), panel.size()).adjusted(-6,-4,8,4)
    assert window.rect().contains(area)
    pic = window.grab(area)
    assert pic.toImage().pixelColor(1,1).alpha()==255
    dest = run_path("recording",lang,"registrazioni-wav-v4-5-8.png")
    dest.parent.mkdir(parents=True,exist_ok=True)
    assert pic.save(str(dest))
    print(lang,pic.width(),pic.height(),panel.summary.text(),flush=True)
    window.close()
    window.deleteLater()
    QCoreApplication.sendPostedEvents(None,QEvent.Type.DeferredDelete)
    app.removeTranslator(tr)
```

Controlla il selettore arancione, il riepilogo dello spazio occupato e i
tre comandi. Copia il PNG di ciascuna lingua da `recording/<lingua>/` a
`website/images/manual/<lingua>/`. Verifica il risultato nel paragrafo
`#registrazioni-in-attesa`, anche su uno schermo stretto.

## Stato degli aggiornamenti nella 4.5.8 e scrittura dell’anno dalla 4.5.7

Per la scheda Generale usa la ricetta `settings_general` del gruppo `settings`
di `tools.website_screenshots.approved_recipes`. Prepara una copia del manifest
nel percorso della prova e inserisci questa cattura in `captures`. Mantieni
la finestra di 744 × 725 e la scala 1,5. Usa la stessa configurazione fuori
schermo e gli stessi parametri di isolamento descritti per Cloudflare.

Simula una verifica riuscita sulla versione installata. Per ogni lingua usa
la traduzione di `JW Time {version} · Sei aggiornato` del contesto
`WhatsNewDialog` in `translations/<lingua>.ts`, sostituendo `{version}` con
`4.5.8`. Imposta `communication_text_by_lang` con questi testi e
`communication_text` con quello italiano. Nel tema scuro usa
`communication_bg` pari a `#2ea85c` e `communication_text_color` pari a `#000000`.

La 4.5.8 aggiorna solo la cattura Generale in queste due schede.
Per riprodurre anche la schermata della scrittura dell’anno della 4.5.7,
aggiungi alla copia la cattura `settings_screen` del gruppo
`settings-extra` con `prepared_yeartext_year` impostato a 2027 per simulare
una copia già salvata. Il manifest delle prove visive rimane invariato.

Verifica nel rapporto la lingua e i testi della barra e della riga accanto
all’interruttore della scrittura. Usa i due PNG da 1116 × 1088 collegati
dal manuale in ciascuna lingua. Conserva le immagini storiche delle Novità.

## Menu Versioni e ripristino di Cloudflare nella 4.5.5

Le due ricette acquisiscono i widget reali su un profilo isolato con versioni dimostrative. Eseguire i comandi dalla radice del repository dell’app. Il parametro della piattaforma Qt usa il percorso relativo della configurazione del monitor virtuale.

```powershell
$py = '.\.venv-pyside6\Scripts\python.exe'
$env:QT_QPA_PLATFORM = 'offscreen:configfile=website/screenshot-fixtures/v4.5/cloudflare-offscreen-screen.json'
$env:QT_SCREEN_SCALE_FACTORS = '1.5'
foreach ($group in 'cloudflare-versions', 'cloudflare-restore') {
    $env:JW_TIME_TEST_RUN_ID = [guid]::NewGuid().ToString('N').Substring(0, 16)
    $run = & $py -B scripts/test_workspace.py run
    $manifest = & $py -B -m tools.website_screenshots.approved_recipes $group
    & $py -B scripts/run_website_screenshots.py --version v4.5 --manifest $manifest --languages all --no-user-data --no-seed-cache --text-audit --output-root (Join-Path $run 'output') --report-root (Join-Path $run 'reports')
}
```

Controllare le due versioni mostrate, la leggibilità dei comandi e il rapporto per ogni lingua. Copiare le nuove immagini in `images/manual/<lingua>/` e aggiornare dimensioni e collegamenti del dettaglio Cloudflare nel manuale.

## Storico resoconti, ricerca immagini e rimandi della versione 4.5.3

Queste quattro figure usano i widget reali dell'app PySide6, il profilo dimostrativo
isolato e la ricetta `screenshot-fixtures/v4.5/manifest.json`. Eseguire dalla radice
del repository dell'app. Il primo comando di cattura produce i PNG nella cartella
esterna del run per il confronto visivo.

```powershell
$py = '.\.venv-pyside6\Scripts\python.exe'
$env:JW_TIME_TEST_RUN_ID = [guid]::NewGuid().ToString('N').Substring(0, 16)
$env:QT_SCREEN_SCALE_FACTORS = '1.5'
$env:QT_FONT_DPI = '96'
$env:PYTHONUTF8 = '1'
$run = & $py -B scripts/test_workspace.py run
$ids = 'feature_report,feature_report_history,feature_publication_search,feature_article_reference'
& $py -B scripts/run_website_screenshots.py --version v4.5 --languages all --captures $ids --offscreen --no-user-data --no-seed-cache --text-audit --output-root (Join-Path $run 'output') --report-root (Join-Path $run 'reports')
```

Il primo elemento dello storico è il resoconto concluso illustrato nel dettaglio.
Gli altri due esempi mostrano gli stati parziale e interrotto. Nella figura del
selettore la ricerca superiore trova il titolo della rivista e il campo inferiore
filtra due didascalie della pubblicazione aperta. Il riquadro di Media usa una
domanda dimostrativa, il titolo dell'articolo, il contatore delle immagini e la
nota relativa alle immagini dell'intero articolo. Titolo e didascalie sono
quelli delle undici edizioni dell'articolo WOL 102017165. Il manifest riporta
l'indirizzo di ogni edizione. La miniatura è il derivato già sfocato
`media-previews/emergency.png`, controllato con SHA-256 prima della cattura.

Verificare il rapporto di ciascuna lingua, i tre stati dello storico, i quattro
comandi del dettaglio, il risultato della ricerca e il riquadro espanso del
rimando. Dopo il confronto visivo copiare i quattro PNG in
`images/manual/<lingua>/`. **Per l'italiano** installare il nuovo dettaglio
`resoconto-pannello-v4-5.png` con il nome `resoconto-pannello-v4-5-r20261205.png`.
Il confronto storico italiano legge ancora il vecchio nome. Per le altre dieci
lingue installare il dettaglio con il nome prodotto dalla ricetta. Aggiornare
gli attributi HTML alle dimensioni riportate per la lingua.

```powershell
Copy-Item -LiteralPath (Join-Path $run 'output/it/resoconto-pannello-v4-5.png') -Destination 'website/images/manual/it/resoconto-pannello-v4-5-r20261205.png'
```

## Ricostruzione delle immagini approvate 4.5.0

Il generatore Store legge le schermate correnti in `images/manual/` e le sorgenti
specifiche in `screenshot-fixtures/v4.5/store/<lingua>/`. Per riprodurre le tavole
partendo dai due repository Git, dalla cartella dell'app eseguire:

```powershell
.\.venv-pyside6\Scripts\python.exe -B tools/create_store_page_preview.py --language all --pages 2,3,4,5,7,9,10
.\.venv-pyside6\Scripts\python.exe -B tools/create_store_page_preview.py --language de,hu,pl --pages 8
```

Il comando scrive in `img` e verifica prima tutte le sorgenti. La pagina 2 usa cinque righe e
un dettaglio Musica separato. Le pagine 7 e 10 separano Impostazioni, REC e OBS.
Le sorgenti Store sono catture dei widget reali, senza i numeri del manuale.

Per rifare una cattura PySide6 a partire dalla fixture versionata, usare un run
esterno del progetto. Ad esempio, il gruppo `media-compact` ricostruisce le
panoramiche Store e il gruppo `music-inset` produce i relativi dettagli Musica.

```powershell
$py = '.\.venv-pyside6\Scripts\python.exe'
$env:JW_TIME_TEST_RUN_ID = [guid]::NewGuid().ToString('N').Substring(0, 16)
$env:QT_SCREEN_SCALE_FACTORS = '1.5'
$env:QT_FONT_DPI = '96'
$env:PYTHONUTF8 = '1'
$run = & $py -B scripts/test_workspace.py run
& $py -B -m tools.website_screenshots.approved_recipes media-compact
& $py -B scripts/run_website_screenshots.py --version v4.5 --manifest (Join-Path $run 'media-compact.json') --languages all --offscreen --no-user-data --no-seed-cache --text-audit --output-root (Join-Path $run 'media-compact') --report-root (Join-Path $run 'reports/media-compact')
```

Il gruppo `special-events` riproduce i sei pannelli della sezione 11.2. Usa gli stessi comandi
con `special-events` al posto di `media-compact`. Sono finestre dell’app con esempi
fissi e un profilo isolato. I PNG definitivi vanno in `images/manual/<lingua>/`.

Sostituire `media-compact` con `music-inset`, `media-full`, `settings`,
`settings-extra`, `settings-wide`, `editor-details` o `strips` per gli altri
gruppi. `settings-manual-de` acquisisce le schede correnti del manuale tedesco
con la barra laterale aggiornata, a 744 × 725 logici (OBS 744 × 920). Il gruppo
`media-full` produce panoramica numerata e dettaglio Musica per il manuale.
Gli altri gruppi mantengono le geometrie e il DPR verificati nel lotto. La
sfocatura Media usa una sorgente storica e tre miniature dei contenuti esatti,
tutte verificate per hash. Provenienza e preparazione sono in
[`media-previews/README.md`](screenshot-fixtures/v4.5/media-previews/README.md).
Per riprodurre il ritaglio Trasformazioni TL dalla schermata completa verificata,
eseguire `python -m tools.website_screenshots.approved_recipes --crop-tagalog-transform`.

Dopo il confronto visivo, per aggiungere o rigenerare le sorgenti Store di una
lingua copiare in `screenshot-fixtures/v4.5/store/<lingua>/` i PNG
`media-window-store-v4-5.png` da `media-compact`,
`media-window-musica-store-v4-5.png` da `music-inset` e
`impostazioni-obs-store-v4-5.png` da `store-settings`.

Per uniformare la scala allo Store usare `store-editor` per la pagina 3,
`store-wizard` per il primo avvio della pagina 9 e `store-settings` per le
finestre delle pagine 5, 9 e 10. Questi gruppi fissano la geometria logica
e verificano il DPR 1,5 durante la cattura. Per DE, FR, HU e PL installare
l'editor completo nel percorso corrente `images/manual/<lingua>/`. Per JA e TL
usare il nome `personalizzazione_schermo_contatempo_base-v4-5.png` e mantenere
il raster `-v4.png` usato dalle ricette dei ritagli. Il generatore Store usa
le stesse immagini complete del manuale. Installare il wizard dedicato
`primo-avvio-guidato-v4-5.png` sotto `screenshot-fixtures/v4.5/store/<lingua>/`
per DE, HU, JA e PL. Il wizard del manuale ha un asset separato.
Le tavole DE usano anche le catture correnti delle Impostazioni del manuale.
Confrontare sulla tavola i controlli, perché due PNG delle stesse dimensioni
possono mostrare font e spaziature di grandezza diversa.
Il comando Store e il wizard lingue controllano queste sorgenti prima di
generare le tavole. `settings_recording` e `settings_zoom` forniscono eventuali
varianti dedicate nello stesso percorso quando il raster del manuale è diverso
da quello approvato per lo Store.

Per Monitor Web usare `python -m tools.website_screenshots.capture_approved_web
<node.exe> <lingue>` nello stesso run, con Playwright disponibile in `NODE_PATH`
ed Edge installato. Il programma apre il server dimostrativo su loopback,
cattura in Edge headless e chiude il proprio server. Per il lotto aggiornato
si usano soltanto Controllo, Presentatore e Assegnazione. La ricetta genera
anche un PDF dimostrativo di tre pagine nell'area del run e verifica che
l'anteprima restituita dall'endpoint sia la prima. Il video usa la stessa
miniatura e durata della finestra Media. Prima di sostituire un PNG,
confrontare il risultato e controllare le dimensioni e i riferimenti.

### Dettagli del manuale rivisti dopo il lotto principale

Nello stesso run esterno, con DPR 1,5, DPI logici 96 e i dati offline, generare
le ricette e i ritagli verificati con questi comandi:

```powershell
& $py -B -m tools.website_screenshots.manual_residuals manifests
& $py -B -m tools.website_screenshots.manual_residuals crops
& $py -B scripts/run_website_screenshots.py --version v4.5 --manifest (Join-Path $run 'manual-residuals.json') --languages de,fr,hu,ja,pl --offscreen --no-user-data --no-seed-cache --text-audit --output-root (Join-Path $run 'manual-residuals') --report-root (Join-Path $run 'reports/manual-residuals')
& $py -B scripts/run_website_screenshots.py --version v4.5 --manifest (Join-Path $run 'manual-editor-details.json') --languages fr,hu,ja,pl --offscreen --no-user-data --no-seed-cache --text-audit --output-root (Join-Path $run 'manual-editor-details') --report-root (Join-Path $run 'reports/manual-editor-details')
```

Usare le catture del primo avvio e della barra settimanale in DE, HU, JA e PL,
lo sblocco in DE, FR, HU, JA e PL, e i due pannelli Messaggio in DE, HU e PL.
Il manuale usa `primo-avvio-guidato-manuale-v4-5.png`. La tavola 9 usa il file
`primo-avvio-guidato-v4-5.png`. Il gruppo `manual-editor-details` ricava la
figura Layout dal riquadro Livelli e dai suoi quattro pulsanti.

`manual-crops` contiene i ritagli Layout per EN, ES, PT_BR e TL, i dettagli
Trasformazioni per JA e NL e il recupero delle impostazioni per DE, FR, HU, JA
e PL. Per il recupero serve la cronologia Git del sito al commit indicato nella
ricetta. Il ritaglio conserva per intero la modale e i pixel del QR dimostrativo.
Per ogni sostituzione aggiornare le dimensioni del PNG dichiarate nel manuale
corrente e verificare anche il collegamento di ingrandimento.

## Capitolo timer 4.5.0

Ricetta corrente: `screenshot-fixtures/v4.5/manifest.json`, versionata insieme al sito. Produce diciannove immagini in `images/manual/it/`, con suffisso `-v4-5`. Il codice di acquisizione è nel repository dell’app: `scripts/run_website_screenshots.py`, `tools/website_screenshots/runner.py` e `tools/website_screenshots/timer_capture.py`.

Dalla cartella dell’app, con PySide6:

```powershell
$env:JW_TIME_TEST_RUN_ID = [guid]::NewGuid().ToString("N").Substring(0, 16)
$timerReports = & .\.venv-pyside6\Scripts\python.exe -B -c "from scripts.test_workspace import run_path; print(run_path('reports', 'website-timer'))"
$timerManifest = Get-Content website/screenshot-fixtures/v4.5/manifest.json -Raw | ConvertFrom-Json
$timerIds = ($timerManifest.captures | Where-Object { $_.id -like 'timer_*' } | ForEach-Object { $_.id }) -join ','
$env:QT_SCREEN_SCALE_FACTORS = '1'
.\.venv-pyside6\Scripts\python.exe -B scripts/run_website_screenshots.py --version v4.5 --languages it --captures $timerIds --no-user-data --offscreen --text-audit --report-root $timerReports
```

Per i simboli del pulsante Successiva, la cattura offscreen carica MS UI Gothic come fallback di Lucida Console: è il font verificato con il renderer nativo Windows. Noto Sans JP produceva frecce errate, circa due volte più alte. Testo, stile, dimensioni e stati dei pulsanti provengono dai controllori reali dell’app; la pausa automatica si imposta nel profilo isolato. Non forzare le icone né la visibilità dei pulsanti.

La finestra completa viene acquisita a **680 × 760 pixel**, ridimensionando il widget reale prima della cattura. La larghezza compatta segue il riferimento fornito dall’utente; l’altezza include la barra Novità e mantiene visibile l’intera scaletta. La barra conserva la sua altezza normale. Non comprimere orizzontalmente un’immagine già acquisita. Ritagli, cornici, numeri e sfocature sono riferiti a queste dimensioni; per le altre viste usare le misure specifiche del manifest.

La cattura usa i widget e i pittori reali dell’app, un profilo isolato e dati dimostrativi. Non legge il profilo personale, non scarica contenuti e non occupa il desktop. I tempi sono fissati: nella stessa parte di 10 minuti, 6:45 rimanenti corrispondono a 3:15 trascorsi. Le proiezioni Fine sono coerenti con il tempo residuo delle righe. Il badge Pausa mostra 1:15.

| Cattura | Contenuto |
| --- | --- |
| `timer_overview` | Finestra completa, scaletta, scheda attiva e colonna Fine |
| `timer_overview_annotated` | Otto aree numerate sulla panoramica, con i colori già usati dal manuale |
| `timer_area_1_header` … `timer_area_8_modes` | Otto dettagli: area nitida con bordo colorato, contesto sfocato e attenuato |
| `timer_controls` | Comandi inferiori con pausa manuale, acquisiti dai widget reali |
| `timer_controls_auto` | Stop e Successiva con pausa automatica; deriva da `timer_overview` |
| `timer_countdown`, `timer_countup` | Confronto decrescente / crescente |
| `timer_appearance` | Pannello reale Aspetto della tabella |
| `timer_pause` | Scheda della parte in pausa |
| `timer_menu` | Menu reale della riga, composto con la cattura della finestra |
| `timer_pinned` | Scheda fissa durante lo scorrimento |
| `timer_compact` | Vista ridotta con parte successiva |

Per rigenerare solo alcune immagini, aggiungere ad esempio `--captures timer_overview,timer_overview_annotated,timer_controls_auto`. I ritagli e le dimensioni sono nel manifest. Non modificare i PNG a mano: aggiornare la ricetta, rigenerare e verificare visivamente. Le schermate sono illustrate nel manuale con didascalie e collegamenti alla versione a dimensione intera.

Nella panoramica annotata disegnare prima tutte le otto cornici e poi gli otto
marcatori numerati. In questo modo il bordo della barra Novità non attraversa
i numeri 3 e 4. Posizioni, dimensioni e colori restano quelli della ricetta.

## Ricetta storica italiana di ottobre e Schermo Pubblico

Le cinque immagini `media-window-annotata-v4-5.png`, `media-window-musica-v4-5.png`,
`schermo-pubblico-scrittura-logo-v4-5.png`, `schermo-pubblico-countdown-scrittura-v4-5.png`
e `messaggio-pubblico-parziale-v4-5.png`
si rigenerano dalla cartella dell'app con:

```powershell
.\.venv-pyside6\Scripts\python.exe -B website/screenshot-fixtures/v4.5/prepare-media-assets.py
```

La finestra Media di questa ricetta proviene dalla schermata reale fornita dall'utente, relativa al 19–25 ottobre 2026. Il manuale italiano corrente usa invece la panoramica di maggio descritta sopra. Il confronto italiano conserva la schermata di ottobre.
La ricetta conserva solo il sorgente con le sei anteprime già sfocate, quindi applica i quattro riferimenti
numerati con gli stessi colori del manuale e ritaglia il pannello musica. Per reimportare l'originale,
passare il suo percorso come unico argomento: l'hash deve corrispondere a quello registrato nella ricetta.
L'originale non sfocato non viene copiato nel sito. Titoli, comandi e geometria restano quelli della cattura.

Le tre immagini dello Schermo Pubblico, compreso il messaggio di benvenuto, derivano dagli asset al commit sito
`62fbd848e3212d61189638abc5740284314e08da`. Cambia soltanto il testo del segnaposto da `JW` a `LOGO`.
Il quadratino conserva posizione `(846, 406)`, dimensioni **84 × 84 pixel**, bordo e colore;
tutti i pixel esterni restano identici. La ricetta modifica esclusivamente le immagini del manuale italiano,
non il logo dell'app o gli asset delle altre lingue e delle Novità storiche.

## Pulizia e immagini storiche

Quando una nuova immagine sostituisce una precedente, aggiornare tutti i lettori interessati ed eliminare il vecchio file se non è più usato. Controllare i percorsi risolti delle pagine in tutte le lingue, gli script di generazione e le dipendenze indirette. Non creare cartelle di copie obsolete.

Le immagini delle vecchie Novità sono storiche e devono restare identiche, anche se sono condivise con altre pagine. In italiano sono `schermata-principale-v4-news.png` e `media-window-v4-1-real.png`. Per documentare una nuova versione usare file distinti.

La vecchia ricetta locale `v4` resta necessaria per le parti del manuale e le lingue ancora da aggiornare. Non rigenerare in blocco gli asset italiani da quella ricetta: ricreerebbe immagini del timer già ritirate. Le sue vecchie gallerie di lavoro non sono pagine pubblicate del sito.

Per gli altri capitoli mantenere le immagini attuali fino alla loro revisione. Dopo l’approvazione italiana, estendere la nuova ricetta alle altre lingue e verificare testi e impaginazione. Nessuna traduzione del sito è autorizzata da una semplice rigenerazione italiana.

I rapporti temporanei rimangono nell’area esterna gestita dal progetto. Dopo una cattura riuscita il runner pulisce il profilo isolato; conservare solo la prova utile e rimuovere gli altri temporanei propri con i controlli di proprietà previsti dal repository.


## Altri capitoli italiani 4.5.0

La stessa ricetta contiene ora anche Impostazioni, wizard, pannelli Programma/Messaggio/REC,
OBS, ordine dei media del Presentatore, registrazioni in attesa, resoconto e selettore lingue.
Il codice è `tools/website_screenshots/feature_capture.py`. I widget sono quelli reali:
solo dati e servizi collegati sono dimostrativi. Nessuna modifica ai controlli dell'app.

Per questi gruppi usare `QT_SCREEN_SCALE_FACTORS=1.5`: è il fattore verificato nel rapporto
(devicePixelRatio 1.5). `QT_SCALE_FACTOR` viene invece sovrascritto dall'avvio dell'app.
Le dimensioni del manifest sono fisiche; le Impostazioni sono 1116 × 1088, OBS 1116 × 1290.
La barra Novità usa il contenuto corrente 4.5.0 e il blu del prodotto; OBS compare nella barra laterale.
Non cambiare il fattore delle diciannove catture timer già approvate.

Selezionare esplicitamente gli ID con `--captures`. I ritagli `settings_protection_crop` e
`settings_connections_remote_highlight` richiedono nella stessa esecuzione rispettivamente
`settings_general` e `settings_connections`. I pannelli inferiori vengono ritagliati dalla cattura
completa della finestra reale, così il testo non viene reso su uno sfondo trasparente.
Il catalogo lingue del profilo offline mostra ricerca, preferiti e recenti; non simula 400 download.

Le cinque catture `main_program_panel`, `main_manual_program_panel`, `main_message_panel`,
`main_public_message_panel` e `main_rec_panel` usano `include_controls: true`: il ritaglio
comprende anche la barra reale Media / Programma / Messaggio / REC e il pulsante selezionato.
L'immagine risultante misura 990 × 146 pixel. Il pannello conserva la propria geometria;
si aggiungono i 58 pixel di contesto superiore. Nei manuali aggiornare anche le dimensioni
HTML, se presenti, e la revisione dell'URL immagine per evitare anteprime rimaste in cache.

Le catture della modalità Manuale devono creare la tabella reale (`manual_create_table: true`),
anche quando il ritaglio mostra solo il pannello: altrimenti la chiusura tenta di salvare
una bozza con il gestore della tabella precedente. Durante la preparazione della finestra
il generatore cede il controllo a qasync senza chiamate annidate a `processEvents()`.
La verifica del gruppo di sei catture, incluso il popup di salvataggio, termina con exit 0;
i due tentativi precedenti e le cause corrette restano documentati nella ricevuta dell'app.

`feature_browser` richiede il renderer nativo Windows: **non includerlo nei gruppi offscreen**.
Concordare la disponibilità del desktop, usare il profilo isolato senza credenziali personali,
selezionare solo questo ID e omettere `--offscreen`. La ricetta del manuale apre il menu
Puntatore sulla barra di JW Stream. Acquisisce la barra e il menu nelle loro posizioni reali,
con entrambe le opzioni leggibili. Il profilo dimostrativo parte dalla dimensione predefinita.

## Monitor Web e indice

`python -B -m tools.website_screenshots.web_preview` espone solo su `127.0.0.1:8767` il server,
le pagine e gli script reali, con dati dimostrativi isolati. PIN dimostrativo: 2468.
Non collega un'app, OBS, microfoni o profili personali. Le anteprime derivano dal sorgente già sfocato.
Usare il browser per scegliere i ruoli e percorrere richiesta, assegnazione e autorizzazione.
Le viste desktop sono 1100 × 860, Presentatore e condivisione 390 × 844.
Alla fine chiudere il server con Ctrl+C. I QR delle immagini sono dimostrativi: il manuale
specifica di usare i collegamenti della propria app.

Nel capitolo Monitor Web distinguere le due viste del ruolo Controllo:
- `monitor-web-timer-v4-5.png`: selezionare Controllo, accedere con il PIN dimostrativo e
  lasciare attiva la sola scheda Programma, con Stop timer, Pausa e Prossima parte visibili.
  Acquisire il viewport 1100 × 860 senza ritoccare i comandi.
- `monitor-web-controllo-v4-5.png`: vista Programma e media affiancati, usata in apertura
  del capitolo Monitor Web, nella spiegazione dei media al punto 8.3 e nelle Novità 4.5.0. Conservare
  l’anteprima già sfocata. Non ripetere questa immagine anche nel punto 8.2 del timer.

Il manuale italiano approvato è `it/manual.html`, con `js/manuale-guida.js`:
i sottoargomenti si aprono con le frecce, clic/tocco e tastiera, in modo indipendente.
L'indice resta visibile su schermi ampi. Fino a 980 pixel il pulsante «Indice» apre
un pannello laterale gestito da `js/site-it.js`, che si chiude selezionando un argomento,
con «Chiudi», Escape o un clic esterno. «Menu» apre invece le altre pagine del sito.
Senza JavaScript indice e collegamenti restano visibili. La stampa include gli approfondimenti.
Il precedente indice con apertura al passaggio del mouse resta solo nel manuale di confronto
`it/manuale-confronto.html`. Le pagine di prova reindirizzano al manuale approvato.

Verifiche e limiti della sessione sono registrati in
`diagnostica/timer-manuale-it-450-20261023/revisione-sito-italiano.json` nel repository dell'app.
Un'esecuzione ha prodotto i sei PNG dei pannelli/lingue ma è terminata con codice 1: non viene
registrata come cattura riuscita; rapporto e profilo minimo restano disponibili per diagnosi.


## Edizione multilingue 4.5.0

Le lingue EN, ES, DE, NL, FR, PT_BR, HU, PL, TL e JA usano le stesse ricette con `--languages` e stringhe dimostrative esplicite per lingua. Usare `python -X utf8 -B` e `PYTHONUTF8=1` anche nel processo chiamante: l’output ungherese o giapponese non è rappresentabile nella code page Windows 1252.

I 19 asset timer usano scala 1. Le cornici dei valori Fine prevista/Scostamento e Pause sono ricavate dalle metriche del pittore reale, per includere etichette lunghe e AM/PM. Cambiano soltanto cornici, marcatori e zone di sfocatura; i comandi non vengono ricostruiti. La versione italiana approvata conserva la propria ricetta.

Le immagini Impostazioni e Media del lotto approvato usano scala 1,5. Nelle undici lingue il gruppo `media-full` acquisisce la finestra reale per la settimana dimostrativa 18–24 maggio 2026 a 900 × 2310 px. Mostra l’ultimo cantico e il pannello Musica. Il generatore limita la sfocatura alle miniature visibili. I riferimenti 1–4 conservano i colori del manuale. Il segnaposto LOGO mantiene 84 × 84 pixel.

Le didascalie, gli attributi alt e le etichette di ingrandimento indicano la settimana illustrata. I manuali correnti mostrano maggio e il confronto italiano conserva ottobre. La figura italiana separata del pannello Musica illustra la modalità post-adunanza.

I marcatori del timer seguono la geometria reale anche quando le etichette tradotte sono più lunghe: 3 si trova nello spazio tra fine prevista e scostamento, 4 accanto alla cornice delle pause. Il marcatore 2 resta nella colonna del titolo e non copre la durata. Sono modifiche alle annotazioni, non ai controlli dell’app.

Gli ID aggiunti sono `media_overview_450`, `media_music_450`, `public_yeartext_450`, `public_countdown_450` e `public_message_450`. Lo Schermo Pubblico usa le scritture dell’anno già presenti nelle fonti dell’app per ciascuna lingua.

Per il Monitor Web, avviare dal repository dell’app:

```powershell
.\.venv-pyside6\Scripts\python.exe -X utf8 -B -m tools.website_screenshots.web_preview --language en --port 8768 --medium-preview
```

In un secondo terminale, con Node e Playwright disponibili, eseguire `tools/website_screenshots/web_capture.cjs` passando URL locale, cartella immagini della lingua e percorso del rapporto esterno. Il percorso attraversa i controlli reali: accesso Controllo, vista Programma, vista affiancata, richiesta Presentatore e assegnazione, autorizzazione e condivisione QR. Produce cinque immagini; la selezione dei tre contenuti richiede 1100 × 1040 pixel, le altre viste desktop 1100 × 860 e quelle telefoniche 390 × 844. Arrestare il server dimostrativo prima di avviare un’altra lingua, così non restano richieste della precedente cattura.

`feature_browser` resta una cattura nativa separata con desktop concordato. Tutte le altre catture si eseguono fuori schermo. Dopo la rigenerazione aggiornare gli attributi numerici width/height degli HTML alle dimensioni reali, conservando testi alternativi e riferimenti.

La revisione del sito si verifica con `tools/add_language.py --certify --language all --surface website` dal repository dell’app. Richiede ricevute semantiche correnti e trap-test ciechi, oltre ai controlli strutturali; non certifica l’app, il pacchetto MSIX o i testi Store. Le vecchie ricevute del sito vengono ritirate soltanto dopo la revisione completa del nuovo contenuto, preservando in quelle miste le altre superfici.

Gli screenshot sostituiti senza lettori vengono rimossi. Restano le immagini storiche delle Novità e gli asset ancora letti dai generatori Store/sfondi: questi ultimi non vanno eliminati soltanto perché non compaiono nel manuale corrente.

### Controlli dopo una correzione linguistica

Il campo dimostrativo dell'indirizzo Server usa la traduzione del contesto
`SettingsDialog`; si sostituisce solo l'indirizzo con quello dimostrativo. Non inserire
etichette italiane nel generatore. Anche i titoli della musica nel manifest sono testo
da revisionare nella lingua target, indipendentemente dai TS.

I ritagli dei livelli e delle trasformazioni dell'editor includono i widget indicati
da `include_widgets`: il runner estende il ritaglio concordato alle geometrie reali
dei pulsanti e dei quattro campi, tenendo conto della scala. Se un controllo è fuori
dall'immagine completa la cattura fallisce; non si deve accettare un campo tagliato.
Dopo una modifica a questi helper verificare i consumatori interessati nelle altre
lingue, non solo la prima immagine che mostrava il difetto, e aggiornare width/height
negli HTML alle dimensioni effettive.


### Cattura francese del pannello Adunanze (28 ottobre 2026)

Sul desktop nativo corrente il pannello `settings_popup` francese richiede
1116 × 1112 pixel: la guardia rifiuta correttamente la precedente richiesta
1116 × 1088. Non deformare l’immagine. Per riprodurla, creare nel run esterno
una copia del manifest v4.5, selezionare `startup_wizard` e `settings_popup`,
impostare solo per quest’ultimo `size: [1116, 1112]`, poi passare quella copia a
`scripts/run_website_screenshots.py --manifest <copia> --languages fr --no-user-data`.
Il manifest condiviso e le altre lingue restano invariati. Aggiornare le dimensioni
HTML alla cattura effettiva. Le pagine aggiuntive del wizard si ottengono copiando
la voce `startup_wizard` con `wizard_page` da 1 a 4, ID e output distinti.
