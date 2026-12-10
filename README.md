# Manuale JW Time

Questo repository contiene il sito statico multilingue di JW Time. La documentazione descrive **JW Time 4.5.4** in undici lingue.

La fonte editoriale è `it/`: le traduzioni mantengono contenuti, struttura, collegamenti, immagini numerate e sfocature dell’italiano approvato. `it/manuale-confronto.html` resta disponibile per il confronto; non è una pagina da tradurre.

Lo stile e la navigazione sono condivisi: `css/site-it.css`, `css/manuale-guida.css`, `js/site-it.js` e `js/manuale-guida.js`. I nomi storici dei file non limitano lo stile all’italiano.

Prima di pubblicare:

```powershell
python -X utf8 scripts/audit_site_release.py
```

Il controllo verifica le sei pagine pubbliche per lingua, le risorse locali, le ancore e i selettori. Confronta la nota della 4.5.4 fra Home, Novità e banner e controlla il collegamento al manuale delle registrazioni. Verifica anche il reindirizzamento del banner con e senza JavaScript e gli articoli delle versioni precedenti, comprese le sette note della 4.5.3. La revisione semantica delle traduzioni avviene nel repository dell’app con `tools/add_language.py --certify --surface website --language all`.

`communications.html` fornisce all’app il testo del banner nelle undici lingue. Annuncia la **4.5.4** con l’identificativo `release-4.5.4-2026-12`. I file restano locali fino alla richiesta di pubblicazione del sito, che conferma la disponibilità della nuova versione dell’app.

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
