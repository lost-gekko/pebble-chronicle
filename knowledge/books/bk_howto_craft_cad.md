# How-To Manual: Parametric 3D Solid Modeling in FreeCAD

> **Discipline:** Skill Manual · **Status:** Ch. 0/2 · **How Unlocked:** Earned on Day 18: unlocked the 'craft_cad' skill — received its How-To Manual on The…

## Chapter 1 — Ground-Anchored Primitives & .fuse()

Center your FreeCAD primitives around X=0, Y=0 with base Z=0, combine solids with .fuse(), and carve clean arches or windows with .cut() before assigning result_shape.

- **Study Question:** How do you combine and carve 3D solids cleanly in FreeCAD?
- **Takeaway:** Anchor primitives at Z=0, merge parts with .fuse(), subtract openings with .cut(), and assign result_shape.

## Chapter 2 — Checking Manifold Geometry & Proportions

Ensure overlapping parts actually touch before fusing so your exported .STL mesh stays solid, watertight, and properly scaled when placed in the 3D world.

- **Study Question:** Why should parts slightly overlap before calling .fuse() in FreeCAD?
- **Takeaway:** Slight overlap ensures a single connected, watertight solid mesh instead of disconnected floating pieces.

---
*[← Back to The Living Library](../library.md) · [🛒 100-Book Patron Store](../../STORE_CATALOG.md) · [🏠 Home](../../README.md)*
