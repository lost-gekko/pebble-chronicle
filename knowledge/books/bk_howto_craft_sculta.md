# How-To Manual: Polyhedral 3D Sculpting with Sculta-Pipe

> **Discipline:** Skill Manual · **Status:** Ch. 0/3 · **How Unlocked:** Earned on Day 3: unlocked the 'craft_sculta' skill — received its How-To Manual on The…

## Chapter 1 — Sculta-Pipe Basics: Primitives, `align_z0(0)` & `on()`

Sculta uses a fast Z-up pipe language: assign named parts with `box(sx,sy,sz)`, `cyl(r,h)`, `cone(r0,r1,h)`, `sphere(r)`, `torus(R,r)`, or `gear(z,m=,h=,bore=)`. Ground the base with `| align_z0(0)` and stack upper pieces cleanly with `| on(base)` so nothing floats.

- **Study Question:** How do you ground and stack parts flush in Sculta-Pipe?
- **Takeaway:** Anchor the base with `| align_z0(0)` and place upper parts directly atop it with `| on(base)`.

## Chapter 2 — Bevels, Boolean `cut()`, `shell()` & Symmetry

Soften hard boxes with `| bevel(top_rim, 0.05)`, carve stone archways using `| cut(_opening)` (prefix temporary cutter shapes with `_` so they stay hidden), hollow bowls with `| shell(0.03, open_top=true)`, and build 4-pillar halls fast with `| mirror(x) | mirror(y)` or `| radial(6, r=0.8)`.

- **Study Question:** Why should helper boolean cutters in Sculta-Pipe start with an underscore like `_door`?
- **Takeaway:** Underscore-prefixed variables are local helpers and are not exported as solid parts in the final `--scene` `.glb`.

## Chapter 3 — Multi-Material PBR & Watertight `--strict` Meshes

Finish every visible part with `| mat("name", color=(r,g,b), metallic=0.0..1.0, roughness=0.0..1.0)` and optional `emissive=(r,g,b)` for glowing braziers, runes, or lanterns. Sculta enforces watertight manifold checks in milliseconds and exports ready-to-place `.glb` models.

- **Study Question:** How do you make a rune or firebowl glow in a Sculta `.glb` model?
- **Takeaway:** Pass an `emissive=(r, g, b)` tuple inside `| mat(...)` alongside base color, metallic, and roughness.

---
*[← Back to The Living Library](../library.md) · [🛒 100-Book Patron Store](../../STORE_CATALOG.md) · [🏠 Home](../../README.md)*
