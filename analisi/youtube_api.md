# API di YouTube in questo ambiente (Manuel 11/12): piano e stato

Obiettivo: niente più registrazioni dello schermo. Claude legge da solo i dati del canale, fa i controlli a 48 ore e 7 giorni, un report
settimanale (nostri video + competitor + 2-3 correzioni) e ricerche sul pubblico target.

## Cosa serve (lo fa Manuel, una volta)
1. Google Cloud: progetto "Voci Vere", abilitare YouTube Data API v3 e YouTube Analytics API.
2. CHIAVE API (dati pubblici: nostri video e competitor): limitata a YouTube Data API v3. Salvata con il modulo sicuro (request_credential,
   host www.googleapis.com, header X-Goog-Api-Key). Mai in chat.
3. OAUTH in sola lettura (dati di Studio: impressioni, CTR, fidelizzazione, sorgenti, pubblico): schermata consenso Esterna e PUBBLICATA
   (in "Test" il token scade ogni 7 giorni), ID client "App desktop", scope youtube.readonly + yt-analytics.readonly. Il token di rinnovo
   va salvato da Manuel nelle impostazioni dell'ambiente (Claude lo guida, mai in chat).
Rete: www.googleapis.com, youtubeanalytics.googleapis.com e oauth2.googleapis.com rispondono già (verificato 11/12), niente da aggiungere.

## Competitor del report settimanale (Manuel 11/12)
| Canale | Link |
|---|---|
| Progetto Happiness | https://www.youtube.com/channel/UCCDtBHQGboy9eTvNd_KqfTA |
| Human Safari | https://www.youtube.com/@humansafari (da confermare con Manuel) |
| Lati Umani | https://www.youtube.com/channel/UCLCs7ltBhKp0mw99WFJ-pBQ |
| THE PILLOW | https://www.youtube.com/channel/UCLmrzwjR8yDW6ZYS3ILmroQ |
| Pescatori di Questo Mondo (Eddyverso) | https://www.youtube.com/channel/UCJoNgKTpVlT9R06Qk2JvGDw |

## Stato
- 11/12: piano approvato da Manuel; in attesa della chiave API.
