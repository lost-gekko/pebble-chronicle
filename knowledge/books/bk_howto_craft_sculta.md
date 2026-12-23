# How-To Manual: Polyhedral 3D Sculpting with Sculta-Pipe

> **Discipline:** Skill Manual · **Status:** Ch. 0/3 · **How Unlocked:** Earned on Day 3: unlocked the 'craft_sculta' skill — received its How-To Manual on The…

## Chapter 1 — Sculta-Pipe Grammar: Pipe Syntax, Grounding & Materials

Sculta uses Forma-Pipe (Z-up, meters, watertight) — NOT Python and NOT JavaScript. NEVER write `import`, `from`, `def`, `let`, `const`, `;`, `//`, `{}`, `union()`, `circle()`, or `.method()` dot syntax; use `#` for comments only. EVERY transform and material MUST be piped with `|` AFTER the mesh: `name = primitive | op1 | op2 | mat("m", color=(r,g,b), metallic=0, roughness=0.5)`. NEVER put ops before the primitive (`align_z0(0) box(...)` is INVALID), NEVER call `align_z0(0)` or `mat(...)` standalone, and NEVER use `base_color=` (use `color=(r,g,b)`). Ground bases with `| align_z0(0)` and stack upper parts flush with `| on(base)` (pass ONLY the base variable name, NEVER coordinates or `z=`). Prefix hidden helper shapes or point lists with `_` so they are not exported. Valid syntax example: `pad = box(1.0, 1.0, 0.2) | align_z0(0) | mat("stone", color=(0.5,0.5,0.5), roughness=0.85)` and `post = cyl(0.15, 0.6, segs=16) | on(pad) | mat("oak", color=(0.4,0.25,0.15), roughness=0.8)`.

- **Study Question:** What syntax rules prevent parse errors in Sculta-Pipe?
- **Takeaway:** Always pipe ops left-to-right (`primitive | align_z0(0) | mat("m", color=(r,g,b))`), stack with `| on(base)` (name only), and never use `//`, `import`, `union()`, `base_color=`, or standalone `mat()`/`align_z0()`.

## Chapter 2 — Primitives, `gear()`, `shell()`, `radial()` & Connected Solids

Exact primitives: `box(sx,sy,sz)`, `cyl(r,h,segs=24,axis=z)`, `cone(r0,r1,h)`, `sphere(r)`, `torus(R,r)`, `pipe(ro,ri,h)`, `gear(z, m=, h=, bore=)`. Pipe ops: `| add(other)` (boolean union — NEVER `union()`), `| cut(_hole)`, `| bevel(top_rim, 0.04)`, `| shell(t, open_top=true)`, `| move(x,y,z)`, `| rot(rx,ry,rz)`, `| scale(sx,sy,sz)`, `| mirror(x)`, `| radial(n, r=radius)`. CRITICAL `shell()` rule: wall thickness `t` must be smaller than half the narrowest feature radius (for `shell(0.025, open_top=true)`, keep stem/foot radii `>= 0.06` so offset faces never invert). CRITICAL `radial()` rule: pipe the pillar mesh INTO `| radial(n, r=...)` (NEVER pass a mesh as a 3rd arg!), and join the copies into 1 connected solid with a touching ring (`_ring = torus(r, 0.09) | align_z0(z_top)` then `pillars = cyl(...) | on(base) | radial(n, r=...) | add(_ring) | mat(...)`) so `--critique` passes with zero `FLOATING_SHELL` warnings. For glowing parts, pass `emissive=(r,g,b)` inside `| mat("glow", color=(r,g,b), roughness=0.2, emissive=(r,g,b))`.

- **Study Question:** How do you use `gear`, `shell`, `add`, and `radial` cleanly with zero lint warnings?
- **Takeaway:** Use `| add()` (not `union()`), keep radii `>= 0.06` for `shell(0.025, open_top=true)`, pipe `cyl(...) | on(base) | radial(n, r=...) | add(_ring) | mat(...)`, and put `emissive=(r,g,b)` inside `| mat(...)`.

## Chapter 3 — Advanced Curves: `revolve()`, `extrude2d(..., holes=)` & `sweep(profile, bezier(...))`

Build lathe, holed, and curved forms using explicit `(x,y)` tuple point lists (there is NO `circle()` function in Forma-Pipe!). 1) Lathe vessels: `vase = revolve([(0.03,0.0),(0.14,0.0),(0.12,0.15),(0.18,0.32)], segs=24) | shell(0.02, open_top=true) | align_z0(0) | mat("clay", color=(0.7,0.4,0.3), roughness=0.75)` (keep every mid/upper radius `>= 2.5 * wall_thickness` so `shell()` never self-intersects!). 2) Holed plates without booleans: `_ring_out = [(-0.25,-0.25),(0.25,-0.25),(0.25,0.25),(-0.25,0.25)]`, `_cut_in = [(-0.08,-0.08),(0.08,-0.08),(0.08,0.08),(-0.08,0.08)]`, `washer = extrude2d(_ring_out, 0.0, 0.05, holes=[_cut_in]) | on(base) | mat(...)`. 3) Curved rails: `_diamond = [(0,-0.06),(0.06,0),(0,0.06),(-0.06,0)]`, `_rail = bezier([(0,0,0),(0.2,0.1,0.3),(-0.1,0.2,0.6)], segs=16)`, `handle = sweep(_diamond, _rail, scale_end=0.7, twist=45) | on(base) | mat(...)`.

- **Study Question:** How do you write valid `revolve`, `extrude2d(..., holes=)`, and `sweep(..., bezier(...))` calls in Sculta-Pipe?
- **Takeaway:** Use explicit `(x,y)` tuple lists (never `circle()`), keep `revolve` radii `>= 2.5 * thickness` when piping `| shell(...)`, pass `holes=[_inner_pts]` to `extrude2d`, and pipe `| on(base) | mat(...)`.

---
*[← Back to The Living Library](../library.md) · [🛒 100-Book Patron Store](../../STORE_CATALOG.md) · [🏠 Home](../../README.md)*
