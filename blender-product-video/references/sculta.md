# Modellare con Sculta (MCP o CLI)

Leggila quando il pezzo va **costruito da zero** da misure, disegno quotato o foto + quote (fedeltà A/B), è fatto di forme meccaniche semplici (piastre, flange, alberi, tubi, ingranaggi, filetti, profili estrusi o rivoluti) e non c'è uno STEP. È anche l'alternativa leggera quando mancano text-to-cad e FreeCAD.

[Sculta](https://github.com/wrong-nebula/sculta) (GPL-3.0) è un motore di modellazione headless in Rust, pensato per gli agenti: CSG con booleane sempre chiuse (watertight), unità vere, rollback automatico se un passo fallisce, anteprima PNG in 70 ms senza GPU. **Non sostituisce Blender**: niente animazione, camera, luci, texture o render veri. Sculta fa il pezzo, Blender fa il video.

## Installazione
Già configurato come MCP `sculta` (`npx -y -p sculta-3d@0.4.6 sculta-mcp`). Se manca, chiedi l'ok e poi:
```
claude mcp add sculta -- npx -y -p sculta-3d sculta-mcp
```
CLI senza installare: `npx -y sculta-3d eval --unit mm --out pezzo.glb pezzo.sculta`.

## Come si usa
- **MCP** (preferito, si vede il pezzo nascere): `eval` con `code` in Sculta-Pipe, `scene: true`, `out: ["<progetto>/source/sculta/pezzo.glb", "<progetto>/preview/pezzo.png"]`. `inspect {"topic":"scene"}` per il linguaggio avanzato, `tx` per checkpoint e rollback.
- **CLI** (script ripetibile, da tenere in `render_scripts/`): `npx -y sculta-3d eval --unit mm --scene --out pezzo.glb --render pezzo.png pezzo.sculta`.
- Lo script `.sculta` va salvato in `source/sculta/`: è la sorgente del modello, si rilancia se cambiano le misure.

Esempio (flangia con 6 fori e albero, parti separate):
```
units("mm")
flangia = cyl(60, 12, segs=64) | cut(cyl(20, 20)) | cut(cyl(5, 20), at=[(40*cos(k*pi/3), 40*sin(k*pi/3), 0) for k in range(6)]) | mat("acciaio", color=(0.7,0.7,0.72), metallic=1, roughness=0.35)
albero = cyl(19.5, 120, z0=0) | mat("cromo", color=(0.9,0.9,0.9), metallic=1, roughness=0.15)
```

## Regole per il video
- **Una variabile = un oggetto in Blender.** Ogni parte mobile di `funzionamento.md` è una variabile sua; le parti ferme si possono unire con `add`. Le variabili con `_` davanti restano interne e non escono.
- **Unità**: `units("mm")` in cima; il GLB esce comunque in metri. Poi il solito `import_model.py ... m` e controlla `SIZE_M`.
- **Perni**: Sculta non mette il perno sull'asse del giunto: lo fai in Blender come per ogni import (1b). Modella le parti rotanti centrate sul loro asse, così basta un `origin_set`.
- **Controllo**: guarda il PNG `quad` e i volumi/bbox che `eval` stampa, confrontali con le quote. `clearance(a,b)` per verificare che due parti non si compenetrino.
- **Materiali**: `mat()` dà solo colore, metallo e ruvidità (PBR senza texture). Bastano per le anteprime; i materiali veri si fanno in 1c.
- **Fedeltà**: dalle quote del cliente è B (o A se le quote sono complete); scrivilo in `progetto.md`. Le parti che non si vedono nelle sorgenti si chiedono.

## Limiti
- Importa solo GLB/OBJ/STL (e perde UV, texture, animazioni); niente STEP in ingresso, niente FBX, niente `.blend` in ingresso. Per gli STEP resta text-to-cad o FreeCAD.
- L'export `.blend` passa comunque da Blender (`BLENDER_BIN="$B"`): usa il GLB + `import_model.py`, che pulisce e misura.
- Superfici libere (carrozzerie, plastiche stampate, organiche): meglio Blender o un modello AI (`references/sorgenti-modello.md`).
