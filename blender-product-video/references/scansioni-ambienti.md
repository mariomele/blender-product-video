# Ambienti da scansioni di luoghi reali (Polycam e simili)

Leggila quando l'utente vuole il prodotto nel suo posto vero: il reparto, lo stand, il negozio, il cantiere, la sala macchine del cliente, scansionati con il telefono.

## Cosa chiedere

| App | Cosa esportare | Note |
|---|---|---|
| **Polycam** (iPhone/iPad Pro con LiDAR, o Android in modalità foto) | **GLB** (mesh con texture, in metri) | Modalità **LiDAR/Space** per stanze e capannoni, **Photo** per un angolo o un oggetto di contorno. Anche la **foto 360°** dello stesso posto: diventa l'HDRI per luce e riflessi. |
| Scaniverse, KIRI Engine, Luma, RealityScan | GLB, FBX o OBJ con texture | Stesso percorso. |
| RoomPlan / Polycam "Room" | USDZ | Pareti, pavimento e arredi puliti senza texture: buona base da rivestire con materiali in Blender. |
| Splat (Gaussian Splatting, `.ply`/`.spz`) | no | Cycles non lo renderizza: chiedi la mesh GLB. |

Per una buona scansione: luce diffusa e costante, niente persone che passano, giro lento e completo, un oggetto di misura nota nell'inquadratura (una porta, un bancale). Persone, schermi e marchi di terzi vanno evitati o coperti, e serve il permesso di chi gestisce il posto. Salva tutto in `source/scan/`.

## In Blender

1. `"$B" -b --factory-startup --python $K/import_model.py -- source/scan/<posto>.glb source/ambiente.blend m`: centra e appoggia a terra. Controlla `SIZE_M` su una misura nota (porta ~2,10 m): Polycam LiDAR è già in scala; in modalità Photo spesso no, quindi scala sulla misura nota.
2. Nella scena del prodotto: `Append` della collezione da `ambiente.blend`, rinomina il vuoto `PRODUCT` in `AMBIENTE`.
3. **Pavimento in bolla**: le scansioni sono spesso inclinate di 1–3°. Prendi tre punti del pavimento, ruota finché la normale è +Z, e metti il pavimento a z = 0 dove appoggia il prodotto.
4. **Pulizia**: taglia soffitto e pareti che non si vedono e i buchi ai bordi; decimate (le scansioni hanno 1–5 M triangoli) fino a quanto basta per l'inquadratura più vicina. Unisci in un solo oggetto.
5. **Materiale**: la texture ha già dentro la luce del posto. Principled con Base Color = texture, roughness alta (0,8–0,9), niente metallico. Per non avere ombre doppie: luci in Blender nella stessa direzione delle finestre o lampade vere, oppure parte della texture in emissione bassa sullo sfondo lontano.
6. **Luce coerente**: con la foto 360° dello stesso posto come HDRI del mondo, il prodotto riflette il posto vero. Il pavimento scansionato riceve già le ombre del prodotto; dove la mesh è brutta, sopra metti un piano shadow catcher.

## Regole di regia

- Il protagonista resta il prodotto: la scansione è fondo. Profondità di campo e camera che non si avvicina alla scansione sotto ~1,5 m (la texture è 4–8K su tutta la stanza: da vicino si sgrana).
- Il prodotto arriva dal CAD, preciso; la scansione no. Non fondere i due in un'unica mesh e non usare la scansione per misure.
- Checkpoint della fase 1d come al solito: 3–4 viste del prodotto nel posto scansionato, accanto a una foto vera dello stesso posto.
