# Insights e Pianificazione: stato e passaggio di consegne (aggiornato 18/11 sera)

## LEGGI PRIMA QUESTO (riassunto per la chat nuova del 18/11)
Chat: questa è "Insights e Pianificazione" (dal 18/11). Le chat sono 3: Montaggio (anche audio), Copy, Insights e Pianificazione.
Manuel: risposte brevi, una raccomandazione, decisione già presa. Mai il trattino lungo. I messaggi alle altre chat li prepari
e li mandi SOLO quando Manuel dice di mandarli (regola 11/11); di solito li copia lui.

### Decisioni di Manuel ancora valide (dalle più recenti)
- Focus YouTube (17/11). Instagram: stesso materiale quando se ne ricorda, nessuna analisi dedicata.
- Pianificazione leggera (18/11, `regole/pianificazione.md`): niente calendario rigido. Per ogni lungo: NIENTE teaser il giorno
  prima; il giorno del lungo esce il lungo + TRAILER (l'apertura del lungo con la sigla, verticale collegato + orizzontale da
  condividere) + REEL PONTE (stile "spazio Munnar", subito o dopo qualche ora, collegato). Poi 4 reel presi dal lungo nei giorni
  dopo. Extra in mezzo quando ci sono.
- Prassi (17/11): pubblica, dati a 48 ore e 7 giorni, correzioni subito sui lunghi e verticali successivi già montati.
- Stile nuovo: lunghi sul modello Progetto Happiness (`analisi/competitor/progetto_happiness_mumbai.md`): apertura di sole
  immagini forti con musica e nome del posto, sigla con la frase della missione (scelta da Manuel, testo in copioni, vedi git log
  "Copy: frase della sigla"), Manuel in camera con 2-3 numeri entro 1:30, una cosa nuova ogni 1-2 minuti, intervista vera come
  cuore, chiusura in voiceover. Verticali: Manuel in camera, movimento, poche scritte, velocizzati; il fatto del titolo nel primo
  secondo (`regole/formato_reel.md`, note 17/11).
- Titoli e miniature: una cosa concreta da vedere con un numero (regola confermata 17/11 in `regole/copy.md`). Parole forti sì,
  anche paragoni duri (CLAUDE.md, 17/11). Miniature: una delle 3 del test con Manuel al centro e il posto scritto enorme.
- Shorts non portano al lungo (confermato su mercato e arthunkal): servono a farsi conoscere.

### Dove siamo (18/11)
- ARTHUNKAL andato male (48 ore: 214 impressioni, CTR 1,4%, 14 visualizzazioni; `analisi/arthunkal.md`): Montaggio lo sta
  RIFACENDO da zero (lungo + trailer + ponte + 4 reel), piano in `analisi/arthunkal_rifacimento.md`. Manuel lo ripubblica appena
  pronto (forse di sera, per provare un orario nuovo). Vecchi V3/V4 e carosello di arthunkal non escono.
- TÈ (lungo dom 29/11, v10 6:29): ponte = "spazio Munnar" il giorno stesso. Traccia inglese: promemoria di Copy il 22/11.
- COIR (dom 20/12): titolo "CHI C'È DIETRO I NOSTRI TAPPETI...", intro con VO nuovo, 3 miniature (`analisi/coir_script.md`).
- RIASSUNTO (dom 10/1): ricerca fatta (`analisi/riassunto.md`), messaggi pronti in `analisi/messaggi_da_mandare.md`.
- FORTKOCHI / NGO (dom 24/1): v2 7:23 su Drive; revisione con 5 modifiche in `analisi/fortkochi.md`, messaggio per Montaggio
  da mandare dopo arthunkal.
- BILANCIO (dom 7/2): solo punti fermi in `analisi/messaggi_da_mandare.md`.
- Dati mercato: `analisi/mercato.md`. Competitor India: `analisi/riassunto.md`.

### Come leggere i dati di Manuel
Registrazioni dello schermo su Drive "Insights Voci Vere/<n>" (rclone con GDRIVE_RCLONE_TOKEN, root del Drive; il "My Drive"
di Manuel). Ogni registrazione inizia o finisce con lo zoom sulla copertina. Competitor: Drive "Competitor/". Fotogrammi con
ffmpeg, audio con `tools/transcribe_segments.py`. YouTube: le pagine dei singoli video sono bloccate (anti-bot): NON aggirarlo,
si chiede a Manuel di registrare. Ricerca e miniature (i.ytimg.com) funzionano con yt-dlp --flat-playlist.

