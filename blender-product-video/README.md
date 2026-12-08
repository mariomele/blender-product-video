# Blender Product Video

Una skill per Claude Code che porta dal materiale grezzo di un prodotto (foto, link, file CAD o disegni tecnici) a un video 3D finito, con grafiche, voce fuori campo, musica, effetti sonori, sottotitoli e file pronti da pubblicare.

È pensata per video di prodotti, macchine, impianti e processi industriali: presentazioni commerciali, contenuti social, video per fiere e siti. Non serve per video senza 3D (reel di girato, podcast, interviste).

---

## Cosa fa

- **Parte da qualsiasi sorgente:** un modello CAD, delle foto, la pagina web di un prodotto, un disegno tecnico o uno schizzo quotato.
- **Ricostruisce il prodotto in Blender** in scala reale, con materiali e colori fedeli al vero.
- **Lo fa funzionare come quello vero:** dal CAD, dalla scheda tecnica in PDF, da una descrizione, dal sito o da un video ricava una scheda di funzionamento (cosa si muove, asse, verso, corsa, velocità, ciclo, ogni riga con la sua fonte), anima con i rapporti veri di ingranaggi, cinghie e viti, e poi misura il moto delle scene con `motion_probe.py` per controllare che torni.
- **Lo mette in un'ambientazione:** capannone, studio nero, limbo, esterno, showroom, anche partendo da una foto di riferimento.
- **Costruisce le scene una alla volta**, con storyboard e anteprime veloci da approvare prima di spendere ore di render.
- **Monta le scene** in un'unica animazione, anche con **riprese vere** del cliente: come b-roll, in split screen orizzontale o verticale accanto al 3D nello stesso istante del ciclo, o in un passaggio dal vero al 3D.
- **Aggiunge grafiche e testi** (titoli, callout, misure, sottotitoli, logo) con HyperFrames.
- **Mostra calcoli e tavole** (facoltativo, con text-to-cad): il pezzo che si piega sotto carico colorato dal blu al rosso, da un calcolo di resistenza vero, e la tavola tecnica quotata che si trasforma nel modello 3D. Muove robot e macchine con i fine corsa veri dei giunti, e porta nel video le schede elettroniche KiCad in 3D.
- **Genera voce, musica ed effetti sonori** con ElevenLabs e adatta la durata delle scene alla voce.
- **Fa il render finale** in alta qualità sulla GPU del Mac (Metal).
- **Prepara i file di consegna:** video master, versione leggera da mandare al telefono, sottotitoli.

## Un percorso guidato, che si ricorda dove sei

All'inizio scegli la modalità:

- **Automatica:** quattro domande (cosa hai, dove va il video, cosa deve capire chi guarda, la tua idea di storia o "decidi tu") e un riepilogo da confermare. Formato, durata, ambiente, audio e qualità delle bozze li deduce dall'uso. La scaletta parte dalla tua idea di storia, o la genera lei se lasci decidere. Poi lavora da sola e controlla ogni passaggio sugli snapshot (proporzioni, compenetrazioni, zone sicure, leggibilità, durata delle scene). Si ferma quattro volte: al brief, con la scaletta e la scheda di funzionamento da confermare; ai testi, col video muto, lo storyboard in PDF e i testi della voce in `.md` da correggere; al video con i testi, dove dai insieme l'ok alla voce e al render finale (con la qualità e la stima delle ore); e alla consegna. Crediti e ore di render restano dentro il budget che hai deciso nel riepilogo. In qualsiasi momento puoi dire "stop", chiedere di rifare una scena o un pezzo, o cambiare qualità: fa solo quello e riprende da dove era.
- **Agentica:** il percorso dell'automatica affidato a una piccola casa di produzione di agenti. Claude fa il produttore (budget, soste, render) e passa il lavoro a: un **regista** che scrive il trattamento e la scaletta e giudica il racconto; uno **sceneggiatore** che scrive voce e testi a schermo come una storia, non come un elenco di dati (un'idea e un numero per scena, ogni dato con il suo "e quindi?"); un **motion designer** che fa le grafiche animate e ne controlla tempi, gerarchia e movimento; un agente che controlla il **funzionamento** contro le sorgenti; un **revisore tecnico**; l'**audio**; le **riprese vere**; e uno **spettatore** che guarda la bozza senza sapere niente e dice cosa ha capito. Lavorano in parallelo mentre la GPU fa il render, al massimo tre per volta (grafiche e audio partono dopo l'ok ai testi), e le soste arrivano sul telefono. Su richiesta anche senza soste, per prove interne o varianti di un video già approvato.
- **Guidata:** fa domande a ogni fase e si ferma per un'approvazione prima di andare avanti. Le correzioni costano poco perché arrivano quando il lavoro è ancora leggero.

