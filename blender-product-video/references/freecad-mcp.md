# FreeCAD e FreeCAD MCP: formati in più, CAD dal vivo, calcoli con CalculiX

Leggila quando arriva un IGES, un BREP o un file FreeCAD (`.FCStd`), quando c'è uno STEP ma non c'è text-to-cad, o quando l'utente vuole modellare o calcolare in FreeCAD.

FreeCAD (gratuito, `/Applications/FreeCAD.app`) contiene già `freecadcmd`, il solutore CalculiX (`ccx`) e Gmsh. [freecad-mcp](https://github.com/neka-nat/freecad-mcp) (MIT) fa lavorare Claude dentro FreeCAD aperto: crea e modifica oggetti, esegue Python, restituisce una veduta del modello a ogni passo, lancia i calcoli.

## Importare senza MCP

`import_model.py` usa da solo `freecadcmd` (script `freecad_to_obj.py`) per:
- **IGES/IGS, BREP, FCStd**, sempre;
- **STEP/STP** quando manca il comando `cad` di text-to-cad (se c'è, vince `cad`: stesso risultato, già collaudato).

Esce un OBJ in mm, un oggetto per parte con il suo nome (un Body di PartDesign è una parte, le sue Pad no). I colori del CAD si perdono: i materiali si fanno comunque in Blender. L'IGES non ha assieme: entra come un oggetto unico, quindi per esplosi e animazioni chiedi lo STEP.

## Con l'MCP (FreeCAD aperto)

Installazione, solo con l'ok dell'utente:
```
git clone --depth 1 https://github.com/neka-nat/freecad-mcp.git /tmp/freecad-mcp
mkdir -p ~/Library/Application\ Support/FreeCAD/v1-1/Mod/
cp -r /tmp/freecad-mcp/addon/FreeCADMCP ~/Library/Application\ Support/FreeCAD/v1-1/Mod/
claude mcp add freecad -- uvx freecad-mcp
```
Poi in FreeCAD: banco di lavoro **MCP Addon** → **Start RPC Server** (porta 9875). `get_rpc_status` dice se è collegato e se addon e server sono della stessa versione. `execute_code_headless` funziona anche con FreeCAD chiuso.

Cosa usare:
| Serve | Tool |
|---|---|
| Modellare una parte meccanica guardandola mentre nasce (alternativa a build123d quando text-to-cad manca o l'utente usa FreeCAD) | `create_object`, `edit_object`, `execute_code` (con `rollback=True`), `get_view` con `view_name` Front/Top/Isometric |
| Viti, profilati, componenti standard già fatti | `get_parts_list`, `insert_part_from_library` (libreria FreeCAD; controlla misure e licenza) |
| Operazioni pesanti (sweep, loft, booleane con molte B-spline) | `execute_code_headless`: un crash non chiude FreeCAD |
| Calcolo di resistenza (FEA) | `run_fem_analysis` |

Dal modello FreeCAD a Blender: salva in STEP (`Import.export([oggetti], "source/<nome>.step")`) e poi `import_model.py`, come ogni STEP. Ogni oggetto esportato con un nome chiaro = una parte in Blender.

## Resistenza con CalculiX (FEA senza text-to-cad)

Stesso effetto della scena FEA di `references/text-to-cad.md` (pezzo che si piega, dal blu al rosso), calcolato in FreeCAD:
1. In FreeCAD: analisi FEM con materiale, mesh (Gmsh), vincoli fissi e carico. **Carico e materiale li dà il cliente, non si inventano.** Forze sempre con l'unità (`"1000 N"`): in `execute_code` un numero senza unità vale N/1000.
2. `run_fem_analysis` → von Mises massimo, spostamenti e `applied_loads`: controlla che i carichi letti siano quelli voluti.
3. Esporta il risultato: `import Fem; Fem.writeResult("fea/result.vtu", <oggetto risultato>)` (in `execute_code`).
4. Poi come per text-to-cad:
```
uv run --with meshio --with numpy python $K/fea_surface.py fea/result.vtu fea/surface.npz
"$B" -b --factory-startup --python $K/fea_to_blend.py -- fea/surface.npz fea/fea.blend <snervamento_MPa> [scala|auto] [first] [last]
```
`fea_surface.py` riconosce i nomi dei campi di FreeCAD (`von Mises Stress`, `Displacement`, in MPa e mm). I numeri da mettere a schermo (carico, picco, coefficiente di sicurezza) vengono dalla risposta di `run_fem_analysis`, e il cliente li approva prima del render.