### Promemoria programmati (spostati sulla chat nuova)
22/11 dati arthunkal (nuovo) e programmare 48 h/7 giorni; 29/11, 20/12, 10/1, 24/1, 7/2 "collega lungo"; 30/11 revisione strumenti.
Dopo l'uscita di ogni lungo: programmare 48 h e 7 giorni.

---
STORICO (sotto, per riferimento)


Da leggere all'avvio di ogni nuova chat Insights, dopo CLAUDE.md e analisi/README.md.

## Cosa è stato fatto (4-8/11, chat Insights session_01HtfbgxeFrmgvhNi9P52eKk)
- COIR: check dello script v3 (`coir_script.md`, approvato da Manuel; "Italia" resta nel VO11 per sua scelta),
  titolo 1 "MADE IN INDIA: chi fa i nostri tappeti" + miniature C1/C2/C3 in Test e confronto; brief di teaser,
  4 reel, 3 set di storie e 2 caroselli per Copy (`coir_verticali.md`).
- MERCATO a 7 giorni, SOLO INSTAGRAM per ora (`mercato.md`, sezione "Analisi a 7 giorni"): i reel li vede quasi
  solo l'India e il Golfo (reel 1 India 66,8% + Golfo ~24%; reel B India 90,3%), uomini 88-95%; voiceover in
  italiano non capito, 4-8 s di media, 0 follower su ~4.000 visualizzazioni. Il teaser è l'unico con Italia (21,7%).
  Reel B (volto coperto dalla cesta) 42,7% di skip contro 25,6% del pescatore: il volto deve essere leggibile.
  Carosello "fatto" (7/11, con musica IG): 24 visualizzazioni, solo follower. Ogni reel prende una spinta in 1-2
  giorni e si ferma.
- DECISIONE CHIUSA 8/11 sera: per ora tutto in italiano anche su IG (era: prova di sottotitoli in inglese sui reel (pubblico indiano) oppure tutto in italiano
  per farsi mostrare agli italiani. Non ha ancora risposto.
- Miniature v3 (`copioni/miniature_v3/BOZZE.md`): arthunkal titolo 2 + A2 (test A2, A3, A1); tè titolo 2 + T1 (test
  T1, T5, T3); coir titolo 1 + C1 (test C1, C2, C3; in C3 la scritta copre il volto). Regola: scritta mai sul viso.
- Carosello mercato: tolto "Scrivilo nei commenti", link vero al lungo nel post YouTube, musica IG strumentale.

## Fatto l'8/11 (chat Insights nuova): MERCATO a 7 giorni COMPLETO (YouTube + Instagram)
Sezione "Analisi a 7 giorni, YOUTUBE" in `mercato.md`. Punti chiave: reel B su YouTube 5.248 visualizzazioni, 60,8%
resta, Italia 97% (su IG India 90%): il pubblico italiano dei verticali è su YouTube Shorts. "Volto leggibile" NON
confermato (stesso primo fotogramma, 60,8% su YT). Shorts non portano al lungo (fermo a 235). Picco del lungo a 3:26
= l'asta; calo a 4:10 su B-roll largo. Consigliato dopo video di mercati in Sri Lanka (spettatori 4-5 min).
Proposta sulla decisione aperta: restare in italiano e dare a IG segnali italiani.

## PROSSIMO PASSO
- Risposte di Manuel 8/11 sera: il reel B aveva il video correlato collegato (gli Shorts non portano al lungo nemmeno
  così); lingua: per ora tutto in italiano anche su IG.
- Arthunkal (lungo dom 15/11): 48 ore il 17/11, 7 giorni il 22/11. Misurare: visualizzazioni del lungo da "Short
  correlati", fidelizzazione nel primo minuto (conferma della regola "promessa entro il primo minuto"), reel su YT vs IG.
- Dati IG del reel 3 mercato (9/11) e stories set 1 quando arrivano.
- Schermate finali aggiunte da Manuel l'8/11 su mercato e arthunkal: misurare i clic a 7 giorni di arthunkal (22/11).

## Fatto l'8/11 sera, dopo l'analisi (chat Insights session_01Htfbh2up7MM5nEfeMgD82f)
- Risposte di Manuel: reel B con video correlato collegato (gli Shorts non portano al lungo nemmeno così); lingua per
  ora tutta in italiano anche su IG (nota in `regole/copy.md`).
- Regola di Manuel scritta in `regole/montaggio_documentario.md` (nota 8/11): inizio del lungo coerente con titolo e
  miniatura (decisi da Copy e Manuel), niente B-roll larghi senza persone a metà video, non riempire se si accorcia.
  Messaggio a Montaggio dato a Manuel: controllare arthunkal, te e coir (coir: B-roll a ~1:13, ~1:25, ~3:45; ultimi
  10-15 s puliti per la schermata finale; primo fotogramma dei verticali = persona o gesto). Manuel sta programmando
  arthunkal (15/11) e te (29/11): se Montaggio cambia i file, Manuel li ricarica.
- Messaggio a Copy dato a Manuel: titolo degli Shorts = fatto con un numero; testo sotto i 3 verticali dopo il lungo
  con una cosa precisa che si scopre solo nel lungo (YT: anche commento fissato; IG: "link in bio"); tutto in italiano;
  parole chiave India, Kerala, vita locale, mercato, viaggio. I verticali restano curiosità complete con la sigla.
- Schermata finale: sul mercato non c'era (primo video). Manuel la mette su mercato ("Caricamento più recente" +
  Iscriviti; controllare che non mostri uno Short) e su arthunkal (video specifico: il mercato + Iscriviti).
