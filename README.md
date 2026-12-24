# Manuale JW Time

Questo repository contiene il sito statico multilingue di JW Time. Home, Novità, manuale e banner annunciano **JW Time 4.5.8** in undici lingue.

La fonte editoriale è `it/`: le traduzioni mantengono contenuti, struttura, collegamenti, immagini numerate e sfocature dell’italiano approvato. `it/manuale-confronto.html` resta disponibile per il confronto; non è una pagina da tradurre.

Lo stile e la navigazione sono condivisi: `css/site-it.css`, `css/manuale-guida.css`, `js/site-it.js` e `js/manuale-guida.js`. I nomi storici dei file non limitano lo stile all’italiano.

Per controllare il sito in locale e prima della pubblicazione:

```powershell
python -X utf8 scripts/audit_site_release.py
```

Il controllo verifica le sei pagine pubbliche per lingua, le risorse locali, le ancore e i selettori. Confronta il titolo dell’annuncio fra Home e banner e le tre novità con il catalogo ufficiale. Verifica anche la voce sullo Schermo Pubblico in Home e nel manuale. Controlla i reindirizzamenti con e senza JavaScript, i collegamenti alle istruzioni sulle registrazioni e sul monitor scollegato, l’esempio dei WAV in pausa, le note precedenti sugli aggiornamenti e sulla scrittura dell’anno e le due schermate del menu Versioni e del ripristino di Cloudflare per ogni lingua. La revisione semantica delle traduzioni avviene nel repository dell’app.

`communications.html` fornisce gli avvisi nella lingua del lettore e mantiene il titolo breve per le versioni già distribuite dell’app. Il commento finale `<!-- jwtime-communications-complete -->` indica che la pagina è arrivata per intero. L’identificativo della **4.5.8** è `release-4.5.8-2026-12`.

Da JW Time 4.5.6, `packs/published-release-v1.json` indica la versione pubblicata per tutte le lingue. Lo script di esportazione la ricava dagli annunci concordi delle undici lingue. Le anteprime hanno un percorso dedicato.

I cataloghi in `packs/<lingua>/release-notes-v1.json` alimentano la finestra Novità delle app compatibili. Dalla 4.5.7, eventuali correzioni alle note della versione installata saranno visibili anche nell’app. Conserva l’ordine delle sezioni e dei gruppi e verifica che non manchino voci. A ogni uscita segui la sezione **Promemoria per ogni nuova versione** della guida `Documenti/GUIDA_MSIX_E_COLLAUDO.md` nel repository dell’app. Lì trovi i comandi per generare il file comune e gli 11 cataloghi dalle note dell’app e per verificarli prima di pubblicare. L’annuncio pubblico segue la disponibilità effettiva della versione sullo Store.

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
