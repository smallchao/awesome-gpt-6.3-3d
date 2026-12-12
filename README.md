<div align="center">

<img src="assets/banner.jpg" alt="Awesome GPT-6.3 3D Banner" width="100%" />

# 🧊 Awesome GPT-6.3 3D

**54+ curated 3D modeling prompts, autonomous Blender `bpy` render-loops, interactive Three.js WebGL worlds, parametric CAD (OpenSCAD / CadQuery), and spatial reasoning workflows for OpenAI's `GPT-6.3 Astra`.**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Cases](https://img.shields.io/badge/3D_Cases-54+-10B981?style=flat-square)](cases/prompts.json)
[![GitHub Stars](https://img.shields.io/github/stars/smallchao/awesome-gpt-6.3-3d?style=flat-square&color=FFD84D)](https://github.com/smallchao/awesome-gpt-6.3-3d/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/smallchao/awesome-gpt-6.3-3d?style=flat-square&color=00E5FF)](https://github.com/smallchao/awesome-gpt-6.3-3d/network/members)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)

**English** | [**简体中文**](README_CN.md)

[🎨 3D Visual Gallery](#-featured-3d-visual-gallery) • [🗂️ 54 Cases Index](#️-3d-case-library-index-54-curated-cases-across-9-categories) • [💻 Runnable 3D Code](#-runnable-3d-code-examples) • [🛠️ 3D Ecosystem](#️-ecosystem--open-source-3d-tools) • [🤝 Submit Case](https://github.com/smallchao/awesome-gpt-6.3-3d/issues/new?template=submit-3d-case.yml)

</div>

---

## ✨ Why GPT-6.3 Astra Changes 3D Modeling?

Released on **December 11, 2026**, **OpenAI GPT-6.3 Astra** brings a massive leap in **3D spatial reasoning, long-horizon agentic coding, and multimodal perception**—turning AI from a one-shot mesh guesser into a real **3D engineering & look-dev co-pilot**:

| 3D Workflow Pillar | How GPT-6.3 Astra Excels | Target Stack |
| :--- | :--- | :--- |
| **Persistent Mode Render Loops** | Writes 3D scripts, renders views, visually inspects defects, and iterates autonomously (up to 24h tasks) | Blender 4.x `bpy`, Cycles, CLI |
| **Interactive WebGL & Shaders** | At `max` / `ultra` reasoning effort, architects full 60fps 3D worlds, physics & custom GLSL shaders | Three.js, WebGL2, GLSL, WebGPU |
| **3D Engineering & CAD** | Upgraded 3D spatial understanding for parametric assemblies, tolerances, PCB clearances & 3D→2D drawings | CadQuery, OpenSCAD, STEP, DXF |
| **Native Video/Audio → 3D** | Uses native `video_read` & audio perception to reconstruct rooms, camera paths, and synced animations | `video_read`, Blender, Three.js |
| **Game Engine Pipelines** | Generates WFC dungeons, greedy-meshed voxels, URP HLSL shaders, and UE5/Godot automation scripts | Godot 4, Unity C#, Unreal 5 |

> 💡 **Developer Bonus:** All **54 curated 3D cases** are also stored as machine-readable JSON in [`cases/prompts.json`](cases/prompts.json) for automated benchmarks and coding agents!
> 🍌 Looking for 2D layered AI design & editable SVGs? Check out our sister repo: [**awesome-nano-banana-3**](https://github.com/smallchao/awesome-nano-banana-3)!

---

## 🎨 Featured 3D Visual Gallery

> *Click any showcase below to jump straight to its exact GPT-6.3 Astra prompt, settings, and runnable 3D script.*

<table>
  <tr>
    <td width="50%" align="center">
      <a href="#case-01">
        <img src="assets/cases/01-blender-procedural-city.jpg" alt="Blender Procedural Pavilion Wireframe and Cycles Render" width="100%" />
      </a>
      <br />
      <strong><a href="#case-01">Case 01 · Blender bpy Procedural Architecture</a></strong>
      <br />
      <sub>Quad wireframe topology + Cycles sunset reflections (<a href="examples/blender_procedural_pavilion.py">bpy script</a>)</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-07">
        <img src="assets/cases/02-threejs-interactive-world.jpg" alt="Three.js Interactive Orbital Station WebGL" width="100%" />
      </a>
      <br />
      <strong><a href="#case-07">Case 07 · Three.js Orbital Station &amp; GLSL</a></strong>
      <br />
      <sub>Interactive 60fps WebGL2 + Fresnel shader (<a href="examples/threejs_orbital_station.html">runnable HTML</a>)</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="#case-13">
        <img src="assets/cases/03-cad-mechanical-assembly.jpg" alt="Parametric Planetary Gearbox CAD Assembly" width="100%" />
      </a>
      <br />
      <strong><a href="#case-13">Case 13 · Parametric Planetary Gearbox CAD</a></strong>
      <br />
      <sub>Exploded assembly + 2D blueprint (<a href="examples/parametric_gearbox.scad">OpenSCAD code</a>)</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-19">
        <img src="assets/cases/04-voxel-isometric-diorama.jpg" alt="Tokyo Rooftop Cafe Isometric 3D Diorama" width="100%" />
      </a>
      <br />
      <strong><a href="#case-19">Case 19 · Sunset Tokyo Rooftop 3D Diorama</a></strong>
      <br />
      <sub>Isometric architectural storytelling with volumetric lighting</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="#case-25">
        <img src="assets/cases/05-glsl-shader-sculpt.jpg" alt="Raymarched GLSL Mobius Liquid Glass Sculpture" width="100%" />
      </a>
      <br />
      <strong><a href="#case-25">Case 25 · Raymarched GLSL Fractal Sculpture</a></strong>
      <br />
      <sub>SDF smooth blending + chromatic liquid-glass dispersion</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-31">
        <img src="assets/cases/06-pcb-enclosure-engineering.jpg" alt="Parametric PCB Electronics Enclosure CAD" width="100%" />
      </a>
      <br />
      <strong><a href="#case-31">Case 31 · PCB Enclosure &amp; Thermal Clearance</a></strong>
      <br />
      <sub>M3 standoffs, USB-C cutout &amp; STEP export (<a href="examples/cadquery_enclosure.py">CadQuery script</a>)</sub>
    </td>
  </tr>
</table>

---

## 🗂️ 3D Case Library Index (54 Curated Cases across 9 Categories)

| Category | Count | Focus |
| :--- | :---: | :--- |
| 🧱 **[1. Blender Python (bpy) & Self-Correcting Render Loops](#1-blender-bpy-agents)** | 6 cases | Autonomous Blender 4.x scripting, Cycles lighting, procedural geometry, and Persistent Mode render-inspect-fix agent loops. |
| 🌐 **[2. Interactive Three.js / WebGL & Custom GLSL Shaders](#2-threejs-webgl)** | 6 cases | Single-file 60fps interactive 3D web experiences, PBR worlds, physics sandboxes, and custom GLSL fragment/vertex shaders. |
| ⚙️ **[3. Parametric CAD (OpenSCAD / CadQuery / STEP)](#3-parametric-cad)** | 6 cases | Precision parametric mechanical assemblies, tolerances, involute gears, and manufacturing-ready STEP/STL exports. |
| 🏗️ **[4. Architecture, Interiors & Isometric 3D Dioramas](#4-architecture-dioramas)** | 6 cases | Miniature isometric dioramas, BIM-style parametric facades, urban blocks, and daylighting architectural studies. |
| 🎨 **[5. Procedural Materials, Geometry Nodes & Raymarched Art](#5-procedural-shaders-vfx)** | 6 cases | Mathematical 3D sculptures, SDF raymarching, Blender Geometry Nodes setups, and physically-based procedural shaders. |
| 🔬 **[6. Hardware, PCB Enclosures & 3D-to-2D Engineering](#6-hardware-pcb-engineering)** | 6 cases | Leverage GPT-6.3 Astra's upgraded 3D spatial engineering for PCB enclosures, clearance checks, and automated 2D technical drawings. |
| 🎮 **[7. Game Engines (Unity C# / Godot GDScript / Unreal)](#7-game-engines)** | 6 cases | Runtime procedural mesh generation, dungeon builders, stylized terrain shaders, and destructible props for major game engines. |
| 🎥 **[8. Spatial Reasoning: Video / Photo -> 3D Scene](#8-spatial-video-to-3d)** | 6 cases | Combine GPT-6.3 Astra's native `video_read` and 3D spatial reasoning to reconstruct rooms, props, and layouts from visual media. |
| 🖨️ **[9. 3D Printing & Functional Mechanical Parts](#9-3d-printing-functional)** | 6 cases | Support-free, print-in-place, and tolerance-tested 3D printable functional designs ready for Bambu, Prusa, and resin printers. |

---

<a id="1-blender-bpy-agents"></a>
## 🧱 1. Blender Python (bpy) & Self-Correcting Render Loops (6 Cases)

Autonomous Blender 4.x scripting, Cycles lighting, procedural geometry, and Persistent Mode render-inspect-fix agent loops.

<a id="case-01"></a>
<details open>
<summary><strong>Case 01: Procedural Brutalist Glass-and-Timber Japanese Pavilion</strong> &nbsp; <code>blender</code> <code>bpy</code> <code>architecture</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender 4.3 bpy + Cycles`
- **Runnable 3D Code:** [`examples/blender_procedural_pavilion.py`](examples/blender_procedural_pavilion.py)
```text
Write a self-contained Blender 4.x Python (bpy) script that builds a Japanese brutalist glass-and-timber courtyard pavilion over a reflecting koi pond. Include procedural cedar eave rafters, recessed architectural glass curtain walls, Principled BSDF materials, a golden-hour sun lamp, and Cycles camera framing. Render a test PNG and adjust camera height if any column clips the roof slab.
```
</details>

<a id="case-02"></a>
<details>
<summary><strong>Case 02: Persistent Mode Render-Inspect-Fix 3D Studio Loop</strong> &nbsp; <code>persistent-mode</code> <code>agent-loop</code> <code>blender</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `mode: Persistent Mode` · `engine: Blender CLI + Vision Loop`
```text
Act as an autonomous 3D look-dev artist in Persistent Mode. Step 1: Generate a bpy script for a mid-century espresso machine on a marble counter. Step 2: Render 4 views (front, 3/4, top, close-up) via `blender --background`. Step 3: Visually inspect each render for floating parts, inverted normals, or harsh shadows. Step 4: Patch the script and re-render until proportions, bevels, and brushed-steel reflections pass inspection.
```
</details>

<a id="case-03"></a>
<details>
<summary><strong>Case 03: Procedural Cyberpunk Neon Alleyway Generator</strong> &nbsp; <code>cyberpunk</code> <code>procedural-city</code> <code>blender</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Blender 4.3 bpy`
```text
Create a parameterized Blender bpy generator for a rainy cyberpunk alleyway. Expose variables for alley_length, building_floors, neon_sign_count, and puddle_roughness. Procedurally place AC units, hanging power cables via Bezier curves, emissive Kanji signboards, wet asphalt roughness noise maps, and volumetric fog.
```
</details>

<a id="case-04"></a>
<details>
<summary><strong>Case 04: Automated 3-Point Studio Product Turntable & Rig</strong> &nbsp; <code>turntable</code> <code>studio-lighting</code> <code>automation</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: medium` · `engine: Blender 4.3 bpy`
```text
Write a reusable Blender Python script that imports any GLB/OBJ mesh, centers its bounding box on a seamless studio cyclorama, sets up physically calibrated 3-point softbox area lights, and keyframes a smooth 240-frame 360-degree camera orbit with depth-of-field locked to the object centroid.
```
</details>

<a id="case-05"></a>
<details>
<summary><strong>Case 05: Auto-Rigged Mechanical Articulated Robot Arm</strong> &nbsp; <code>rigging</code> <code>ik-armature</code> <code>robotics</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender 4.3 bpy + IK Rig`
```text
Generate a Blender bpy script that models a 6-DOF industrial robotic arm with chamfered servo housings, hydraulic pistons, and cable routing, then automatically creates an Armature with IK constraints, rotation limits per joint, and a pick-and-place animation cycle.
```
</details>

<a id="case-06"></a>
<details>
<summary><strong>Case 06: Procedural Spiral Gothic Cathedral Vaulting</strong> &nbsp; <code>bmesh</code> <code>gothic</code> <code>procedural-mesh</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Blender 4.3 bmesh`
```text
Using Blender's `bmesh` API, procedurally construct a Gothic cathedral nave bay with pointed rib vaults, clustered limestone columns, stained-glass rose window mullions, and volumetric god-rays streaming through colored glass shaders.
```
</details>

---

<a id="2-threejs-webgl"></a>
## 🌐 2. Interactive Three.js / WebGL & Custom GLSL Shaders (6 Cases)

Single-file 60fps interactive 3D web experiences, PBR worlds, physics sandboxes, and custom GLSL fragment/vertex shaders.

<a id="case-07"></a>
<details open>
<summary><strong>Case 07: Interactive Orbital Space Station + Fresnel Planet</strong> &nbsp; <code>threejs</code> <code>webgl</code> <code>glsl</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Three.js r170 + GLSL`
- **Runnable 3D Code:** [`examples/threejs_orbital_station.html`](examples/threejs_orbital_station.html)
```text
Build a self-contained single-file Three.js WebGL2 interactive scene featuring a rotating torus orbital space station with solar arrays, a starfield, OrbitControls, ACESFilmic tone mapping, and a planet wrapped in a custom GLSL additive Fresnel atmospheric scattering shader.
```
</details>

<a id="case-08"></a>
<details>
<summary><strong>Case 08: Interactive 3D Car Configurator with Real-Time Paint & HDRI</strong> &nbsp; <code>configurator</code> <code>pbr</code> <code>clearcoat</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Three.js + PBR Clearcoat`
```text
Create a Three.js interactive vehicle configurator using `MeshPhysicalMaterial` with clearcoat, metallic flake normal maps, procedural studio PMREM environment lighting, smooth camera preset transitions (Exterior, Interior, Wheel Close-up), and a sleek glassmorphic UI panel for live paint & rim customization.
```
</details>

<a id="case-09"></a>
<details>
<summary><strong>Case 09: Real-Time Gerstner Wave Ocean & Floating Buoy Physics</strong> &nbsp; <code>ocean-shader</code> <code>gerstner-waves</code> <code>physics</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Three.js + Custom Vertex GLSL`
```text
Implement a real-time ocean simulation in Three.js using 4-octave Gerstner wave displacement in a custom GLSL vertex shader, foam crest masking, sun specular glints, and CPU-synchronized wave height sampling so a 3D lighthouse buoy bobs and tilts physically with the swells.
```
</details>

<a id="case-10"></a>
<details>
<summary><strong>Case 10: WebGL Instanced 100,000-Blade Wind-Swept Grass Meadow</strong> &nbsp; <code>instancing</code> <code>foliage</code> <code>performance</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Three.js InstancedMesh`
```text
Build a 60fps Three.js rolling hill meadow rendering 100,000 curved grass blades via `InstancedMesh` and custom vertex shader wind curl-noise. Add interactive mouse-raycast grass parting so blades bend smoothly away from the cursor with subtle subsurface scattering.
```
</details>

<a id="case-11"></a>
<details>
<summary><strong>Case 11: Interactive 3D Solar System & Keplerian Orbit Simulator</strong> &nbsp; <code>astronomy</code> <code>simulation</code> <code>education</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Three.js + CSS2DRenderer`
```text
Create an accurate interactive 3D solar system in Three.js with elliptical Keplerian orbits, axial tilts, procedural Saturn ring alpha texture, clickable planet focus transitions, time-dilation slider, and floating HTML telemetry labels.
```
</details>

<a id="case-12"></a>
<details>
<summary><strong>Case 12: Audio-Reactive 3D Particle Nebulae & Bloom Post-Processing</strong> &nbsp; <code>audio-reactive</code> <code>particles</code> <code>bloom</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Three.js + Web Audio API`
```text
Build a Three.js GPU curl-noise particle nebula (50,000 points) driven by Web Audio API FFT frequency bands (bass pulse, mid swirl, treble shimmer) with `EffectComposer` + `UnrealBloomPass` and a fallback synthesized ambient oscillator so it works immediately without external MP3s.
```
</details>

---

<a id="3-parametric-cad"></a>
## ⚙️ 3. Parametric CAD (OpenSCAD / CadQuery / STEP) (6 Cases)

Precision parametric mechanical assemblies, tolerances, involute gears, and manufacturing-ready STEP/STL exports.

<a id="case-13"></a>
<details open>
<summary><strong>Case 13: Parametric Planetary Gearbox Assembly (OpenSCAD)</strong> &nbsp; <code>openscad</code> <code>planetary-gear</code> <code>parametric-cad</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: OpenSCAD / STEP`
- **Runnable 3D Code:** [`examples/parametric_gearbox.scad`](examples/parametric_gearbox.scad)
```text
Write a fully parametric OpenSCAD model of a 3-planet planetary gearbox where sun_teeth, planet_teeth, module_m, gear_height, and 3D-printing radial clearance are configurable top-level variables. Enforce the geometric meshing constraint `ring_teeth = sun_teeth + 2 * planet_teeth` and output separated printable STLs.
```
</details>

<a id="case-14"></a>
<details>
<summary><strong>Case 14: CadQuery Compliant Mechanism Print-in-Place Gripper</strong> &nbsp; <code>cadquery</code> <code>compliant-mechanism</code> <code>robotics</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: CadQuery Python`
```text
Design a monolithic compliant-mechanism pincer gripper in CadQuery Python with living-hinge flexures (1.2mm thickness, 6mm fillet reliefs) engineered for PETG 3D printing. Include parametric jaw opening angle and export both STEP and high-res STL.
```
</details>

<a id="case-15"></a>
<details>
<summary><strong>Case 15: Parametric Ergonomic Split Mechanical Keyboard Case</strong> &nbsp; <code>keyboard</code> <code>cnc</code> <code>cadquery</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: CadQuery Python`
```text
Generate a CadQuery script for a 5-degree tented split 60% mechanical keyboard aluminum case with 14mm x 14mm MX switch plate cutouts, USB-C daughterboard cavity, M2.5 brass heat-set insert bosses, and recessed silicone feet pockets.
```
</details>

<a id="case-16"></a>
<details>
<summary><strong>Case 16: Helical Turbocharger Impeller Blade Geometry</strong> &nbsp; <code>aerospace</code> <code>impeller</code> <code>loft-surface</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: ultra` · `engine: CadQuery Loft / Sweep`
```text
Using CadQuery multi-section lofted splines, model a 9-blade curved centrifugal compressor impeller with hub fillet transitions, balanced shaft keyway bore, and parametric inlet/outlet blade twist angles, exporting a watertight STEP solid.
```
</details>

<a id="case-17"></a>
<details>
<summary><strong>Case 17: Modular Gridfinity Desk Organizer System Generator</strong> &nbsp; <code>gridfinity</code> <code>openscad</code> <code>3d-printing</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: OpenSCAD`
```text
Build an OpenSCAD Gridfinity-compatible modular bin generator supporting arbitrary X*Y grid units (42mm pitch), stacking lip profile, 6x2mm neodymium magnet pockets, optional finger-scoop front wall, and custom internal divider compartments.
```
</details>

<a id="case-18"></a>
<details>
<summary><strong>Case 18: Parametric Cycloidal Drive Reducer (Zero-Backlash)</strong> &nbsp; <code>cycloidal-drive</code> <code>robotics</code> <code>math-cad</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: ultra` · `engine: CadQuery Python`
```text
Write a CadQuery Python script that computes the exact epitrochoid profile for an N:1 cycloidal disk reducer with eccentric cam, outer ring pins, and output roller holes, parameterized by reduction_ratio, pin_circle_radius, and eccentricity.
```
</details>

---

<a id="4-architecture-dioramas"></a>
## 🏗️ 4. Architecture, Interiors & Isometric 3D Dioramas (6 Cases)

Miniature isometric dioramas, BIM-style parametric facades, urban blocks, and daylighting architectural studies.

<a id="case-19"></a>
<details open>
<summary><strong>Case 19: Sunset Tokyo Rooftop Garden Café & Elevated Train Diorama</strong> &nbsp; <code>diorama</code> <code>isometric</code> <code>tokyo</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender 4.3 bpy + Cycles`
```text
Create a Blender bpy script for a 10m x 10m floating isometric architectural diorama of a Tokyo rooftop garden café beside a miniature elevated commuter rail viaduct. Include procedural wooden pergola, warm emissive paper lanterns, cherry blossom tree instancing, a sleek commuter train car on rails, and golden sunset lighting.
```
</details>

<a id="case-20"></a>
<details>
<summary><strong>Case 20: Parametric Twisting Skyscraper Facade (Zaha-Style)</strong> &nbsp; <code>parametric-architecture</code> <code>skyscraper</code> <code>diagrid</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Blender bpy / Rhino Python`
```text
Generate a parametric 45-story twisting skyscraper in Blender Python where each floor plate rotates by 2.5 degrees and tapers subtly along a sine curve. Automatically generate structural diagrid exoskeleton mullions, recessed curtain glazing, and sky-garden setback terraces every 12 floors.
```
</details>

<a id="case-21"></a>
<details>
<summary><strong>Case 21: 2D Floorplan JSON -> Full 3D Walkable Apartment</strong> &nbsp; <code>floorplan-to-3d</code> <code>archviz</code> <code>glb</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Three.js / Blender bpy`
```text
Write a Python pipeline that parses a 2D architectural floorplan JSON (wall segments, door swings, window sills, room labels) and extrudes a clean 3D apartment model with baseboards, mitered wall corners, recessed window glazing, ceiling coves, and first-person WASD walkthrough export to GLB.
```
</details>

<a id="case-22"></a>
<details>
<summary><strong>Case 22: Geodesic Dome Botanical Conservatory Structure</strong> &nbsp; <code>geodesic-dome</code> <code>structural-engineering</code> <code>bmesh</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender bmesh`
```text
Procedurally construct a Frequency-4 icosahedral geodesic dome conservatory using Blender `bmesh`. Separate triangular aluminum strut frames, hexagonal node connectors, low-iron glass panels, and raised stone planter beds inside.
```
</details>

<a id="case-23"></a>
<details>
<summary><strong>Case 23: Scandinavian Timber Cabin Interior Daylight Study</strong> &nbsp; <code>interior-design</code> <code>nishita-sky</code> <code>cycles</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender Cycles`
```text
Build a minimalist Nordic A-frame timber cabin interior in Blender bpy featuring exposed Douglas-fir rafters, a suspended black steel fireplace, panoramic gable glass wall, procedural woven wool rug, and physical Nishita sky daylighting at 16:30 winter latitude.
```
</details>

<a id="case-24"></a>
<details>
<summary><strong>Case 24: Procedural Mediterranean Hilltop Village Blockout</strong> &nbsp; <code>urban-generation</code> <code>terrain</code> <code>procedural</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Blender bpy + Terrain Noise`
```text
Generate a procedural Santorini-inspired coastal hillside village in Blender: sculpt a terraced cliff terrain mesh, scatter whitewashed cubic dwellings aligned to slope contours without overlapping, add cobalt domed chapels, winding stone staircases, and ocean horizon plane.
```
</details>

---

<a id="5-procedural-shaders-vfx"></a>
## 🎨 5. Procedural Materials, Geometry Nodes & Raymarched Art (6 Cases)

Mathematical 3D sculptures, SDF raymarching, Blender Geometry Nodes setups, and physically-based procedural shaders.

<a id="case-25"></a>
<details open>
<summary><strong>Case 25: Iridescent Liquid-Glass Möbius Fractal 3D Sculpture</strong> &nbsp; <code>raymarching</code> <code>sdf</code> <code>glsl</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: GLSL Raymarching / Blender`
```text
Write a WebGL2 fragment shader + Three.js wrapper that raymarches a twisted iridescent Möbius fractal sculpture using smooth-minimum SDF blending, chromatic dispersion glass refraction, Fresnel emerald-violet rim glow, and interactive camera orbit.
```
</details>

<a id="case-26"></a>
<details>
<summary><strong>Case 26: Blender Geometry Nodes Procedural Ivy & Vine Growth</strong> &nbsp; <code>geometry-nodes</code> <code>procedural-foliage</code> <code>blender</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Blender 4.3 Geometry Nodes`
```text
Write a bpy script that constructs a complete Geometry Nodes modifier tree causing procedural ivy vines to crawl across any target mesh surface via shortest-edge paths, tapering stem radius from root to tip and instancing randomized heart-shaped leaves aligned to surface normals.
```
</details>

<a id="case-27"></a>
<details>
<summary><strong>Case 27: Procedural Damascus Steel & Brushed Titanium Shader Node Tree</strong> &nbsp; <code>shader-nodes</code> <code>procedural-pbr</code> <code>materials</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender Shader Nodes`
```text
Generate a Blender Python script building a 100% procedural Cycles Shader Node group for etched Damascus steel: layer distorted Wave + Musgrave textures into metallic roughness, bump micro-relief, and subtle anisotropic highlights with exposed `Wave_Scale` and `Etch_Depth` inputs.
```
</details>

<a id="case-28"></a>
<details>
<summary><strong>Case 28: Voronoi Shatter & Rigid-Body Destruction Simulation</strong> &nbsp; <code>destruction</code> <code>voronoi</code> <code>rigid-body</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender bpy + Rigid Body`
```text
Write a Blender bpy script that fractures a marble statue pedestal into 60 Voronoi shards with distinct rough interior fracture material, assigns Rigid Body physics with mass proportional to shard volume, and launches a high-velocity steel sphere to trigger slow-motion destruction.
```
</details>

<a id="case-29"></a>
<details>
<summary><strong>Case 29: Mathematical Minimal Surface (Gyroid & Klein Bottle) Mesh</strong> &nbsp; <code>gyroid</code> <code>minimal-surface</code> <code>marching-cubes</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Python Marching Cubes / Blender`
```text
Generate a Python script using marching cubes (`scikit-image` or Blender `bmesh`) to create a watertight, manifold Gyroid triply-periodic minimal surface cube (`sin(x)cos(y) + sin(y)cos(z) + sin(z)cos(x) = 0`) with configurable wall thickness for resin 3D printing.
```
</details>

<a id="case-30"></a>
<details>
<summary><strong>Case 30: Procedural Volumetric Cloudscape & God-Ray Atmosphere</strong> &nbsp; <code>volumetric-clouds</code> <code>atmosphere</code> <code>cycles</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender Cycles Volume`
```text
Create a Blender Python setup for a realistic sunset cumulus cloudscape using 3D Worley + Perlin noise driving a `Principled Volume` shader with forward Henyey-Greenstein scattering anisotropy (0.65) and multi-bounce Cycles volume settings.
```
</details>

---

<a id="6-hardware-pcb-engineering"></a>
## 🔬 6. Hardware, PCB Enclosures & 3D-to-2D Engineering (6 Cases)

Leverage GPT-6.3 Astra's upgraded 3D spatial engineering for PCB enclosures, clearance checks, and automated 2D technical drawings.

<a id="case-31"></a>
<details open>
<summary><strong>Case 31: Parametric PCB Electronics Enclosure with Standoffs & USB-C</strong> &nbsp; <code>pcb-enclosure</code> <code>cadquery</code> <code>hardware</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: CadQuery Python + STEP`
- **Runnable 3D Code:** [`examples/cadquery_enclosure.py`](examples/cadquery_enclosure.py)
```text
Write a CadQuery Python script that generates a sleek filleted electronics enclosure for a 80x48mm PCB, including 4 internal M3 mounting standoffs, a precision USB-C front slot aligned to PCB top height + 3mm, snap-fit lid lip, and STEP + STL export.
```
</details>

<a id="case-32"></a>
<details>
<summary><strong>Case 32: 3D STEP Assembly -> 2D Orthographic Technical Drawing (DXF/SVG)</strong> &nbsp; <code>3d-to-2d</code> <code>technical-drawing</code> <code>dxf</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: CadQuery / ezdxf`
```text
Build a Python utility that loads any 3D STEP mechanical part, projects Front, Top, Right, and Isometric hidden-line views onto an ISO A3 title-block sheet, computes overall bounding dimensions + hole diameters, and exports a clean 2D engineering drawing in SVG and DXF.
```
</details>

<a id="case-33"></a>
<details>
<summary><strong>Case 33: Extruded Aluminum Heatsink Fin Array Thermal Optimization</strong> &nbsp; <code>heatsink</code> <code>thermal</code> <code>cnc</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: CadQuery Python`
```text
Model a parametric CNC/extruded aluminum heatsink in CadQuery for a 40x40mm SoC package: optimize fin count, fin pitch, and baseplate thickness for natural convection, add M3 spring-screw mounting ears, and report total surface area in cm².
```
</details>

<a id="case-34"></a>
<details>
<summary><strong>Case 34: KiCad PCB Board Outline + Component Keep-Out 3D Validator</strong> &nbsp; <code>pcb</code> <code>clearance-check</code> <code>trimesh</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Python + trimesh`
```text
Write a Python script using `trimesh` that loads a PCB 3D STEP/STL export and a custom enclosure shell, performs boolean collision detection to flag any tall capacitors or headers violating a 1.5mm vertical clearance margin, and outputs an annotated collision report.
```
</details>

<a id="case-35"></a>
<details>
<summary><strong>Case 35: Snap-Fit Handheld IoT Sensor Shell with Acoustic Grille</strong> &nbsp; <code>iot</code> <code>snap-fit</code> <code>industrial-design</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: CadQuery Python`
```text
Design a two-part ergonomic pebble-shaped handheld IoT air-quality monitor shell in CadQuery with cantilever snap-fit hooks, OLED display window recess, hex-pattern intake ventilation grille, and internal LiPo battery retention ribs.
```
</details>

<a id="case-36"></a>
<details>
<summary><strong>Case 36: Parametric Drone Quadcopter Carbon-Fiber Frame Plate</strong> &nbsp; <code>drone</code> <code>carbon-fiber</code> <code>cnc</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: CadQuery / DXF`
```text
Generate a 5-inch FPV quadcopter X-frame bottom plate in CadQuery with weight-reducing truss pockets, standard 30.5x30.5mm flight-controller stack holes, 16x16mm brushless motor mounts, and 2D DXF export ready for CNC carbon-fiber cutting.
```
</details>

---

<a id="7-game-engines"></a>
## 🎮 7. Game Engines (Unity C# / Godot GDScript / Unreal) (6 Cases)

Runtime procedural mesh generation, dungeon builders, stylized terrain shaders, and destructible props for major game engines.

<a id="case-37"></a>
<details open>
<summary><strong>Case 37: Godot 4 Wave Function Collapse 3D Modular Dungeon</strong> &nbsp; <code>godot4</code> <code>wfc</code> <code>procedural-dungeon</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Godot 4 GDScript + GridMap`
```text
Implement a 3D Wave Function Collapse (WFC) dungeon generator in Godot 4 GDScript using a `GridMap` of modular corridor, corner, T-junction, and vaulted-room tiles with socket adjacency rules, automatic torchlight spawning, and navigation mesh baking.
```
</details>

<a id="case-38"></a>
<details>
<summary><strong>Case 38: Unity C# Runtime Low-Poly Island Terrain & Biome Generator</strong> &nbsp; <code>unity</code> <code>csharp</code> <code>terrain-generation</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Unity C# Mesh API`
```text
Write a Unity C# `MonoBehaviour` that procedurally builds a flat-shaded low-poly archipelago mesh using radial falloff + fBm Simplex noise, assigns vertex colors by elevation (sand, grass, cliff rock, snow peak), generates a MeshCollider, and scatters pine trees.
```
</details>

<a id="case-39"></a>
<details>
<summary><strong>Case 39: Procedural 3D Space-Ship Hull Kitbasher (Godot / Three.js)</strong> &nbsp; <code>spaceship</code> <code>kitbash</code> <code>procedural-assets</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender bpy -> GLB`
```text
Create a seed-based sci-fi starship generator in Blender Python that mirrors procedural fuselage extrusions, wing pylons, engine thruster bells, greeble panel plates, and cockpit canopies along the X-axis, exporting game-ready UV-unwrapped GLB assets.
```
</details>

<a id="case-40"></a>
<details>
<summary><strong>Case 40: Unity Stylized Toon Water & Shoreline Foam HLSL Shader</strong> &nbsp; <code>hlsl</code> <code>urp</code> <code>toon-water</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Unity URP HLSL`
```text
Write a clean Unity URP HLSL shader for stylized Zelda/Wind-Waker water featuring depth-buffer shoreline foam intersection, scrolling Voronoi surface caustics, shallow-to-deep color gradient, and vertex wave bobbing.
```
</details>

<a id="case-41"></a>
<details>
<summary><strong>Case 41: Godot 4 Real-Time Voxel Chunk World with Greedy Meshing</strong> &nbsp; <code>voxel</code> <code>greedy-meshing</code> <code>godot4</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Godot 4 C# / GDScript`
```text
Implement a 16x16x16 voxel chunk renderer in Godot 4 using `SurfaceTool` and Greedy Meshing to merge coplanar adjacent faces, dramatically cutting vertex count while supporting live click-to-dig and block-placement collision updates.
```
</details>

<a id="case-42"></a>
<details>
<summary><strong>Case 42: Unreal Engine 5 Python Automated LOD & Nanite Asset Pipeline</strong> &nbsp; <code>unreal-engine</code> <code>ue5</code> <code>nanite</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: UE5 Python API`
```text
Write an Unreal Engine 5 Editor Python script that batch-imports FBX/GLB 3D props from a watch folder, enables Nanite where triangle count > 10k, assigns master PBR material instances by naming convention, generates convex collision hulls, and saves organized content folders.
```
</details>

---

<a id="8-spatial-video-to-3d"></a>
## 🎥 8. Spatial Reasoning: Video / Photo -> 3D Scene (6 Cases)

Combine GPT-6.3 Astra's native `video_read` and 3D spatial reasoning to reconstruct rooms, props, and layouts from visual media.

<a id="case-43"></a>
<details open>
<summary><strong>Case 43: Room Walkthrough Video -> Editable 3D Blender Layout</strong> &nbsp; <code>video_read</code> <code>spatial-reasoning</code> <code>room-scan</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `tool: video_read` · `engine: Blender 4.3 bpy`
```text
Use `video_read` to inspect this 20-second smartphone room walkthrough video. Estimate room dimensions, window/door positions, furniture bounding boxes, and dominant material colors, then output a clean Blender Python script that reconstructs the 3D room layout accurately to scale.
```
</details>

<a id="case-44"></a>
<details>
<summary><strong>Case 44: Product Reference Photo -> Parametric 3D CAD Replica</strong> &nbsp; <code>photo-to-cad</code> <code>reverse-engineering</code> <code>cadquery</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: CadQuery Python`
```text
Analyze the attached front and side photos of this minimalist desk lamp. Infer exact proportional ratios, base diameter, gooseneck bend radius, and lampshade frustum angle, then write a parametric CadQuery script recreating the lamp ready for rendering or prototyping.
```
</details>

<a id="case-45"></a>
<details>
<summary><strong>Case 45: Hand-Drawn Architectural Sketch -> 3D Massing Model</strong> &nbsp; <code>sketch-to-3d</code> <code>architecture</code> <code>massing</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender bpy`
```text
Interpret this hand-drawn napkin perspective sketch of a hillside café. Reconstruct its 3D architectural massing in Blender bpy with terraced decks, cantilevered roof overhangs, glazing bays, and render 3 sun-angle shadow studies (9 AM, 12 PM, 4 PM).
```
</details>

<a id="case-46"></a>
<details>
<summary><strong>Case 46: Video Motion Clip -> 3D Camera Path & Keyframe Export</strong> &nbsp; <code>camera-tracking</code> <code>video_read</code> <code>cinematography</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `tool: video_read` · `engine: Blender / Three.js`
```text
Inspect this cinematic drone fly-through video with `video_read`, estimate the camera's focal length, arc trajectory, pitch easing, and speed ramp, and export a matching Three.js `CatmullRomCurve3` + Blender camera keyframe script.
```
</details>

<a id="case-47"></a>
<details>
<summary><strong>Case 47: Patent Blueprint Diagram -> Interactive 3D Exploded View</strong> &nbsp; <code>patent-to-3d</code> <code>exploded-view</code> <code>threejs</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: ultra` · `engine: Three.js HTML`
```text
Parse this vintage mechanical patent drawing (numbered parts 1–12), reconstruct each component as clean procedural 3D geometry in Three.js, and include an interactive 'Explode Assembly' slider with numbered leader-line annotations matching the patent.
```
</details>

<a id="case-48"></a>
<details>
<summary><strong>Case 48: Audio Foley Description -> Synchronized 3D Physics Animation</strong> &nbsp; <code>native-audio</code> <code>clockwork</code> <code>animation-sync</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `mode: Native Audio + bpy` · `engine: Blender 4.3 bpy`
```text
Listen natively to the attached rhythmic clockwork audio clip, detect exact beat timestamps of ticks, chimes, and gear ratchets, and generate a Blender bpy keyframe script driving an ornate 3D steampunk escapement mechanism synchronized frame-for-frame to the audio.
```
</details>

---

<a id="9-3d-printing-functional"></a>
## 🖨️ 9. 3D Printing & Functional Mechanical Parts (6 Cases)

Support-free, print-in-place, and tolerance-tested 3D printable functional designs ready for Bambu, Prusa, and resin printers.

<a id="case-49"></a>
<details open>
<summary><strong>Case 49: Print-in-Place Articulated Cable Chain (Zero Supports)</strong> &nbsp; <code>print-in-place</code> <code>fdm</code> <code>openscad</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: OpenSCAD / FDM 0.2mm`
```text
Generate a print-in-place articulated drag cable chain in OpenSCAD with 0.35mm hinge clearance, 45-degree max bend stops, snap-open top cable retaining clips, and 45-degree overhang chamfers so it prints flat on an FDM bed with zero supports.
```
</details>

<a id="case-50"></a>
<details>
<summary><strong>Case 50: Parametric Under-Desk Headphone & USB-Hub Mount</strong> &nbsp; <code>desk-setup</code> <code>clamp</code> <code>cadquery</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: CadQuery Python`
```text
Design a heavy-duty parametric under-desk clamp in CadQuery with configurable desk_thickness (18–45mm), printable M10 trapezoidal clamp screw, curved padded-friendly headphone cradle, and side slot sized for a specific USB-C hub.
```
</details>

<a id="case-51"></a>
<details>
<summary><strong>Case 51: Parametric Thread & Knurled Cap Watertight Container</strong> &nbsp; <code>screw-threads</code> <code>knurling</code> <code>openscad</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: OpenSCAD`
```text
Create a parametric cylindrical travel pill/SD-card capsule in OpenSCAD featuring diamond-knurled exterior grip, 3D-printer-friendly 45-degree trapezoidal screw threads with 0.3mm tolerance offset, and an O-ring groove seat.
```
</details>

<a id="case-52"></a>
<details>
<summary><strong>Case 52: Voronoi-Perforated Lightweight Ergonomic Mouse Shell</strong> &nbsp; <code>ergonomics</code> <code>voronoi</code> <code>lightweight</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Blender bpy / CadQuery`
```text
Generate an ultralight 3D-printable gaming mouse top shell with an organic curved ergonomic loft, Voronoi honeycomb weight-reduction cutouts away from primary finger contact zones, and clean internal screw bosses for a standard wireless PCB.
```
</details>

<a id="case-53"></a>
<details>
<summary><strong>Case 53: Parametric Camera Lens Filter Stack & Cap Holder</strong> &nbsp; <code>photography</code> <code>bayonet-lock</code> <code>cadquery</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: CadQuery Python`
```text
Build a CadQuery script generating a compact stackable camera ND-filter organizer parameterized by filter_diameter (52mm, 67mm, 77mm, 82mm) and slot_count, with soft-entry chamfers and quarter-turn bayonet locking lid.
```
</details>

<a id="case-54"></a>
<details>
<summary><strong>Case 54: Self-Watering Geometric Spiral Planter Pot (Vase Mode)</strong> &nbsp; <code>vase-mode</code> <code>planter</code> <code>home-decor</code></summary>

- **Recommended Settings:** `model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: OpenSCAD`
```text
Create a two-part self-watering geometric fluted spiral planter in OpenSCAD optimized for single-wall Vase Mode printing (0.8mm nozzle), including a snap-in lower water reservoir, cotton-wick drainage cone, and side fill spout.
```
</details>


---

## 💻 Runnable 3D Code Examples

Try these ready-to-run 3D files included directly in this repository:

| File | Engine / Language | How to Run |
| :--- | :--- | :--- |
| [`examples/threejs_orbital_station.html`](examples/threejs_orbital_station.html) | Three.js r170 + GLSL | Open directly in any modern browser (zero build step!) |
| [`examples/blender_procedural_pavilion.py`](examples/blender_procedural_pavilion.py) | Blender 4.x Python (`bpy`) | `blender --background --python examples/blender_procedural_pavilion.py` |
| [`examples/parametric_gearbox.scad`](examples/parametric_gearbox.scad) | OpenSCAD | Open in OpenSCAD -> F5 Preview / F6 Render STL |
| [`examples/cadquery_enclosure.py`](examples/cadquery_enclosure.py) | CadQuery Python | `pip install cadquery && python examples/cadquery_enclosure.py` |

---

## 🛠️ Ecosystem & Open-Source 3D Tools

### Core 3D Engines & Code-CAD Frameworks
- [Blender](https://www.blender.org/) — Open-source 3D creation suite with full Python (`bpy`) & Geometry Nodes automation.
- [Three.js](https://threejs.org/) — The standard WebGL / WebGPU 3D library for interactive browser scenes.
- [CadQuery](https://github.com/CadQuery/cadquery) — Python parametric B-Rep CAD framework exporting industrial STEP/STL.
- [OpenSCAD](https://openscad.org/) — The programmers' solid 3D CAD modeller.
- [Godot Engine](https://godotengine.org/) — Open-source 3D game engine with clean GDScript/C# procedural mesh APIs.

### AI 3D & MCP Integrations
- [BlenderMCP](https://github.com/ahujasid/blender-mcp) — Connect AI agents directly to live Blender sessions via Model Context Protocol.
- [OpenAI GPT-6.3 Astra Docs](https://platform.openai.com/docs) — API reference for Persistent Mode, `video_read`, and reasoning effort controls.
- [smallchao/awesome-nano-banana-3](https://github.com/smallchao/awesome-nano-banana-3) — Sister curated library: 54+ Nano Banana 3 layered image, SVG & 8K workflows.

---

## 🤝 Contributing

Built something wild in 3D with GPT-6.3 Astra?
- **No Git needed:** Submit via our [**1-Click 3D Showcase Form**](https://github.com/smallchao/awesome-gpt-6.3-3d/issues/new?template=submit-3d-case.yml)
- **PRs welcome:** Check [`CONTRIBUTING.md`](CONTRIBUTING.md) and get credited alongside your showcase!

---

## 📈 Star History

<a href="https://star-history.com/#smallchao/awesome-gpt-6.3-3d&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=smallchao/awesome-gpt-6.3-3d&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=smallchao/awesome-gpt-6.3-3d&type=Date" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=smallchao/awesome-gpt-6.3-3d&type=Date" />
 </picture>
</a>

---

<div align="center">

### ⭐ If this 54+ 3D modeling library inspired your next build, please drop a **Star**!

Maintained with 🧊 by [**@smallchao**](https://github.com/smallchao) · Also check out [**awesome-nano-banana-3**](https://github.com/smallchao/awesome-nano-banana-3).

</div>
