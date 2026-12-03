# Turns an FEA result .vtu (text-to-cad, or FreeCAD/CalculiX through freecad-mcp) into the outer surface Blender needs (fea_to_blend.py).
# usage: cad run --with meshio fea_surface.py <result.vtu> <out.npz>   (without cad: uv run --with meshio --with numpy python ...)
import sys, numpy as np, meshio
src, out = sys.argv[1:3]
m = meshio.read(src)
pd = m.point_data  # text-to-cad: von_mises, displacement; FreeCAD: "von Mises Stress", "Displacement" (mm, MPa both)
vm = pd[next(k for k in pd if 'mises' in k.lower())]
disp = pd[next(k for k in pd if k.lower().startswith('displacement') and pd[k].ndim == 2 and pd[k].shape[1] == 3)]
tet = np.vstack([c.data[:, :4] for c in m.cells if c.type.startswith('tetra')])
faces = np.vstack([tet[:, [0, 2, 1]], tet[:, [0, 1, 3]], tet[:, [1, 2, 3]], tet[:, [0, 3, 2]]])
key = np.sort(faces, axis=1)
_, idx, cnt = np.unique(key, axis=0, return_index=True, return_counts=True)
surf = faces[idx[cnt == 1]]  # a face only one tetra owns is on the outside
used = np.unique(surf)
remap = np.full(len(m.points), -1); remap[used] = np.arange(len(used))
np.savez(out, points=m.points[used], faces=remap[surf], von_mises=vm[used], displacement=disp[used])
print(f"SURFACE {len(used)} vertici, {len(surf)} triangoli, picco {vm.max():.1f} MPa")