Tutte le decisioni (formato, ambiente, palette, voce, scene approvate) vengono scritte in un file **`progetto.md`** nella cartella del progetto. Se riprendi il lavoro il giorno dopo, o in un'altra sessione, la skill riparte da lì senza rifarti le stesse domande.

Non serve ripartire sempre dall'inizio: se chiedi "rifai l'intro", "aggiungi la musica" o "fai partire il render finale", la skill va direttamente alla fase giusta.

| # | Fase | Cosa ti chiede | Cosa ottieni |
|---|---|---|---|
| 0 | **Brief** | Sorgenti, formato (9:16, 16:9, 1:1, 4:5), risoluzione, fps, durata, ambiente e atmosfera, messaggio, palette delle infografiche, logo | `progetto.md` con il brief da confermare |
| 1 | **Il pezzo** | Come funziona (prima di modellare), misure di riferimento, livello di fedeltà, colori e finiture reali, loghi | La scheda di funzionamento, poi il modello 3D in scala, con materiali e ambientazione, mostrato in alcune viste statiche |
| 2 | **Le scene** | Per ogni scena: durata, movimenti della macchina, inquadrature, qualità dell'anteprima | Uno storyboard a griglia (un frame al secondo), poi un'anteprima animata |
| 3 | **Montaggio** | Ordine e ritmo | Tutte le scene unite in un'anteprima unica |
| 4 | **Grafiche e testo** | Testo della voce (lo scrivi tu o lo propone Claude), grafiche necessarie | La composizione HyperFrames, verificata, ancora senza audio |
| 5 | **Audio** | Voce, musica sì/no, effetti sonori sì/no | Voce, musica e SFX sincronizzati, scene adattate alla voce, sottotitoli |
| 6 | **Visione d'insieme** | Giudizio complessivo | Il video completo in bozza, con l'audio |
| 7 | **Render finale** | Ok esplicito con la qualità scelta, dopo una stima dei tempi | Il video definitivo in alta qualità |
| 8 | **Rifare un pezzo** | Cosa cambiare | Solo i frame interessati vengono rifatti |
| 9 | **Consegna** | Per quali piattaforme | Master, versione leggera, sottotitoli |

Il render finale parte **solo** dopo un ok esplicito. Prima di cancellare file la skill chiede sempre, e di norma li sposta invece di cancellarli. Ogni generazione che consuma crediti (voce, musica, SFX, modelli 3D con AI) e ogni download vengono chiesti prima.

## Da quali sorgenti si può partire