- Pagina del canale (video in evidenza per i nuovi visitatori, playlist Kerala, descrizione): Manuel la sistema dopo il 15/11.
- Stories: con ~10 follower restano tutte DOPO il lungo (decisione invariata); valore attuale = "In evidenza" per chi
  arriva sul profilo dai reel (una per video). Rivalutare un set PRIMA del lungo (sticker conto alla rovescia) quando
  una storia supera le 100 visualizzazioni. Priorità: YouTube Shorts.

## Cosa è stato fatto (27/10-4/11, chat Insights session_01HtfbgyzAxUCZDsgATkknE1)
- MERCATO, dati a 48 ore (YT lungo, YT Shorts, IG teaser e reel 1): `mercato.md`. Punti chiave: durata media
  1:43 (28%), 46 spettatori unici, 87% non iscritti, italiani 81%; buco tra 0:30 e 1:30 ("Il giorno prima"),
  risalita a ~3:15-3:45 (probabile pesce da 50 kg promesso dalla miniatura); CTR 3,7%; teaser-trailer scorso via
  61% IG / ~84% YT contro 25,6% IG / ~64% YT del reel aperto sul pescatore; 0 follower IG da 16 visite al profilo;
  invii e commenti quasi zero; teaser YT collegato al lungo solo dopo l'uscita.
- Regola passata a Montaggio: primo fotogramma dei reel = persona o gesto più forte (nota in
  `regole/formato_reel.md`). Modifiche ad arthunkal e te prima dell'uscita: note del 4/11 in
  `projects/arthunkal/brief.md` e `projects/te/brief.md` (Manuel le manda a Montaggio, file sostituiti su Drive).
- Miniature meno da blogger, persone del posto al centro, 2-3 versioni in "Test e confronto": `miniature.md` +
  nota in `regole/copy.md` (Manuel la manda a Copy, con rifacimento miniature di arthunkal, te e mercato).
- Kanyakumari (`comorin`): ricerca e brief di 4 reel in `comorin_reel.md`; i reel sono già fatti (Manuel, 4/11).
- Messaggi a Montaggio e Copy dati a Manuel il 4/11 sera (non ancora inviati quando si è chiusa la chat).

## Cosa è stato fatto (25-26/10)
- Analisi dei competitor YouTube (11 canali, ultimi 60 lunghi e 60 Shorts): `competitor/elenco.md`,
  `competitor/pattern.md` (schemi dei lunghi, dei titoli e degli Shorts, consigli di ritenzione per lunghi di 7-9 min).
- Caroselli (post YouTube dei competitor, immagini viste): `competitor/caroselli.md`.
- Instagram: cosa conta (Mosseri: tempo di visione, like, invii): `competitor/instagram.md`.
- B-roll IA per "te": ricerca su strumenti e stile, alternative gratuite: `broll_ia_te.md`. Per "te" Manuel ha
  RINUNCIATO (linea del tempo + panorami veri + Pixabay).
- Inventario strumenti: `strumenti.md`.
- Regole già passate alle altre aree (note datate Insights 25/10): formato dei 4 verticali in
  `regole/montaggio_documentario.md`, testi dei verticali in `regole/copy.md`, angoli dei verticali di arthunkal
  in `projects/arthunkal/brief.md`.

## Decisioni di Manuel da ricordare
- 4 verticali per ogni lungo: 1 teaser prima + 3 reel dopo. Formato virale ma naturale: hook nei primi 2 s,
  sottotitoli centrali su tutto il parlato, un po' di B-roll e suoni, semplice.
- Titoli: gancio + paese nei primi ~40 caratteri (regola di Copy).
- Metodo: YouTube dei competitor online (yt-dlp funziona, il dominio è sbloccato); Instagram non si vede senza login,
  quindi ricerca web + screenshot di Manuel.
