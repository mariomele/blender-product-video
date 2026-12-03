# Meshes a CAD file FreeCAD can open (STEP, IGES, BREP, FCStd) into an OBJ in mm, one object per part with its label.
# Run by import_model.py through FreeCAD's freecadcmd: FC_IN=<file> FC_OUT=<out.obj> freecadcmd freecad_to_obj.py
# Colours are lost (they live in the GUI): the materials are set in Blender anyway.
import os, FreeCAD as App, Part, MeshPart
src, out = os.environ['FC_IN'], os.environ['FC_OUT']
ext = os.path.splitext(src)[1].lower()
if ext == '.fcstd':
    doc = App.openDocument(src)
else:
    doc = App.newDocument('imp')
    if ext in ('.brep', '.brp'):
        Part.show(Part.read(src), 'Part')
    elif ext in ('.igs', '.iges'):  # IGES has no assembly: it comes in as one object
        Part.insert(src, doc.Name)
    else:
        import Import
        Import.insert(src, doc.Name)
doc.recompute()
# one per part: a shape nothing else re-uses (a Body, not its Pads; a Cut, not its tools); App::Part and datum planes are not Part::Feature
objs = [o for o in doc.Objects if o.isDerivedFrom('Part::Feature')
        and not o.Shape.isNull() and o.Shape.Faces and not any(p.isDerivedFrom('Part::Feature') for p in o.InList)]
lines, base = [], 1
for o in objs:
    m = MeshPart.meshFromShape(Shape=o.Shape, LinearDeflection=0.05, AngularDeflection=0.2)  # 0.05 mm, as cad export
    lines.append('o ' + o.Label.replace(' ', '_'))
    lines += ['v %.6f %.6f %.6f' % tuple(p) for p in m.Topology[0]]
    lines += ['f %d %d %d' % tuple(i + base for i in f) for f in m.Topology[1]]
    base += len(m.Topology[0])
open(out, 'w').write('\n'.join(lines) + '\n')
print('FC_PARTS %d' % len(objs))
