# Regole del copy (titoli, descrizioni, didascalie)

Valgono insieme ai limiti di `CLAUDE.md` (niente retorica, niente salvatore bianco, mai il trattino lungo,
"paesi a basso/medio reddito" o il nome del paese).

- Titolo YouTube: frase concreta + luogo, es. «Un posto in pace»: alle 3 di notte in mare | Kerala, India.
  Sempre anche la versione inglese (traduzioni YouTube).
- Capitoli: minutaggi esatti dati dal montaggio, 0:00 il primo, almeno 3, ognuno di almeno 10 s, solo il titolo
  (niente "Parte 1"), in italiano e inglese.
- Verticali dopo il lungo: nessuna scritta di rimando nel video, solo un rimando breve nel testo ("video fuori",
  proporre varianti). Link e "video correlato" li mette Manuel.
- Numeri e fatti solo se verificati o detti dalle persone nel video (allora si attribuiscono).
- Ogni video sta in piedi da solo: niente richiami ai video precedenti.
- Testi di un video in `copioni/<video>_testi.md`: titolo it/en, descrizione it/en, capitoli it/en, didascalie
  dei 4 verticali (teaser + 3 dopo il lungo), idee di miniatura, giorni di uscita.
- Chiusura della descrizione YouTube (scelta di Manuel, 25/10): "Voci Vere racconta le persone e i luoghi lontani
  dalle cartoline, dando voce a chi ne ha più bisogno." EN: "Voci Vere tells the stories of people and places far
  from the postcards, giving a voice to those who need it most." Niente formula sul consenso nella descrizione.
- Titolo YouTube (regola di Manuel, 25/10, vale sopra gli schemi dei competitor): nelle anteprime si leggono solo
  le prime parole (mercato: si leggeva fino a "sulla", ~45 caratteri). Quindi gancio + paese ("India") nei primi
  ~40 caratteri; località e dettagli dopo. Gli schemi di Insights ("DENTRO + luogo", bandiera alla fine) si usano
  solo se rispettano questo. Riferimento: il titolo del mercato messo da Manuel, "Sveglia alle 3 in India 🇮🇳 ...".

Nota da Insights, 25/10 (decisione di Manuel + analisi dei competitor, `analisi/competitor/pattern.md`).
TESTI DEI VERTICALI (4 per lungo: 1 teaser prima, 3 dopo). Per ognuno Copy consegna:
- Scritta di gancio nel video (la monta Montaggio nei primi 2 s): 4-7 parole, un fatto concreto che incuriosisce.
  Es. "Scolpita a Milano. Nel 1647." Niente frasi astratte o filosofiche: nei competitor sono gli Short peggiori.
- Titolo dello Short (YT) e prima riga della didascalia IG: la curiosità stessa in max ~50 caratteri, più la
  bandiera alla fine (🇮🇳). Es. "La statua di Milano sulla costa del Kerala 🇮🇳". Il titolo deve reggere da solo,
  senza il video (schema dei migliori Shorts di Balini e Binsky).
