# Manuale JW Time

Questo repository contiene il sito statico multilingue di JW Time. Home, Novità e manuale includono l’anteprima di **JW Time 4.5.5** in undici lingue. La versione annunciata resta la **4.5.4**.

La fonte editoriale è `it/`: le traduzioni mantengono contenuti, struttura, collegamenti, immagini numerate e sfocature dell’italiano approvato. `it/manuale-confronto.html` resta disponibile per il confronto; non è una pagina da tradurre.

Lo stile e la navigazione sono condivisi: `css/site-it.css`, `css/manuale-guida.css`, `js/site-it.js` e `js/manuale-guida.js`. I nomi storici dei file non limitano lo stile all’italiano.

Per controllare il sito in locale e prima della pubblicazione:

```powershell
python -X utf8 scripts/audit_site_release.py
```

Il controllo verifica le sei pagine pubbliche per lingua, le risorse locali, le ancore e i selettori. Confronta la nota della versione annunciata fra Home, Novità e banner e verifica i reindirizzamenti del banner con e senza JavaScript. Per l’anteprima controlla i collegamenti al manuale, le tre note e le dimensioni delle figure del menu Versioni e del ripristino di Cloudflare in ogni lingua. La revisione semantica delle traduzioni avviene nel repository dell’app con `tools/add_language.py --certify --surface website --language all`.

`communications.html` fornisce all’app il testo del banner nelle undici lingue. Annuncia la **4.5.4** con l’identificativo `release-4.5.4-2026-12`. Dopo la conferma di disponibilità della 4.5.5 nello Store, promuovi il riquadro di Home e l’articolo 4.5.5, aggiorna banner, reindirizzamenti e controllo del sito, quindi genera i cataloghi fino alla nuova versione.

I cataloghi in `packs/<lingua>/release-notes-v1.json` alimentano la finestra Novità delle app compatibili. Si generano dalle note incluse nell’app. Dalla radice del repository dell’app, con `website` al suo interno, esegui:

```powershell
.\.venv-pyside6\Scripts\python.exe scripts/export_release_notes.py --through 4.5.4
.\.venv-pyside6\Scripts\python.exe scripts/export_release_notes.py --through 4.5.4 --check
```

Aggiorna il limite quando la nuova versione è disponibile e tutte le pagine di annuncio sono pronte. Il controllo del sito rifiuta i cataloghi con versioni successive all’annuncio.

Il task **Prova novità online** della copia per PC usa il file italiano
`anteprime/novita/it/release-notes-v1.json`. Per simulare una versione futura,
scrivi la voce di esempio in questo file. A prova conclusa puoi sostituirlo con
il catalogo ufficiale italiano. La cartella è riutilizzabile per la prova successiva.

Le immagini storiche delle Novità si conservano. Le catture correnti e le ricette sono documentate in [SCREENSHOT_GUIDE_IT.md](SCREENSHOT_GUIDE_IT.md). Il codice che avvia e cattura l’app resta nel repository dell’app; HTML, CSS, JavaScript, immagini e manifest del sito restano qui.

## Traduzioni e aggiunte future

Il flusso completo è nel repository app, `Documenti/APPROCCIO_TRADUZIONE_AI.md`, sezione
«Aggiornamenti del sito e correzioni dell'app». Si applica anche a piccoli aggiornamenti:

- partire dall'italiano approvato e spiegare lo stesso concetto in una lingua naturale;
- verificare la terminologia JW su JWPUB/WOL/jw.org e il significato dei comandi nel
  codice dell'app; correggere un'etichetta errata nell'app prima di allineare il sito;
- leggere interi paragrafi con link e grassetti, controllando gli spazi ai confini HTML,
  la grammatica, il registro e la corrispondenza dei nomi con i pulsanti;
- far revisionare il delta in un contesto indipendente e aggiornare glossario e ricevute
  dopo una vera revisione, senza approvare soltanto nuovi hash;
- rigenerare le immagini correnti interessate e verificarle nella pagina, mantenendo
  riferimenti numerati e sfocature; conservare le immagini storiche delle Novità;
- dichiarare separatamente copertura strutturale, revisione linguistica, coerenza con
  l'app e verifica visiva, con gli eventuali limiti. Nessun conteggio o gate automatico
  certifica da solo la qualità linguistica finale.