| Hai… | La skill… |
|---|---|
| **Un modello 3D** (GLB, glTF, FBX, OBJ, STL, PLY, USD, ABC) | Lo importa direttamente in scala reale. |
| **Un file CAD nativo** (STEP, IGES, FreeCAD, SolidWorks, Inventor, Onshape, Fusion) | Lo STEP lo converte da solo in GLB con [text-to-cad](https://github.com/earthtojake/text-to-cad), con le parti separate e in scala reale; IGES, BREP, `.FCStd` (e STEP senza text-to-cad) passano da [FreeCAD](https://www.freecad.org). Per gli altri formati ti chiede un export in STEP o GLB dal programma CAD. |
| **Una scheda elettronica KiCad** (`.kicad_pcb`) | La esporta in GLB con i suoi componenti 3D, con [text-to-cad](https://github.com/earthtojake/text-to-cad), e la mette nel video, per esempio dentro la sezione del prodotto. |
| **Un disegno vettoriale** (SVG, DXF, DWG, PDF vettoriale) | Importa direttamente SVG e DWG. Il DWG viene letto con [LibreDWG](https://www.gnu.org/software/libredwg/) e solo nella parte 2D; per i DXF chiede un export in SVG o DWG. Poi estrude i profili e ricostruisce le parti. |
| **Un disegno scansionato o uno schizzo quotato** | Legge le quote e modella il pezzo a partire da quelle. Le quote mancanti le chiede, non le inventa. |
| **Delle foto** | Le usa come riferimento per modellare. Ti dice quali viste mancano (fronte, retro, lati, alto, dettagli) e chiede almeno una misura reale per la scala. |
| **Un link** | Dalla pagina prodotto ricava foto, misure, schede tecniche e codici colore. Se il link punta a un modello 3D scaricabile, chiede l'ok e controlla la licenza. |

### Livello di fedeltà

Prima di modellare, la skill concorda con te cosa aspettarsi:

- **A, da CAD:** geometria esatta.
- **B, da disegno quotato o foto con misure:** forme e proporzioni fedeli (±2–5%), dettagli non visibili semplificati.
- **C, da sole foto:** aspetto credibile, proporzioni approssimate, parti nascoste ricostruite.

## Materiali e texture

La skill chiede i **colori reali** del prodotto (codici RAL o Pantone dalla scheda tecnica, campionati dalle foto o forniti da te), le **finiture** (inox spazzolato, alluminio, verniciato lucido o opaco, plastica, gomma, vetro, zincato) e i **loghi o le etichette** da applicare.

- I materiali sono costruiti con valori fisici realistici.
- Le finiture sono **procedurali** dove possibile (spazzolatura, piccole imperfezioni, usura sui bordi): sono leggere e non richiedono di scartare il modello.
- I file CAD vengono texturizzati senza scartare a mano.
- Le texture fotografiche (per esempio il cemento di un capannone) si scaricano solo se servono e con il tuo ok.
- Il colore del prodotto viene verificato sul frame renderizzato, accanto alla foto o al codice di riferimento.

## Ambiente e atmosfera

Nel brief la skill chiede dove deve stare il prodotto e con che atmosfera:

- **Ambiente:** capannone o reparto produttivo, studio con sfondo nero, limbo bianco o grigio, esterno (cantiere, campo, piazzale), showroom o ufficio, sfondo astratto.
- **Atmosfera e luce:** tecnica e pulita, cinematografica e contrastata, calda o fredda, giorno o notte, con effetti come fumo, polvere o riflessi a terra.
- **Foto di riferimento (facoltativa):**
  - se è una foto a 360°, diventa direttamente l'illuminazione della scena;
  - se è una foto normale, la skill ne ricava luce, colori e materiali e ricostruisce un set simile, oppure la usa come sfondo reale con le ombre del prodotto.
- **Il posto vero, scansionato (facoltativo):** il reparto, lo stand o il negozio del cliente rilevati col telefono con [Polycam](https://poly.cam), Scaniverse o RoomPlan ed esportati in GLB. La skill lo mette in scala e in bolla, lo alleggerisce e illumina il prodotto con una foto 360° dello stesso posto, così riflessi e ombre sono quelli veri. Gli splat (Gaussian Splatting) non entrano nel render: serve la mesh.

## Colori delle infografiche

La palette serve **solo per le grafiche HyperFrames** (titoli, callout, sottotitoli). In Blender prodotto e ambiente hanno i loro colori reali.

Se i colori del cliente non sono già salvati, la skill **chiede sempre quale palette usare**, in uno di tre modi:

- **a parole**, per esempio "blu scuro e bianco": la skill propone i codici Hex e te li fa confermare;
- **con i codici Hex**, per esempio `#0A3D62`, `#FFFFFF`;
- **con un sito di riferimento**: la skill ricava la palette dal sito e te la mostra per conferma.

Chiede anche il logo e i colori da evitare. Una volta confermata, la palette può essere salvata per i video successivi dello stesso cliente.

## Storyboard e anteprime

Per ogni scena, prima di qualunque anteprima animata, la skill crea uno **storyboard a griglia**: un frame per ogni secondo, compreso l'ultimo, con il numero di frame stampato. È veloce (pochi secondi) e mostra subito se inquadrature e movimenti funzionano.

Poi l'anteprima animata. Ogni render ha un codice di tre numeri da 1 a 4, `risoluzione-fps-qualità` (per esempio `1-3-1`: 25% della risoluzione, 12 fps, 8 campioni). Le qualità delle bozze si fissano una volta nel brief (storyboard `1-·-1`, anteprima di una scena `1-3-1`, montaggio `2-4-1`), così non vengono richieste a ogni passaggio; il render finale ha sempre la sua domanda (proposta `4-4-3`).

## Audio

Con ElevenLabs, sempre previo ok per i crediti:

- **Voce fuori campo:** scegli tra 2–3 voci proposte; viene generata scena per scena e le scene si allungano da sole per contenerla.
- **Musica di sottofondo:** strumentale, con genere e mood a scelta. In alternativa può essere **composta sul video** stesso, seguendone il ritmo.
- **Effetti sonori:** motore, scorrimento, clic, sportelli, whoosh sulle transizioni, sincronizzati ai movimenti. Fonti in ordine: prima effetti liberi da Openverse con openverse-sfx; se manca il suono giusto, Earshot (in locale) e le registrazioni vere della skill real-sfx, senza crediti; ElevenLabs per il resto.
- **Controllo del mix con Earshot:** timeline, sync con i tagli e loudness misurati prima di mostrarti il video.
- **Sottotitoli:** generati dal testo della voce, come file `.srt` o bruciati nel video per i social.

Voce, musica ed effetti vengono mixati in HyperFrames, con la musica abbassata sotto la voce.

## Consegna

Alla fine la skill prepara:

- **master.mp4:** alta qualità, audio normalizzato a −14 LUFS (lo standard di social e web);
- **light.mp4:** sotto i 28 MB, da mandare al telefono, su WhatsApp o per email;
- **un file di sottotitoli `.srt` per ogni lingua della voce.**

| Piattaforma | Formato consigliato |
|---|---|
| Instagram Reels, TikTok, YouTube Shorts | 9:16, sottotitoli nel video, testi lontani dai bordi |
| Feed Instagram, LinkedIn | 4:5 o 1:1 |
| YouTube, sito | 16:9, sottotitoli come file separato |

Un altro formato dallo stesso progetto si può fare, ma richiede di reimpostare le inquadrature e rifare il render: non basta ritagliare.

Se nel brief lo chiedi, come extra la skill prepara anche una **pagina 3D interattiva** del prodotto con [`/machine`](https://github.com/AirsupHQ/machine-skill): un file HTML con esploso, sezione e numeri di funzionamento, da usare sul sito o su un monitor in fiera. È una versione semplificata del pezzo, separata dal video.

## Gli strumenti inclusi

Nella cartella `scripts/`:

| Script | A cosa serve |
|---|---|
| `check_skills.sh` | Controlla che ci siano le skill Blender obbligatorie (arjun988/blender-skills) e, se mancano, stampa i comandi per installarle; segnala a parte quelle facoltative (environment-artist, set-dressing, asset-optimization). |
| `import_model.py` | Importa in scala reale qualsiasi file accettato (STEP, IGES, BREP, FCStd, 3MF, GLB, FBX, OBJ, STL, PLY, USD, ABC, .blend, DWG, SVG, PDF vettoriale, scansioni GLB) e stampa le dimensioni, per controllare subito la scala. |
| `freecad_to_obj.py` | Usato da `import_model.py`: apre con FreeCAD (`freecadcmd`) STEP, IGES, BREP e FCStd e li esporta in OBJ, una parte per oggetto con il suo nome. |
| `fea_surface.py`, `fea_to_blend.py` | Portano in Blender il risultato di un calcolo di resistenza di text-to-cad o di FreeCAD (CalculiX): superficie del pezzo, deformazione esagerata e colori della tensione, animati mentre entra il carico. |
| `preview.sh` (+ `preview.py`) | Storyboard a griglia e anteprima animata a 24, 12, 6 o 3 fps, con lo stesso controllo anti-blocco della GPU di `render_all.sh`. |
| `render_all.sh` | Renderizza tutte le scene, controlla che non manchino frame, monta il video e scrive `timings.json` con i tempi di ogni scena. Si accorge se cambi la durata di una scena e rifà solo quella. |
| `render_seg_gpu.py` | Renderizza una scena, eventualmente allungandola per la voce. Con `--redo` rifà solo il tratto modificato. Qualità con `SPP` e `JPG_Q`; con `OUT_FPS` ricampiona a qualsiasi fps. |
| `gpu_setup.py` | Attiva il render su GPU Metal, con le impostazioni migliori per il chip del Mac. |
| `fit_vo.py` | Allunga ogni scena quanto basta perché ci stia la sua voce fuori campo. |
| `make_srt.py` | Crea i sottotitoli dal testo della voce e dai tempi delle scene. |
| `contact_sheet.sh` | Crea un provino a griglia di qualunque video. |
| `motion_probe.py` | Misura come si muovono davvero le parti di una scena (rotazioni, giri/min, corse, frame per frame) per confrontarle con la scheda di funzionamento. |
| `safe_zone.sh` | Zona sicura del 9:16 per Reels, Stories e TikTok: margini, CSS e guide disegnate su un frame o un video. |
| `storyboard_pdf.py` | Storyboard in PDF per l'approvazione del cliente, brandizzato, e testi della voce per ogni lingua: in `.md` da leggere e correggere, in `.txt` per la voce e i sottotitoli. |
| `deliver.sh` | Prepara master e versione leggera, con l'audio normalizzato. |

Nella cartella `references/` ci sono le parti lunghe della skill (qualità dei render, modalità automatica e agentica, funzionamento, formati, riprese vere, HyperFrames…), che Claude legge solo quando servono. Nella cartella `evals/` ci sono alcuni casi di prova che descrivono come la skill deve comportarsi. Servono a controllare che le modifiche future non rompano niente.

### L'elenco di montaggio (EDL)

Il video è descritto da un file di testo, `edl.txt`, con una scena per riga:

```
n  file.blend  primo_frame  ultimo_frame  [extra]  [skip_head]
1  intro.blend  1  96  12
2  dettaglio.blend  1  120  0  6
```

- **extra:** frame in più per dare respiro alla voce. L'animazione rallenta in modo fluido, senza toccare i keyframe.
- **skip_head:** frame iniziali da escludere dal montaggio, senza cancellarli.

## Accorgimenti che fanno risparmiare tempo

- **Animazioni procedurali** (driver e geometry nodes, niente simulazioni fisiche): si possono allungare o accorciare senza rifare l'animazione.
- **Render ripartibili:** se il render si interrompe, ripartendo salta i frame già fatti.
- **Rifare solo un pezzo:** se cambia un tratto di animazione, si rifanno solo i frame di quel tratto.
- **Nessun frame perso:** se cambi la durata di una scena, i vecchi frame vengono messi da parte, non mescolati né cancellati.
- **Controllo anti-blocco della GPU:** su Mac il render su Metal si blocca se c'è un Blender aperto con l'interfaccia. Lo script lo verifica prima di partire e, se il render si ferma comunque, lo interrompe e lo segnala invece di aspettare all'infinito.
- **Avviso a fine render:** il render lungo gira in background e Claude riceve la notifica quando finisce.

## Requisiti e installazione

Sistema: macOS con Apple Silicon (provato su M1 Pro). Python 3 è già incluso in macOS.

| Dipendenza | Serve per | Installazione |
|---|---|---|
| [Claude Code](https://claude.com/claude-code) | eseguire la skill | vedi il link |
| [Blender 5.1 o successivo](https://www.blender.org/download/) | modello, scene, render | scarica e sposta in `/Applications` (altro percorso: variabile `BLENDER`) |
| [Blender MCP (Blender Lab)](https://www.blender.org/lab/mcp-server/) | far lavorare Claude dentro Blender | 1) add-on in Blender, seguendo la pagina; 2) server MCP: il pacchetto `.mcpb` dalla [pagina release](https://projects.blender.org/lab/blender_mcp/releases) si apre con Claude Desktop, oppure si installa da sorgente con la [guida di setup](https://projects.blender.org/lab/blender_mcp/wiki/Setup) |
| [Homebrew](https://brew.sh) + [FFmpeg](https://ffmpeg.org) | anteprime, montaggio, consegna | `brew install ffmpeg` (include ffprobe) |
| [ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | riprese vere (fps variabili, stabilizzazione, tagli) e controllo dei file di consegna per piattaforma (consigliato) | `npx ffmpeg-skill`, oppure `claude plugin marketplace add kajisho5/ffmpeg-skill --sparse .claude-plugin` poi `claude plugin install ffmpeg-skill@ffmpeg-skill`; serve FFmpeg 6.1+ |
| [Node.js 22+](https://nodejs.org/en/download) | HyperFrames | installer dal link, oppure `brew install node` |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | grafiche, testi, mix audio | `claude plugin marketplace add heygen-com/hyperframes` poi `claude plugin install hyperframes@hyperframes` |
| [ElevenLabs MCP](https://elevenlabs.io/mcp) | voce, musica, effetti sonori | `claude mcp add --transport http elevenlabs https://api.elevenlabs.io/v1/mcp`, poi `/mcp` in Claude Code per accedere |
| [Earshot](https://github.com/Leonxlnx/earshot) | SFX in locale e controllo del mix (consigliato) | `claude plugin marketplace add Leonxlnx/earshot` poi `claude plugin install earshot@earshot` |
| [real-sfx](https://github.com/Clipwing/skills/tree/main/skills/real-sfx) | SFX da registrazioni vere della tua libreria (consigliato) | copia `skills/real-sfx` del repo in `~/.claude/skills/` |
| [openverse-sfx](https://github.com/Varnan-Tech/opendirectory) | SFX gratuiti CC0/CC-BY da Openverse (consigliato) | `/plugin marketplace add Varnan-Tech/opendirectory` poi `/plugin install opendirectory-gtm-skills@opendirectory-marketplace`, oppure `npx "@opendirectory.dev/skills" install openverse-sfx --target claude` |
| [Blender skills](https://github.com/arjun988/blender-skills) | skill di supporto (blender-director, materials, lighting, lookdev, camera-cinematography, environment-artist…) | istruzioni nel README del repo |

Facoltativi:
- [Firecrawl MCP](https://docs.firecrawl.dev/mcp-server): leggere pagine prodotto e ricavare la palette da un sito (in alternativa Claude usa il browser integrato).
- Un account [ElevenLabs](https://elevenlabs.io) con crediti, per voce, musica ed effetti.
- [Ponytail](https://github.com/DietrichGebert/ponytail) (consigliato): fa scrivere a Claude script corti e riusa quelli che ci sono già, quindi meno token, meno errori e anteprime più veloci; `/ponytail-review` controlla gli script prima del render finale. `claude plugin marketplace add DietrichGebert/ponytail` e `claude plugin install ponytail@ponytail`.
- [Higgsfield MCP](https://higgsfield.ai): extra AI facoltativi, sempre previo ok per i crediti: il pezzo dentro la fabbrica o in un mondo più grande (mondo generato, prodotto vero da Blender sopra), persone, grafiche ed effetti più spettacolari con il testo esatto messo da HyperFrames, upscale dei render, cambi di formato. Mai su sezioni, esplosi, calcoli, quote o loghi.
- [text-to-cad](https://github.com/earthtojake/text-to-cad): converte gli STEP in GLB, modella le parti meccaniche in CAD parametrico, fa calcoli di resistenza e tavole tecniche, trova assi e fine corsa dei giunti di robot e macchine, esporta in 3D le schede KiCad, con [build123d](https://github.com/gumyr/build123d) (incluso). Le parti normalizzate (viti, cuscinetti, ingranaggi, tubi, flange) arrivano da [bd_warehouse](https://github.com/gumyr/bd_warehouse), che `cad run` scarica da solo la prima volta. Installazione: vedi il README del repo.
- [FreeCAD](https://www.freecad.org) e [FreeCAD MCP](https://github.com/neka-nat/freecad-mcp): FreeCAD apre IGES, BREP, FCStd e STEP senza text-to-cad; con l'MCP Claude modella dal vivo in FreeCAD e fa calcoli di resistenza con CalculiX. Installazione in `references/freecad-mcp.md`.
- [SolidCraft](https://solidcraft.io): CAD parametrico con CLI e MCP; quando manca text-to-cad converte da solo lo STEP in GLB (parti, nomi e colori), e con l'MCP apre anche IGES, FreeCAD e Rhino 3DM.
- [Sculta](https://github.com/wrong-nebula/sculta): motore di modellazione headless in Rust con MCP e CLI; costruisce da quote o disegno i pezzi meccanici (flange, alberi, ingranaggi, profili) con booleane sempre chiuse e anteprima istantanea, poi li passa a Blender in GLB. Uso e installazione in `references/sculta.md`.
- [LibreDWG](https://www.gnu.org/software/libredwg/): per leggere i disegni DWG di AutoCAD, solo la parte 2D. `brew install libredwg`
- [Machine skill](https://github.com/AirsupHQ/machine-skill): solo per la pagina interattiva extra. `git clone https://github.com/AirsupHQ/machine-skill.git ~/.claude/skills/machine`; per screenshot e video della pagina serve Playwright: `npm i -D playwright && npx playwright install chromium` nella cartella della skill.

Riferimento misurato: su M1 Pro, 1080x1920, una scena reale di macchina con denoise, su GPU Metal: circa 9 s per frame a 8 campioni, 19 s a 24, **25 s a 40**, 56 s a 96; su CPU circa 4 volte di più. Un video di 60 secondi a 24 fps (1440 frame) a 40 campioni richiede quindi circa 10 ore di render finale. La skill dà sempre una stima prima di partire.

## Come si avvia

Basta chiederlo a Claude Code in linguaggio naturale, per esempio:

- "Fammi un video 3D di questo prodotto, ti allego il CAD"
- "Ho queste foto della macchina, voglio un video per Instagram"
- "Da questo disegno tecnico fammi un'animazione di montaggio"
- "Rifai l'intro con la camera più bassa"
- "Aggiungi voce fuori campo e musica"
- "Prepara i file da consegnare"

Su un progetto nuovo la skill parte dal brief; su uno già avviato riprende da dove eri rimasto.