- Dati dei nostri video: si chiedono a 48 ore e a 7 giorni dall'uscita del lungo. A 28 giorni NO.
- Le chat non si mandano messaggi (risparmio, CLAUDE.md): tutto passa dai file. Solo se lo chiede Manuel.

## Cosa chiedere a Manuel quando arrivano i dati (screenshot)
- Lungo YouTube: Panoramica (visualizzazioni, durata media, iscritti), Coinvolgimento (grafico di fidelizzazione),
  Copertura (impressioni, CTR, sorgenti di traffico), Pubblico (paesi, nuovi/ricorrenti).
- Shorts YouTube (teaser e reel): visualizzazioni, % "visualizzati" vs "scorsi via", durata media, iscritti,
  visualizzazioni generate sul lungo dal "video correlato".
- Reel e carosello IG: copertura, visualizzazioni, tempo medio, like, commenti, salvataggi, condivisioni (invii),
  follower ottenuti, % non follower. Numero chiave per la crescita: invii/copertura.

## Aperto
- Cloudflare Workers AI per immagini IA gratuite: Manuel deve creare account e token, poi aggiungere i segreti
  `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_API_TOKEN` e il dominio `api.cloudflare.com`. Quando ci sono: prova
  con una scena storica del tè (prompt in `broll_ia_te.md`), animata con zoom lento.
- Chiave AWS nell'ambiente non usata da nessun file: chiedere a Manuel se toglierla. Freesound: verificare se
  Audio la usa.