- Didascalia IG: riga 1 il gancio; 2-4 righe brevi di contesto (luogo preciso, fatto, numeri attribuiti); per i
  3 dopo il lungo, l'ultima riga è il rimando breve (varianti: "Il video completo è sul canale", "Tutta la storia
  su YouTube, link in bio"); per il teaser "Domenica il video completo" o simile. 3-5 hashtag specifici
  (#kerala #india #vocivere + luogo/tema), niente raffiche.
- Descrizione dello Short YT: 1-2 righe che raccontano la storia e chiudono su una domanda (schema di Harald Baldr).
- Angoli che rendono: un "come funziona" spiegato da dentro, una persona del posto protagonista, il legame con
  l'Italia. Da evitare: "il più povero/pericoloso/sporco", il tono da beneficenza, i superlativi non verificabili.

Ruolo di Copy allargato (Manuel, 25/10):
- Testi a schermo per Montaggio, nella sezione "PER MONTAGGIO" di `copioni/<video>_testi.md`: etichette sui B-roll
  del lungo (luogo/ora), testi delle grafiche, e per ogni verticale gancio dei primi 2 s + scritte sulle immagini +
  quale audio già registrato usare. Si scrivono sul girato e sul VO che ci sono, non su cose da girare.
- Per i prossimi video, prima delle riprese: le domande da fare alle persone e la parte di storia da dire in camera
  (fatti con fonti dalla chat Pianificazione), nella sezione "DA DIRE E DA CHIEDERE" dello stesso file.

Consegna di Copy per ogni lungo, appena Montaggio chiude il montato (Manuel, 25/10), in quest'ordine:
1. Trascrivere il lungo finito (parakeet, `models/`) e scrivere i due file di sottotitoli per YouTube, italiano e
   inglese (`.srt` con tempi, tutto il parlato: Manuel, voiceover e interviste tradotte fedeli), in
   `projects/<video>/sottotitoli/` e caricati su Drive nella cartella del video (`montati/<video>`).
2. Titolo it/en (gancio + paese nei primi ~40 caratteri), descrizione it/en con i capitoli da
   `projects/<video>/capitoli.md`, miniatura (prove + scelta di Manuel).

Carosello di ogni lungo (Manuel, 25/10): 7-8 immagini 4:5 (1080x1350) dal girato vero, logo Voci Vere piccolo in
alto a sinistra, testo e logo dentro il quadrato centrale 1080x1080 (YouTube ritaglia a quadrato). Slide 1: foto
forte + gancio di 3-7 parole + "Scorri"; slide 2 che regge da sola; slide interne: un fatto per slide (titolo 2-5
parole + una riga, max ~15 parole); ultima: solo "Fuori ora il video su YouTube" (Manuel, 26/10), niente altro; la domanda da commentare va nella didascalia.
Didascalia IG + testo del post YouTube + posizione (luogo) in `copioni/caroselli/testi_caroselli.md`. Immagini su
Drive in `montati/<video>/carosello/`. Generatore: `copioni/caroselli/carosello.py`. Schemi dei competitor:
`analisi/competitor/caroselli.md`.

Regole di Manuel (26/10):
- Sottotitoli it/en, titolo, descrizione, capitoli e miniatura del lungo si fanno SOLO dopo che Manuel ha dato l'ok
  a Montaggio sul montato sistemato (Montaggio avvisa Copy). Prima, al massimo bozze: niente file su Drive.
- Titolo e miniatura = la curiosità più forte del video. I primi 30 secondi del video devono riprendere proprio
  quella curiosità, così lo spettatore trova subito quello che si aspettava e resta. Copy sceglie la curiosità con
  Montaggio prima di chiudere il gancio iniziale.

Automatico dopo l'ok (Manuel, 26/10, vale per i video in corso e per i prossimi): quando Montaggio scrive a Copy che
Manuel ha approvato il montato, Copy prepara subito tutto il pacchetto senza aspettare altre richieste:
sottotitoli .srt it/en del lungo, titolo it/en, descrizione it/en con capitoli, miniatura (prove + consigliata),
carosello (8 immagini + didascalia IG + post YouTube + posizione), didascalie e testi dei 4 verticali e degli
eventuali reel extra. Tutto su Drive in montati/<video>/ e nel repo; poi un solo messaggio riassuntivo a Manuel.

Caroselli e storie (Manuel, 29/10, riferimenti latiumani e Progetto Happiness; primo esempio: copioni/caroselli/carosello_te.py):
- Slide diverse tra loro: foto piena con il testo a altezze diverse (mai tutto in basso, un po' più alto), mezza
  slide nera con 2-10 parole grandi e mezza foto (panorama o persona intervistata), due inquadrature una sopra
  l'altra con le frasi vere come sottotitoli, paragrafo con le parole chiave in grassetto, citazione su nero con
  le virgolette oro, una foto che continua dalla slide prima (nella seconda: il resto della foto + nero con la
  citazione). 2-3 slide video con il testo che compare (per il post YouTube il loro fotogramma .jpg).
- Storie: 3 set da 6 per ogni lungo (non 2 da 10, non 2 set: confermato da Manuel il 4/11). Solo la domanda, mai la scritta "quiz".
- PACCHETTO DI OGNI LUNGO (Manuel, 4/11): 3 set di storie da 6, 2 caroselli, 1 teaser, 3 reel.
- Secondo carosello "I volti" (Manuel, 4/11, rifatto il 5/11): RITRATTI che sembrano foto in posa, mai fotogrammi
  presi a metà di un movimento: persona ferma che guarda in camera (i migliori), o di tre quarti/profilo se sembra una
  foto fatta bene. Dal girato originale, qualità più alta possibile (fotogramma più nitido, ritaglio viso e spalle).
  Filtro LEGGERO, un po' caldo e naturale (non più quello scuro del minatore). OGNI PERSONA UNA VOLTA SOLA nel
  carosello, copertina compresa (Manuel, 5/11). Niente microfoni in vista (Manuel, 5/11): se un volto ha il
  microfono addosso si cerca un altro momento, non si ritocca. Ordine: 01 copertina con un volto forte ma NON il più
  forte, 02 il volto più forte. Ultima slide senza volti: una foto significativa del luogo, sfocata, sotto il logo. Mai Manuel né la sua ragazza; niente volti di chi non ha voluto parlare
  e niente guardie o polizia. Volti SENZA SCRITTE e senza logo; solo la copertina ha "I volti di ..." + luogo + una
  riga di contesto. Ultima slide logo + "Segui Voci Vere per scoprire le prossime storie". Generatore
  `copioni/caroselli/carosello_volti.py` (scelta in `volti_scelti.json`); candidati con `volti_scan.py` (YuNet + SFace
  sul girato, Manuel escluso) e provino con `volti_review.py`, scelta scritta con `volti_set.py`.
- Caroselli anche su YouTube (Manuel, 4/11): ogni carosello esce anche come post YouTube, con il link al lungo nel testo. Insights poi controlla i numeri.

Chiusura dei verticali (Manuel, 29/10, primo esempio: meenakshi): frase **Ascolta altre voci, su** + logo Voci Vere
con il payoff. Stile, tempi e velo nero leggero sono in `regole/formato_reel.md` (vale quel file). Da evitare: frasi
da influencer ("Il viaggio continua", "Seguimi per..."), rimandi a un video completo.

Bio Instagram @vocivere (scelta di Manuel, 1/11):
🎙️ Dare voce a chi ne ha più bisogno
🎥 Oltre la realtà filtrata dei social
▶️ Le storie complete su YouTube 👇
(Niente riga con il luogo attuale: Manuel non la vuole.)

Nota da Insights, 4/11 (decisione di Manuel): MINIATURE MENO DA BLOGGER. Protagonista una persona del posto nel
momento più forte, Manuel assente o piccolo di lato; testo 2-4 parole; 2-3 versioni per "Test e confronto" in
YouTube Studio. Dettagli e motivi in `analisi/miniature.md`.

Verticali, titoli e domande (Manuel, 4/11, dai dati del mercato in `analisi/mercato.md`):
- Il titolo dello Short (= prima riga IG) è SEMPRE la curiosità, mai un annuncio ("Video completo domenica..."):
  il teaser con quel titolo lo scorrevano via 5 persone su 6. L'annuncio, se serve, va solo in fondo alla didascalia.
- Teaser dei prossimi lunghi: una curiosità con una persona (un fatto, un gesto, una frase sua), non un riassunto
  né un montaggio da trailer. Vale anche per il testo che Copy dà a Montaggio.
- Ogni didascalia IG ha una domanda semplice e concreta, sola su una riga prima del rimando ("Tu ci andresti?",
  "L'hai mai assaggiato?", "Tu ti alzeresti alle 3?"). Niente esca ("tagga un amico", "scrivi SÌ se..."): su
  Instagram è l'invio che fa crescere, e si manda un reel che fa nascere una domanda vera.

Caroselli (Insights, 7/11, approvato da Manuel): nella didascalia IG la domanda da sola su una riga, senza "Scrivilo nei
commenti"; sotto "Il video completo è sul canale, link in bio." Nel post YouTube il link vero del lungo, niente musica.
Su IG musica strumentale calma della libreria (senza voce, non di tendenza, volume basso): il brano si annota in
`copioni/caroselli/testi_caroselli.md`.

Miniature e titoli dei lunghi (Manuel, 8/11, riferimenti: Progetto Happiness e simili; generatore `copioni/miniature_v3/miniature_v3.py`):
- Persona del posto grande e frontale, colore cinematografico (poco saturo, contrastato, caldo), testo ENORME condensato
  (Anton), bianco con al massimo una parola rossa. Sempre versione italiana ed inglese.
- Il volto è sempre libero: la scritta mai sopra il viso (Insights 8/11, reel B col volto coperto: 42,7% di skip contro 25,6%).
- Titolo: gancio in MAIUSCOLO + spiegazione + bandiera, sempre anche in inglese. Un titolo per video; 3 miniature in
  "Test e confronto" di YouTube Studio (la prima è la principale). Il testo della miniatura non ripete il titolo.

Nota da Insights, 8/11 sera (mercato a 7 giorni, YouTube + IG; `analisi/mercato.md`):
- Lingua (Manuel, 8/11): per ora TUTTO IN ITALIANO anche su Instagram (scritte, didascalie, hashtag): niente sottotitoli
  inglesi sui reel. Su IG i reel vanno al pubblico indiano; i segnali in italiano aiutano a farli mostrare all'Italia.
- Titolo degli Shorts confermato dai nostri dati: un fatto concreto con un numero o un oggetto. "Un pesce da 50 chili,
  all'asta sulla spiaggia" 60,8% resta e 5.248 visualizzazioni; "Video completo domenica" 16,6%.
- Gli Shorts non portano al lungo nemmeno con il video correlato collegato (reel B: 5.248 visualizzazioni, lungo fermo
  a 235). Per arthunkal proposta: dare un motivo esplicito per il lungo nella didascalia o nel commento fissato
  (cosa si scopre solo nel lungo), senza esca.
- Correzione: la regola "scritta mai sul viso" resta, ma il reel B non la dimostra: su YouTube lo stesso primo
  fotogramma (volto coperto) tiene il 60,8%. Lo skip su IG dipendeva dal pubblico indiano.

Hashtag (Manuel, 10/11): da ora in ogni didascalia e descrizione c'è #VociVere, al posto di #vitalocale (tolto: "veramente brutto").
Schema: #india #kerala #viaggio #VociVere + uno sul tema.

Nota da Insights, 16/11 (decisione di Manuel + competitor, `analisi/riassunto.md`): DESCRIZIONE DEI LUNGHI, dal riassunto in poi.
Ordine: 2-4 righe su cosa si vede (con le parole che la gente cerca: luogo, "viaggio in India", "Kerala", "India del Sud");
capitoli; "I video di questo viaggio" con i link agli altri lunghi; poi i link di supporto: PayPal, gadget su Amazon (link
affiliati, con la frase "alcuni link sono affiliati: se acquisti ricevo una piccola percentuale, a te non costa niente"), sito
del coaching (una riga, mai in alto, mai ripetuto). Commento fissato: la lista corta dei video collegati.
Miniature dei lunghi "di viaggio" (riassunto): il posto scritto grande (KERALA, INDIA DEL SUD) sopra un paesaggio, persone
sorridenti; mai esche negative (disastro, sporco, pericolosa, odio), che nei competitor portano commenti di disprezzo.

Nota da Insights, 17/11 (CONFERMATO su due lunghi, mercato e arthunkal, `analisi/arthunkal.md`):
- Titolo e miniatura dei lunghi promettono una COSA CONCRETA DA VEDERE, meglio con un numero (il pesce da 50 kg all'asta:
  CTR 3,7%), mai un'idea astratta ("la preghiera che non si ferma mai": CTR 1,4%, YouTube l'ha mostrato 4 volte meno).
- Titolo degli Shorts: il fatto concreto con un numero, e lo stesso fatto deve VEDERSI nel primo secondo del video. Una persona
  da sola o un'atmosfera non bastano (teaser arthunkal 27% resta, autostop 29%; pesce 60,8%).
- Gli Shorts non portano al lungo (2 visualizzazioni su 1.200 per arthunkal, come per il mercato): servono a farci conoscere.
  Il lungo deve reggersi da solo con titolo e miniatura.

Nota da Insights, 17/11 (decisione di Manuel, modello Progetto Happiness, `analisi/competitor/progetto_happiness_mumbai.md`):
PAROLE FORTI SÌ. Titoli, ganci e frasi forti servono per farsi conoscere e si possono usare, anche paragoni duri ("formicaio")
e il contrasto con la nostra vita. Manuel ha tolto i divieti più stretti (troppo limitanti). Decide lui caso per caso; dopo la
frase forte, le persone parlano con la loro voce.

Sigla dei lunghi (Manuel, 18/11, modello Progetto Happiness): frase della missione detta da Manuel, sempre uguale:
"Mi chiamo Manuel. Viaggio per ascoltare le persone che di solito nessuno ascolta, e lasciare che siano loro a raccontare la loro vita.
La mia missione è dare voce a chi ne ha più bisogno. Questo è Voci Vere." Niente domanda fissa.

Nota da Pianificazione, 18/11 (Manuel): il teaser non esce più il sabato prima del lungo ma la domenica stessa, subito dopo il lungo, collegato come video correlato. Titolo e testo del teaser: un fatto che sta in piedi da solo, niente annunci tipo "video completo domenica".

Testi del nuovo schema di ogni lungo (Manuel, 18/11, CLAUDE.md Formati): per ogni lungo Copy scrive
- TRAILER (apertura del lungo con la sigla): titolo dello Short = un fatto concreto, didascalia con "Il video completo è uscito oggi
  sul canale YouTube Voci Vere, link in bio" (YT: "nel link sopra il titolo"), e un testo corto per la versione orizzontale da condividere;
- REEL PONTE: titolo = la curiosità che fa andare a vedere il lungo (anche una domanda), una sola scritta, la risposta solo nel lungo;
- 4 REEL dopo: titolo = fatto concreto con un numero, una sola scritta all'inizio, che si vede nel primo secondo. Poche scritte.
Nota da Pianificazione, 18/11 (Manuel): nuovo schema di ogni lungo, sostituisce la nota di oggi sul teaser. Il giorno del lungo: lungo + TRAILER (apertura con sigla, verticale e orizzontale) + REEL PONTE (stile "spazio Munnar"), tutti collegati al lungo; poi 4 reel (non più 3). Servono testi per trailer e ponte e per il quarto reel. Date in `piano/calendario.md`.

Link fissi della descrizione dei lunghi (Manuel, 19/11), dopo "I video di questo viaggio":
IT: "Sostieni Voci Vere: https://www.paypal.me/manuelangeloferrante" e "Coaching online con me: https://manuelferrante.it/"
EN: "Support Voci Vere: https://www.paypal.me/manuelangeloferrante" e "Online coaching with me: https://manuelferrante.it/"
Amazon affiliati: non ancora, si fanno con calma (Manuel 19/11); finché non ci sono, niente riga Amazon né frase sugli affiliati.

Miniature (Manuel, 9/12): il "Test e confronto" di YouTube si fa solo con le miniature italiane. Da ora si fanno 3 miniature SOLO in
italiano, niente versioni _en (non servono). Il titolo e la descrizione inglesi restano (traduzioni YouTube).

Nota da Insights, 10/12 (Manuel): per ora NIENTE INGLESE (titoli, descrizioni, sottotitoli, tracce audio). Qualità, non quantità:
il tempo va sulla versione italiana del lungo e dei suoi Short.
