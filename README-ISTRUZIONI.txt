# Analisi partita — aggiornamento automatico Football-Data

Questa cartella contiene una versione del tuo HTML con:
- il motore di analisi originale mantenuto;
- importazione CSV manuale ancora disponibile;
- caricamento automatico dei dati online quando apri l'app;
- pulsante "Aggiorna dati online";
- script programmato che scarica i CSV della stagione corrente da Football-Data;
- aggiornamento schedulato due volte a settimana tramite GitHub Actions.

## Importante
L'automazione **non è ancora attiva** finché questa cartella non viene caricata in un repository GitHub e GitHub Pages non viene abilitato. Il file HTML aperto localmente sul telefono/computer non può eseguire un aggiornamento settimanale in background da solo.

## Pubblicazione (da fare una sola volta)
1. Accedi o crea un account su https://github.com/
2. Crea un nuovo repository, ad esempio `analisi-partite`.
3. Carica nel repository tutti i contenuti di questa cartella mantenendo le cartelle `.github/workflows` e `data`.
4. Apri **Settings → Pages** e scegli **Deploy from a branch**, branch `main`, cartella `/ (root)`, poi salva.
5. Apri **Actions** e verifica che il workflow "Aggiorna dati Football-Data" sia abilitato. Puoi avviarlo una volta con **Run workflow**.
6. Apri il sito GitHub Pages generato: da quel momento l'app scarica `data/football-data.json` all'avvio.

## Frequenza e fonte
Il workflow è programmato il martedì e il venerdì alle 06:17 UTC (07:17 in Italia in inverno; 08:17 in estate). La fonte indica che per uso personale/non commerciale sono ammessi download automatici leggeri, al massimo due volte a settimana. Non aumentare la frequenza.

## Campionati
Lo script tenta di scaricare: E0, E1, E2, E3, EC, I1, SP1, D1, F1, N1, P1 e T1. Se un file non è ancora pubblicato o non è disponibile, lo salta senza bloccare gli altri.

## Nota tecnica
I dati online vengono aggiunti allo storico già presente nell'HTML, usando la stessa chiave di deduplicazione del programma (lega, stagione, data, casa, trasferta). L'importazione manuale rimane come soluzione di emergenza.