- Promemoria programmati (spostati sulla nuova chat Insights il 4/11): dati mercato a 7 giorni (dom 8/11, mattina
  in India: analisi principale, completa `analisi/mercato.md` e decidi cosa diventa regola), revisione strumenti
  (9/11). Per ogni nuovo lungo uscito programmare 48 h e 7 giorni (arthunkal: 17/11 e 22/11, già programmati; spostati sulla chat Insights nuova l'8/11).
- In arrivo da Manuel: insights del reel B del mercato (appena pubblicato), stories set 1, reel 2 e 3 IG.
  A 7 giorni: confermare o smentire le lezioni di `mercato.md` (primo minuto, miniatura, primo fotogramma).
- Da seguire: risultato del "Test e confronto" della nuova miniatura del mercato; dati dei 4 reel comorin quando
  escono (skip rate e invii per primi).

## Risposta a Montaggio (8/11 sera, sul materiale rifatto dopo la nota dell'8/11)
Insights ha giudicato dalla descrizione di Montaggio, senza riguardare i file.
- COIR lungo v3 (6:45): APPROVATO. Promessa del titolo a 0:01-0:08, campi larghi vuoti tolti.
- TÈ lungo v9 (6:26): APPROVATO. Domanda della miniatura T1 a 0:15, risposta a 3:28, B-roll vuoti sostituiti da persone.
- ARTHUNKAL lungo: va bene così. Il titolo 2 promette la preghiera di notte, che si vede a 0:07-0:09: è coerente. L'anziano
  della miniatura A2 nel primo minuto non serve (in Test e confronto ci sono anche A3 e A1). Meglio non rifare l'intro prima del 15/11.
- Verticali arthunkal: v1, v3, v4 vanno bene. v2 si apre su Manuel davanti alla basilica: va contro la regola del primo fotogramma
  (persona del posto o gesto). Se c'è, meglio aprire su un pellegrino o sulla folla davanti alla basilica, con Manuel subito dopo.
  Decide Manuel. Verticali coir: tutti i primi fotogrammi vanno bene.
- COIR ultimi 15 s: va bene la proposta di Montaggio, se Manuel è d'accordo (i volti li aveva chiesti lui il 7/11): volti all'inizio
  della frase di chiusura, poi la fabbrica di spalle e la laguna sotto la schermata finale, che altrimenti copre i volti.

## Fatto il 9/11 (chat Insights session_01HtfbgytQCQCLucysNXetfy, chiusa il 9/11)
- Revisione strumenti (`strumenti.md`): togliere FREESOUND_API_KEY e chiavi AWS (le toglie Manuel); prossima revisione 30/11.
- Miniatura IA proposta da "Chiedi a Studio" per il mercato: scartata (`miniature.md`, nota 9/11).
- Mercato, titolo e miniatura nuovi di Copy (`mercato.md`, ultima sezione): titolo "UN PESCE DA 50 CHILI IN INDIA" approvato;
  miniatura M1 (la signora) approvata con "ALL'ASTA" più grande e da controllare l'uomo in verde sullo sfondo. Da misurare
  7 giorni dopo il cambio: CTR (prima 3,1%) e vincitore del Test e confronto (se nessuno, tenere M1).
- Risposta a Montaggio su coir v3, te v9, arthunkal, verticali (sezione sopra). Aperti per Manuel: v2 arthunkal (apre su
  Manuel) e ultimi 15 s del coir.
- Promemoria spostati sulla chat nuova: dati arthunkal 17/11 e 22/11, revisione strumenti 30/11.

## Regola di Manuel (11/11): messaggi alle altre chat
Insights manda messaggi alle altre chat (send_message) SOLO quando Manuel lo dice esplicitamente. Prima prepara il testo e
aspetta il suo via. Alle domande delle altre chat si risponde solo se Manuel le ha mandate lui (come Audio il 9/11).

## Decisione di Manuel (17/11): focus YouTube
Da ora Insights si concentra su YouTube: lunghi fatti bene e Shorts collegati. IG riceve lo stesso materiale e qualche storia,
senza analisi dedicata salvo richiesta. Arthunkal a 48 ore in `analisi/arthunkal.md` (andato male: 214 impressioni, CTR 1,4%).
Ogni registrazione di Manuel inizia o finisce con lo zoom sulla copertina del video (così si capisce a quale si riferisce).

## Metodo (Manuel, 17/11)
Dopo ogni controllo dei dati (48 ore e 7 giorni) si sistemano subito i verticali e i lunghi dei video successivi: Insights dice
cosa cambiare, Manuel decide, le chat correggono. Prossimo: arthunkal rifatto appena Montaggio finisce il lavoro in corso
(`analisi/arthunkal_rifacimento.md`); controllo a 7 giorni il 22/11.
Prassi (Manuel, 17/11 sera): Montaggio finisce il lavoro in corso, poi si rifà arthunkal (lungo + verticali) e si pubblica
subito (forse mer 18 o gio 19/11, magari di sera per provare un orario nuovo). Appena ci sono dati del nuovo, Insights li
analizza e si risistemano i video successivi già montati (te, coir, extra) con le regole nuove. Ogni volta così: pubblico,
dati, correzioni sui successivi. Il promemoria del 22/11 è stato aggiornato per chiedere i dati del nuovo arthunkal.

## Dal 18/11: questa chat è Insights E Pianificazione (Manuel)
3 chat in tutto: Montaggio (anche audio), Copy, Insights e Pianificazione (questa). Pianificazione leggera: lungo + trailer +
reel ponte il giorno stesso, poi 4 verticali, extra quando ci sono; focus YouTube, Instagram senza piano. I promemoria "Collega
lungo" (te 29/11, coir 20/12, riassunto 10/1, NGO 24/1, bilancio 7/2) sono stati spostati qui con lo schema nuovo. Stato
precedente di Pianificazione: `piano/STATO_pianificazione.md`.

## Da ricordare (Manuel, 9/12)
- INSTAGRAM IN MANO A CLAUDE, PIÙ AVANTI: Manuel vuole affidare Instagram a Claude con le API (leggere gli insights e pubblicare i reel),
  come ha già fatto con un altro profilo che dovrebbe essere collegato a questa pagina. Ora il focus resta YouTube. Riprenderlo quando
  Manuel lo chiede (servono l'app Meta, il token e gli host delle API nell'ambiente).
- Gli ultimi lunghi (tè, coir, NGO) sono i più belli: valutare di farli un po' più lunghi se serve, e un video completo del viaggio
  dentro il riassunto (già previsto: riassunto del viaggio + bilancio introspettivo).

## Tè uscito il 9/12 (da ricordare per gli insights dell'11/12)
- Lungo con titolo "AFFITTATE PER 3.000 RUPIE L'ANNO: le colline del tè in India" e miniature v4 di Copy (solo Sadish, scritta in alto
  "IL TÈ CHE BEVI OGNI GIORNO / LA STORIA, DA DOVE VIENE"; test: 1_sadish_vicino_it principale, 2_sadish_raccolta_it). Miniatura
  inglese 1_sadish_vicino_en. Titolo e miniatura dicono due cose diverse: il numero nel titolo, la curiosità quotidiana nella miniatura.
- Trailer nel formato nuovo (27 s, verticale + orizzontale) e ponte "spazio Munnar", tutti e due collegati al lungo su YT e IG.
- Descrizioni degli Short minime (prova di Manuel): trailer "video completo fuori"; ponte "da dove viene il tè di tutti i giorni".
- Da misurare: CTR della miniatura nuova contro il 2,5% di arthunkal; Short correlati da trailer e ponte; spinta esterna del trailer
  orizzontale; se gli Short del tè fanno anche loro il lotto fisso di circa 1.200.
