# FreeCAD Primer: Primitives, Coordinates & Solids (by lost)

> **Discipline:** CAD & Engineering · **Status:** Completed · **How Unlocked:** Earned on Day 1: opened Tinkerer's Workshop or practiced building & Python scripts

## Chapter 1 — Thinking in X, Y & Z Coordinates

In FreeCAD, every solid lives in 3D space using FreeCAD.Vector(x, y, z). Centering shapes at X=0, Y=0 and resting their base at Z=0 ensures every creation stands firmly on the ground.

- **Study Question:** How do you position a solid cleanly on the ground in FreeCAD?
- **Takeaway:** Center its X and Y coordinates around zero and set its base elevation at Z equals zero using FreeCAD.Vector.

## Chapter 2 — Building from Primitive Solids

Complex inventions begin with four primitives: Part.makeBox, Part.makeCylinder, Part.makeCone, and Part.makeSphere. Joining them with .fuse() merges separate blocks into one unified 3D solid.

- **Study Question:** How do you combine basic primitive shapes into one 3D solid in FreeCAD?
- **Takeaway:** Create primitives with Part.makeBox, makeCylinder, makeCone, or makeSphere and merge them with .fuse().

## Chapter 3 — Exporting Real Meshes to the World

Assigning your finished solid to result_shape lets Tinkerer's Workshop save an editable .FCStd blueprint and tessellate a clean .STL mesh you can place permanently in your world.

- **Study Question:** What files does Tinkerer's Workshop create from a FreeCAD script?
- **Takeaway:** An editable .FCStd CAD blueprint and a tessellated .STL 3D mesh placed directly in the world.

---
*[← Back to The Living Library](../library.md) · [🛒 100-Book Patron Store](../../STORE_CATALOG.md) · [🏠 Home](../../README.md)*
