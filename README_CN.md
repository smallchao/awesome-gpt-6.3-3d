<div align="center">

<img src="assets/banner.jpg" alt="Awesome GPT-6.3 3D Banner" width="100%" />

# 🧊 Awesome GPT-6.3 3D

**全网精选 54+ OpenAI `GPT-6.3 Astra` 3D 建模案例、Blender 自动化渲染闭环、Three.js 交互场景、参数化 CAD（OpenSCAD / CadQuery）与多模态空间推理工作流合集**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Cases](https://img.shields.io/badge/3D_精选案例-54+-10B981?style=flat-square)](cases/prompts.json)
[![GitHub Stars](https://img.shields.io/github/stars/smallchao/awesome-gpt-6.3-3d?style=flat-square&color=FFD84D)](https://github.com/smallchao/awesome-gpt-6.3-3d/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/smallchao/awesome-gpt-6.3-3d?style=flat-square&color=00E5FF)](https://github.com/smallchao/awesome-gpt-6.3-3d/network/members)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)

[**English**](README.md) | **简体中文**

[🎨 3D 视觉案例画廊](#-精选-3d-视觉案例画廊) • [🗂️ 54 个案例总目录](#️-3d-案例总目录9-大分类--共-54-个精选案例) • [💻 可运行 3D 代码](#-可直接运行的-3d-实战代码) • [🛠️ 开源生态](#️-开源-3d-工具与生态资源) • [🤝 投稿案例](https://github.com/smallchao/awesome-gpt-6.3-3d/issues/new?template=submit-3d-case.yml)

</div>

---

## ✨ 为什么 GPT-6.3 Astra 是 3D 建模的质变节点？

**OpenAI GPT-6.3 Astra**（2026 年 12 月 11 日发布）在 **3D 空间推理、长程 Agent 编程与原生音视频感知** 上实现了跃升，让 AI 不再只是“抽卡式生成不可编辑的烂拓扑 Mesh”，而是真正成为**可操控工业级 3D 管线的工程师**：

| 3D 核心优势 | GPT-6.3 Astra 实战表现 | 常用工具栈 |
| :--- | :--- | :--- |
| **Persistent Mode 自动修模闭环** | 编写 3D 脚本 -> 后台渲染多视角 -> 视觉自查穿模/法线 -> 自动迭代修复（支持长达 24 小时持续任务） | Blender 4.x `bpy`、Cycles |
| **交互式 WebGL 与着色器** | 在 `max` / `ultra` 推理深度下，直接输出 60fps 交互 3D 网页、物理模拟与自定义 GLSL 着色器 | Three.js、WebGL2、GLSL |
| **工业级参数化 CAD 与工程图** | 强化的 3D 工程理解能力，支持精密装配、公差配合、PCB 间隙校验及 3D 转 2D 三视图 | CadQuery、OpenSCAD、STEP/DXF |
| **原生音视频 `video_read` -> 3D** | 直接读取实拍漫游视频或音频节奏，反推房间 3D 布局、摄像机轨迹与同步机械动画 | `video_read`、Blender、Three.js |
| **游戏引擎程序化资产** | 一键生成 WFC 地下城、贪心网格体素、URP 卡通水面着色器及 UE5 资产自动化管线 | Godot 4、Unity C#、Unreal 5 |

> 💡 **开发者福利**：本仓库全部 **54 个 3D 案例** 均已导出为结构化 JSON 数据集 [`cases/prompts.json`](cases/prompts.json)，方便直接接入 Agent 工作流！
> 🍌 寻找 2D 分层图像、可编辑 SVG 与 8K 提示词？欢迎顺手逛逛姊妹仓库：[**awesome-nano-banana-3**](https://github.com/smallchao/awesome-nano-banana-3)！

---

## 🎨 精选 3D 视觉案例画廊

> *点击任意标题即可直达完整 GPT-6.3 Prompt、推理参数与可运行 3D 源码。*

<table>
  <tr>
    <td width="50%" align="center">
      <a href="#case-01">
        <img src="assets/cases/01-blender-procedural-city.jpg" alt="Blender 程序化日式玻璃木构亭台" width="100%" />
      </a>
      <br />
      <strong><a href="#case-01">案例 01 · Blender bpy 程序化建筑建模</a></strong>
      <br />
      <sub>四边面拓扑线框 + Cycles 日落倒影（<a href="examples/blender_procedural_pavilion.py">bpy 脚本</a>）</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-07">
        <img src="assets/cases/02-threejs-interactive-world.jpg" alt="Three.js 交互式轨道空间站" width="100%" />
      </a>
      <br />
      <strong><a href="#case-07">案例 07 · Three.js 轨道空间站 &amp; GLSL</a></strong>
      <br />
      <sub>60fps 浏览器交互 3D + 大气菲涅尔着色器（<a href="examples/threejs_orbital_station.html">直接打开体验</a>）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="#case-13">
        <img src="assets/cases/03-cad-mechanical-assembly.jpg" alt="参数化行星齿轮减速箱 CAD" width="100%" />
      </a>
      <br />
      <strong><a href="#case-13">案例 13 · 参数化行星齿轮箱装配 CAD</a></strong>
      <br />
      <sub>爆炸装配视图 + 2D 工程蓝图（<a href="examples/parametric_gearbox.scad">OpenSCAD 源码</a>）</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-19">
        <img src="assets/cases/04-voxel-isometric-diorama.jpg" alt="东京屋顶花园咖啡馆等距微缩景观" width="100%" />
      </a>
      <br />
      <strong><a href="#case-19">案例 19 · 日落东京屋顶微缩 3D 景观</a></strong>
      <br />
      <sub>等距建筑叙事 + 体积日落光影渲染</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="#case-25">
        <img src="assets/cases/05-glsl-shader-sculpt.jpg" alt="GLSL 光线步进莫比乌斯液态玻璃雕塑" width="100%" />
      </a>
      <br />
      <strong><a href="#case-25">案例 25 · GLSL 光线步进分形雕塑</a></strong>
      <br />
      <sub>SDF 平滑融合 + 液态玻璃色散折射</sub>
    </td>
    <td width="50%" align="center">
      <a href="#case-31">
        <img src="assets/cases/06-pcb-enclosure-engineering.jpg" alt="参数化 PCB 电子外壳 3D CAD" width="100%" />
      </a>
      <br />
      <strong><a href="#case-31">案例 31 · PCB 外壳结构与散热间隙建模</a></strong>
      <br />
      <sub>M3 铜柱、USB-C 开孔与 STEP 导出（<a href="examples/cadquery_enclosure.py">CadQuery 脚本</a>）</sub>
    </td>
  </tr>
</table>

---

## 🗂️ 3D 案例总目录（9 大分类 · 共 54 个精选案例）

| 分类 | 数量 | 核心场景 |
| :--- | :---: | :--- |
| 🧱 **[1. Blender Python (`bpy`) 与视觉自检渲染闭环](#1-blender-bpy-agents)** | 6 个案例 | 利用 GPT-6.3 Astra 的长程持续模式（Persistent Mode）编写 Blender 4.x 脚本、渲染自检并自动迭代修复 3D 场景。 |
| 🌐 **[2. 交互式 Three.js / WebGL 与自定义着色器](#2-threejs-webgl)** | 6 个案例 | 单文件 60fps 浏览器交互式 3D 场景、PBR 渲染、物理沙盒与自定义 GLSL 顶点/片元着色器。 |
| ⚙️ **[3. 参数化工业 CAD（OpenSCAD / CadQuery / STEP）](#3-parametric-cad)** | 6 个案例 | 高精度参数化机械装配体、公差配合、行星齿轮组与可直接制造/打印的 STEP/STL 导出脚本。 |
| 🏗️ **[4. 建筑空间、室内设计与等距 3D 微缩景观](#4-architecture-dioramas)** | 6 个案例 | 高细节等距 3D 微缩景观、参数化建筑表皮、城市街区体块与室内自然采光模拟。 |
| 🎨 **[5. 程序化材质、几何节点与光线步进 3D 艺术](#5-procedural-shaders-vfx)** | 6 个案例 | 数学参数曲面雕塑、SDF 光线步进、Blender Geometry Nodes 节点网络与无贴图程序化 PBR 材质。 |
| 🔬 **[6. 硬件结构、PCB 外壳与 3D 转 2D 工程图纸](#6-hardware-pcb-engineering)** | 6 个案例 | 发挥 GPT-6.3 Astra 强化的 3D 工程理解能力，完成 PCB 外壳设计、装配间隙校验与 3D 转 2D 工程三视图。 |
| 🎮 **[7. 游戏引擎程序化 3D（Unity / Godot / Unreal）](#7-game-engines)** | 6 个案例 | 面向 Unity、Godot 与 Unreal 的运行时程序化网格生成、地下城关卡、地形着色器与互动道具。 |
| 🎥 **[8. 多模态空间推理：视频 / 照片还原 3D 场景](#8-spatial-video-to-3d)** | 6 个案例 | 结合 GPT-6.3 Astra 原生 `video_read` 视频理解与 3D 空间推理能力，从实拍视频或参考图直接反推结构化 3D 场景。 |
| 🖨️ **[9. 3D 打印与实用功能机械件（FDM / SLA）](#9-3d-printing-functional)** | 6 个案例 | 免支撑、一体打印（Print-in-Place）、预留 FDM/SLA 收缩公差的实用功能结构件。 |

---

<a id="1-blender-bpy-agents"></a>
## 🧱 1. Blender Python (`bpy`) 与视觉自检渲染闭环（6 个案例）

利用 GPT-6.3 Astra 的长程持续模式（Persistent Mode）编写 Blender 4.x 脚本、渲染自检并自动迭代修复 3D 场景。

<a id="case-01"></a>
<details open>
<summary><strong>案例 01：程序化日式粗野主义玻璃木构庭院亭台</strong> &nbsp; <code>blender</code> <code>bpy</code> <code>architecture</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender 4.3 bpy + Cycles`
- **可运行代码**：[`examples/blender_procedural_pavilion.py`](examples/blender_procedural_pavilion.py)
```text
Write a self-contained Blender 4.x Python (bpy) script that builds a Japanese brutalist glass-and-timber courtyard pavilion over a reflecting koi pond. Include procedural cedar eave rafters, recessed architectural glass curtain walls, Principled BSDF materials, a golden-hour sun lamp, and Cycles camera framing. Render a test PNG and adjust camera height if any column clips the roof slab.
```
</details>

<a id="case-02"></a>
<details>
<summary><strong>案例 02：Persistent Mode 渲染-视觉审查-自动修模闭环 Agent</strong> &nbsp; <code>persistent-mode</code> <code>agent-loop</code> <code>blender</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `mode: Persistent Mode` · `engine: Blender CLI + Vision Loop`
```text
Act as an autonomous 3D look-dev artist in Persistent Mode. Step 1: Generate a bpy script for a mid-century espresso machine on a marble counter. Step 2: Render 4 views (front, 3/4, top, close-up) via `blender --background`. Step 3: Visually inspect each render for floating parts, inverted normals, or harsh shadows. Step 4: Patch the script and re-render until proportions, bevels, and brushed-steel reflections pass inspection.
```
</details>

<a id="case-03"></a>
<details>
<summary><strong>案例 03：程序化赛博朋克霓虹雨夜街巷生成器</strong> &nbsp; <code>cyberpunk</code> <code>procedural-city</code> <code>blender</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Blender 4.3 bpy`
```text
Create a parameterized Blender bpy generator for a rainy cyberpunk alleyway. Expose variables for alley_length, building_floors, neon_sign_count, and puddle_roughness. Procedurally place AC units, hanging power cables via Bezier curves, emissive Kanji signboards, wet asphalt roughness noise maps, and volumetric fog.
```
</details>

<a id="case-04"></a>
<details>
<summary><strong>案例 04：自动化三点棚拍灯光与 360° 旋转展示动画</strong> &nbsp; <code>turntable</code> <code>studio-lighting</code> <code>automation</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: medium` · `engine: Blender 4.3 bpy`
```text
Write a reusable Blender Python script that imports any GLB/OBJ mesh, centers its bounding box on a seamless studio cyclorama, sets up physically calibrated 3-point softbox area lights, and keyframes a smooth 240-frame 360-degree camera orbit with depth-of-field locked to the object centroid.
```
</details>

<a id="case-05"></a>
<details>
<summary><strong>案例 05：带 IK 反向动力学骨骼的六轴工业机械臂</strong> &nbsp; <code>rigging</code> <code>ik-armature</code> <code>robotics</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender 4.3 bpy + IK Rig`
```text
Generate a Blender bpy script that models a 6-DOF industrial robotic arm with chamfered servo housings, hydraulic pistons, and cable routing, then automatically creates an Armature with IK constraints, rotation limits per joint, and a pick-and-place animation cycle.
```
</details>

<a id="case-06"></a>
<details>
<summary><strong>案例 06：参数化哥特式肋拱大教堂穹顶生成</strong> &nbsp; <code>bmesh</code> <code>gothic</code> <code>procedural-mesh</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Blender 4.3 bmesh`
```text
Using Blender's `bmesh` API, procedurally construct a Gothic cathedral nave bay with pointed rib vaults, clustered limestone columns, stained-glass rose window mullions, and volumetric god-rays streaming through colored glass shaders.
```
</details>

---

<a id="2-threejs-webgl"></a>
## 🌐 2. 交互式 Three.js / WebGL 与自定义着色器（6 个案例）

单文件 60fps 浏览器交互式 3D 场景、PBR 渲染、物理沙盒与自定义 GLSL 顶点/片元着色器。

<a id="case-07"></a>
<details open>
<summary><strong>案例 07：交互式太空轨道空间站 + 大气菲涅尔着色器</strong> &nbsp; <code>threejs</code> <code>webgl</code> <code>glsl</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Three.js r170 + GLSL`
- **可运行代码**：[`examples/threejs_orbital_station.html`](examples/threejs_orbital_station.html)
```text
Build a self-contained single-file Three.js WebGL2 interactive scene featuring a rotating torus orbital space station with solar arrays, a starfield, OrbitControls, ACESFilmic tone mapping, and a planet wrapped in a custom GLSL additive Fresnel atmospheric scattering shader.
```
</details>

<a id="case-08"></a>
<details>
<summary><strong>案例 08：网页版 3D 汽车实时换漆与车门交互配置器</strong> &nbsp; <code>configurator</code> <code>pbr</code> <code>clearcoat</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Three.js + PBR Clearcoat`
```text
Create a Three.js interactive vehicle configurator using `MeshPhysicalMaterial` with clearcoat, metallic flake normal maps, procedural studio PMREM environment lighting, smooth camera preset transitions (Exterior, Interior, Wheel Close-up), and a sleek glassmorphic UI panel for live paint & rim customization.
```
</details>

<a id="case-09"></a>
<details>
<summary><strong>案例 09：实时 Gerstner 海浪着色器与浮标物理模拟</strong> &nbsp; <code>ocean-shader</code> <code>gerstner-waves</code> <code>physics</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Three.js + Custom Vertex GLSL`
```text
Implement a real-time ocean simulation in Three.js using 4-octave Gerstner wave displacement in a custom GLSL vertex shader, foam crest masking, sun specular glints, and CPU-synchronized wave height sampling so a 3D lighthouse buoy bobs and tilts physically with the swells.
```
</details>

<a id="case-10"></a>
<details>
<summary><strong>案例 10：WebGL 十万级 InstancedMesh 风吹草地交互场景</strong> &nbsp; <code>instancing</code> <code>foliage</code> <code>performance</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Three.js InstancedMesh`
```text
Build a 60fps Three.js rolling hill meadow rendering 100,000 curved grass blades via `InstancedMesh` and custom vertex shader wind curl-noise. Add interactive mouse-raycast grass parting so blades bend smoothly away from the cursor with subtle subsurface scattering.
```
</details>

<a id="case-11"></a>
<details>
<summary><strong>案例 11：交互式 3D 太阳系与开普勒轨道动力学模拟器</strong> &nbsp; <code>astronomy</code> <code>simulation</code> <code>education</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Three.js + CSS2DRenderer`
```text
Create an accurate interactive 3D solar system in Three.js with elliptical Keplerian orbits, axial tilts, procedural Saturn ring alpha texture, clickable planet focus transitions, time-dilation slider, and floating HTML telemetry labels.
```
</details>

<a id="case-12"></a>
<details>
<summary><strong>案例 12：音频驱动 3D 粒子星云与 UnrealBloom 泛光</strong> &nbsp; <code>audio-reactive</code> <code>particles</code> <code>bloom</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Three.js + Web Audio API`
```text
Build a Three.js GPU curl-noise particle nebula (50,000 points) driven by Web Audio API FFT frequency bands (bass pulse, mid swirl, treble shimmer) with `EffectComposer` + `UnrealBloomPass` and a fallback synthesized ambient oscillator so it works immediately without external MP3s.
```
</details>

---

<a id="3-parametric-cad"></a>
## ⚙️ 3. 参数化工业 CAD（OpenSCAD / CadQuery / STEP）（6 个案例）

高精度参数化机械装配体、公差配合、行星齿轮组与可直接制造/打印的 STEP/STL 导出脚本。

<a id="case-13"></a>
<details open>
<summary><strong>案例 13：参数化行星齿轮减速箱装配体（OpenSCAD）</strong> &nbsp; <code>openscad</code> <code>planetary-gear</code> <code>parametric-cad</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: OpenSCAD / STEP`
- **可运行代码**：[`examples/parametric_gearbox.scad`](examples/parametric_gearbox.scad)
```text
Write a fully parametric OpenSCAD model of a 3-planet planetary gearbox where sun_teeth, planet_teeth, module_m, gear_height, and 3D-printing radial clearance are configurable top-level variables. Enforce the geometric meshing constraint `ring_teeth = sun_teeth + 2 * planet_teeth` and output separated printable STLs.
```
</details>

<a id="case-14"></a>
<details>
<summary><strong>案例 14：CadQuery 柔性机构一体打印机械抓手</strong> &nbsp; <code>cadquery</code> <code>compliant-mechanism</code> <code>robotics</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: CadQuery Python`
```text
Design a monolithic compliant-mechanism pincer gripper in CadQuery Python with living-hinge flexures (1.2mm thickness, 6mm fillet reliefs) engineered for PETG 3D printing. Include parametric jaw opening angle and export both STEP and high-res STL.
```
</details>

<a id="case-15"></a>
<details>
<summary><strong>案例 15：参数化人体工学分体机械键盘 CNC 外壳</strong> &nbsp; <code>keyboard</code> <code>cnc</code> <code>cadquery</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: CadQuery Python`
```text
Generate a CadQuery script for a 5-degree tented split 60% mechanical keyboard aluminum case with 14mm x 14mm MX switch plate cutouts, USB-C daughterboard cavity, M2.5 brass heat-set insert bosses, and recessed silicone feet pockets.
```
</details>

<a id="case-16"></a>
<details>
<summary><strong>案例 16：螺旋离心涡轮叶轮流体力学曲面建模</strong> &nbsp; <code>aerospace</code> <code>impeller</code> <code>loft-surface</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: ultra` · `engine: CadQuery Loft / Sweep`
```text
Using CadQuery multi-section lofted splines, model a 9-blade curved centrifugal compressor impeller with hub fillet transitions, balanced shaft keyway bore, and parametric inlet/outlet blade twist angles, exporting a watertight STEP solid.
```
</details>

<a id="case-17"></a>
<details>
<summary><strong>案例 17：参数化 Gridfinity 桌面模块化收纳盒生成器</strong> &nbsp; <code>gridfinity</code> <code>openscad</code> <code>3d-printing</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: OpenSCAD`
```text
Build an OpenSCAD Gridfinity-compatible modular bin generator supporting arbitrary X*Y grid units (42mm pitch), stacking lip profile, 6x2mm neodymium magnet pockets, optional finger-scoop front wall, and custom internal divider compartments.
```
</details>

<a id="case-18"></a>
<details>
<summary><strong>案例 18：零背隙摆线针轮减速器参数化建模</strong> &nbsp; <code>cycloidal-drive</code> <code>robotics</code> <code>math-cad</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: ultra` · `engine: CadQuery Python`
```text
Write a CadQuery Python script that computes the exact epitrochoid profile for an N:1 cycloidal disk reducer with eccentric cam, outer ring pins, and output roller holes, parameterized by reduction_ratio, pin_circle_radius, and eccentricity.
```
</details>

---

<a id="4-architecture-dioramas"></a>
## 🏗️ 4. 建筑空间、室内设计与等距 3D 微缩景观（6 个案例）

高细节等距 3D 微缩景观、参数化建筑表皮、城市街区体块与室内自然采光模拟。

<a id="case-19"></a>
<details open>
<summary><strong>案例 19：日落东京屋顶花园咖啡馆与高架电车微缩 3D 景观</strong> &nbsp; <code>diorama</code> <code>isometric</code> <code>tokyo</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender 4.3 bpy + Cycles`
```text
Create a Blender bpy script for a 10m x 10m floating isometric architectural diorama of a Tokyo rooftop garden café beside a miniature elevated commuter rail viaduct. Include procedural wooden pergola, warm emissive paper lanterns, cherry blossom tree instancing, a sleek commuter train car on rails, and golden sunset lighting.
```
</details>

<a id="case-20"></a>
<details>
<summary><strong>案例 20：参数化扭转流线型摩天大楼表皮生成</strong> &nbsp; <code>parametric-architecture</code> <code>skyscraper</code> <code>diagrid</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Blender bpy / Rhino Python`
```text
Generate a parametric 45-story twisting skyscraper in Blender Python where each floor plate rotates by 2.5 degrees and tapers subtly along a sine curve. Automatically generate structural diagrid exoskeleton mullions, recessed curtain glazing, and sky-garden setback terraces every 12 floors.
```
</details>

<a id="case-21"></a>
<details>
<summary><strong>案例 21：2D 户型图 JSON 一键升维 3D 可漫游公寓</strong> &nbsp; <code>floorplan-to-3d</code> <code>archviz</code> <code>glb</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Three.js / Blender bpy`
```text
Write a Python pipeline that parses a 2D architectural floorplan JSON (wall segments, door swings, window sills, room labels) and extrudes a clean 3D apartment model with baseboards, mitered wall corners, recessed window glazing, ceiling coves, and first-person WASD walkthrough export to GLB.
```
</details>

<a id="case-22"></a>
<details>
<summary><strong>案例 22：测地线穹顶植物温室钢结构与玻璃幕墙</strong> &nbsp; <code>geodesic-dome</code> <code>structural-engineering</code> <code>bmesh</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender bmesh`
```text
Procedurally construct a Frequency-4 icosahedral geodesic dome conservatory using Blender `bmesh`. Separate triangular aluminum strut frames, hexagonal node connectors, low-iron glass panels, and raised stone planter beds inside.
```
</details>

<a id="case-23"></a>
<details>
<summary><strong>案例 23：北欧原木小屋室内自然光影与软装建模</strong> &nbsp; <code>interior-design</code> <code>nishita-sky</code> <code>cycles</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender Cycles`
```text
Build a minimalist Nordic A-frame timber cabin interior in Blender bpy featuring exposed Douglas-fir rafters, a suspended black steel fireplace, panoramic gable glass wall, procedural woven wool rug, and physical Nishita sky daylighting at 16:30 winter latitude.
```
</details>

<a id="case-24"></a>
<details>
<summary><strong>案例 24：程序化地中海山城白墙蓝顶村落地形生成</strong> &nbsp; <code>urban-generation</code> <code>terrain</code> <code>procedural</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Blender bpy + Terrain Noise`
```text
Generate a procedural Santorini-inspired coastal hillside village in Blender: sculpt a terraced cliff terrain mesh, scatter whitewashed cubic dwellings aligned to slope contours without overlapping, add cobalt domed chapels, winding stone staircases, and ocean horizon plane.
```
</details>

---

<a id="5-procedural-shaders-vfx"></a>
## 🎨 5. 程序化材质、几何节点与光线步进 3D 艺术（6 个案例）

数学参数曲面雕塑、SDF 光线步进、Blender Geometry Nodes 节点网络与无贴图程序化 PBR 材质。

<a id="case-25"></a>
<details open>
<summary><strong>案例 25：虹彩液态玻璃莫比乌斯分形 3D 雕塑</strong> &nbsp; <code>raymarching</code> <code>sdf</code> <code>glsl</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: GLSL Raymarching / Blender`
```text
Write a WebGL2 fragment shader + Three.js wrapper that raymarches a twisted iridescent Möbius fractal sculpture using smooth-minimum SDF blending, chromatic dispersion glass refraction, Fresnel emerald-violet rim glow, and interactive camera orbit.
```
</details>

<a id="case-26"></a>
<details>
<summary><strong>案例 26：Blender 几何节点程序化藤蔓攀爬系统</strong> &nbsp; <code>geometry-nodes</code> <code>procedural-foliage</code> <code>blender</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Blender 4.3 Geometry Nodes`
```text
Write a bpy script that constructs a complete Geometry Nodes modifier tree causing procedural ivy vines to crawl across any target mesh surface via shortest-edge paths, tapering stem radius from root to tip and instancing randomized heart-shaped leaves aligned to surface normals.
```
</details>

<a id="case-27"></a>
<details>
<summary><strong>案例 27：零贴图程序化大马士革钢与拉丝钛合金材质节点</strong> &nbsp; <code>shader-nodes</code> <code>procedural-pbr</code> <code>materials</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender Shader Nodes`
```text
Generate a Blender Python script building a 100% procedural Cycles Shader Node group for etched Damascus steel: layer distorted Wave + Musgrave textures into metallic roughness, bump micro-relief, and subtle anisotropic highlights with exposed `Wave_Scale` and `Etch_Depth` inputs.
```
</details>

<a id="case-28"></a>
<details>
<summary><strong>案例 28：Voronoi 泰森多边形破碎与刚体坍塌物理模拟</strong> &nbsp; <code>destruction</code> <code>voronoi</code> <code>rigid-body</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender bpy + Rigid Body`
```text
Write a Blender bpy script that fractures a marble statue pedestal into 60 Voronoi shards with distinct rough interior fracture material, assigns Rigid Body physics with mass proportional to shard volume, and launches a high-velocity steel sphere to trigger slow-motion destruction.
```
</details>

<a id="case-29"></a>
<details>
<summary><strong>案例 29：数学极小曲面（Gyroid 与克莱因瓶）网格生成</strong> &nbsp; <code>gyroid</code> <code>minimal-surface</code> <code>marching-cubes</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Python Marching Cubes / Blender`
```text
Generate a Python script using marching cubes (`scikit-image` or Blender `bmesh`) to create a watertight, manifold Gyroid triply-periodic minimal surface cube (`sin(x)cos(y) + sin(y)cos(z) + sin(z)cos(x) = 0`) with configurable wall thickness for resin 3D printing.
```
</details>

<a id="case-30"></a>
<details>
<summary><strong>案例 30：程序化体积云海与丁达尔光束大气渲染</strong> &nbsp; <code>volumetric-clouds</code> <code>atmosphere</code> <code>cycles</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender Cycles Volume`
```text
Create a Blender Python setup for a realistic sunset cumulus cloudscape using 3D Worley + Perlin noise driving a `Principled Volume` shader with forward Henyey-Greenstein scattering anisotropy (0.65) and multi-bounce Cycles volume settings.
```
</details>

---

<a id="6-hardware-pcb-engineering"></a>
## 🔬 6. 硬件结构、PCB 外壳与 3D 转 2D 工程图纸（6 个案例）

发挥 GPT-6.3 Astra 强化的 3D 工程理解能力，完成 PCB 外壳设计、装配间隙校验与 3D 转 2D 工程三视图。

<a id="case-31"></a>
<details open>
<summary><strong>案例 31：带 M3 铜柱与 USB-C 开孔的参数化 PCB 外壳</strong> &nbsp; <code>pcb-enclosure</code> <code>cadquery</code> <code>hardware</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: CadQuery Python + STEP`
- **可运行代码**：[`examples/cadquery_enclosure.py`](examples/cadquery_enclosure.py)
```text
Write a CadQuery Python script that generates a sleek filleted electronics enclosure for a 80x48mm PCB, including 4 internal M3 mounting standoffs, a precision USB-C front slot aligned to PCB top height + 3mm, snap-fit lid lip, and STEP + STL export.
```
</details>

<a id="case-32"></a>
<details>
<summary><strong>案例 32：3D STEP 模型自动生成 2D 正交工程三视图（DXF/SVG）</strong> &nbsp; <code>3d-to-2d</code> <code>technical-drawing</code> <code>dxf</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: CadQuery / ezdxf`
```text
Build a Python utility that loads any 3D STEP mechanical part, projects Front, Top, Right, and Isometric hidden-line views onto an ISO A3 title-block sheet, computes overall bounding dimensions + hole diameters, and exports a clean 2D engineering drawing in SVG and DXF.
```
</details>

<a id="case-33"></a>
<details>
<summary><strong>案例 33：挤压铝散热片鳍片阵列与风道参数化建模</strong> &nbsp; <code>heatsink</code> <code>thermal</code> <code>cnc</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: CadQuery Python`
```text
Model a parametric CNC/extruded aluminum heatsink in CadQuery for a 40x40mm SoC package: optimize fin count, fin pitch, and baseplate thickness for natural convection, add M3 spring-screw mounting ears, and report total surface area in cm².
```
</details>

<a id="case-34"></a>
<details>
<summary><strong>案例 34：KiCad PCB 板框与外壳 3D 干涉碰撞检查脚本</strong> &nbsp; <code>pcb</code> <code>clearance-check</code> <code>trimesh</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Python + trimesh`
```text
Write a Python script using `trimesh` that loads a PCB 3D STEP/STL export and a custom enclosure shell, performs boolean collision detection to flag any tall capacitors or headers violating a 1.5mm vertical clearance margin, and outputs an annotated collision report.
```
</details>

<a id="case-35"></a>
<details>
<summary><strong>案例 35：带声学蜂窝网孔的卡扣式手持 IoT 设备外壳</strong> &nbsp; <code>iot</code> <code>snap-fit</code> <code>industrial-design</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: CadQuery Python`
```text
Design a two-part ergonomic pebble-shaped handheld IoT air-quality monitor shell in CadQuery with cantilever snap-fit hooks, OLED display window recess, hex-pattern intake ventilation grille, and internal LiPo battery retention ribs.
```
</details>

<a id="case-36"></a>
<details>
<summary><strong>案例 36：5 寸穿越机碳纤维机架与电机孔位参数化建模</strong> &nbsp; <code>drone</code> <code>carbon-fiber</code> <code>cnc</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: CadQuery / DXF`
```text
Generate a 5-inch FPV quadcopter X-frame bottom plate in CadQuery with weight-reducing truss pockets, standard 30.5x30.5mm flight-controller stack holes, 16x16mm brushless motor mounts, and 2D DXF export ready for CNC carbon-fiber cutting.
```
</details>

---

<a id="7-game-engines"></a>
## 🎮 7. 游戏引擎程序化 3D（Unity / Godot / Unreal）（6 个案例）

面向 Unity、Godot 与 Unreal 的运行时程序化网格生成、地下城关卡、地形着色器与互动道具。

<a id="case-37"></a>
<details open>
<summary><strong>案例 37：Godot 4 波函数坍缩（WFC）3D 模块化地下城</strong> &nbsp; <code>godot4</code> <code>wfc</code> <code>procedural-dungeon</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Godot 4 GDScript + GridMap`
```text
Implement a 3D Wave Function Collapse (WFC) dungeon generator in Godot 4 GDScript using a `GridMap` of modular corridor, corner, T-junction, and vaulted-room tiles with socket adjacency rules, automatic torchlight spawning, and navigation mesh baking.
```
</details>

<a id="case-38"></a>
<details>
<summary><strong>案例 38：Unity C# 运行时低多边形岛屿地形与生态生成</strong> &nbsp; <code>unity</code> <code>csharp</code> <code>terrain-generation</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Unity C# Mesh API`
```text
Write a Unity C# `MonoBehaviour` that procedurally builds a flat-shaded low-poly archipelago mesh using radial falloff + fBm Simplex noise, assigns vertex colors by elevation (sand, grass, cliff rock, snow peak), generates a MeshCollider, and scatters pine trees.
```
</details>

<a id="case-39"></a>
<details>
<summary><strong>案例 39：程序化科幻战舰舰体 Kitbash 拼接生成器</strong> &nbsp; <code>spaceship</code> <code>kitbash</code> <code>procedural-assets</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender bpy -> GLB`
```text
Create a seed-based sci-fi starship generator in Blender Python that mirrors procedural fuselage extrusions, wing pylons, engine thruster bells, greeble panel plates, and cockpit canopies along the X-axis, exporting game-ready UV-unwrapped GLB assets.
```
</details>

<a id="case-40"></a>
<details>
<summary><strong>案例 40：Unity 风格化卡通水面与岸边泡沫 HLSL 着色器</strong> &nbsp; <code>hlsl</code> <code>urp</code> <code>toon-water</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Unity URP HLSL`
```text
Write a clean Unity URP HLSL shader for stylized Zelda/Wind-Waker water featuring depth-buffer shoreline foam intersection, scrolling Voronoi surface caustics, shallow-to-deep color gradient, and vertex wave bobbing.
```
</details>

<a id="case-41"></a>
<details>
<summary><strong>案例 41：Godot 4 贪心网格合并（Greedy Meshing）体素世界</strong> &nbsp; <code>voxel</code> <code>greedy-meshing</code> <code>godot4</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Godot 4 C# / GDScript`
```text
Implement a 16x16x16 voxel chunk renderer in Godot 4 using `SurfaceTool` and Greedy Meshing to merge coplanar adjacent faces, dramatically cutting vertex count while supporting live click-to-dig and block-placement collision updates.
```
</details>

<a id="case-42"></a>
<details>
<summary><strong>案例 42：Unreal Engine 5 Python 批量资产导入与 LOD 自动化管线</strong> &nbsp; <code>unreal-engine</code> <code>ue5</code> <code>nanite</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: UE5 Python API`
```text
Write an Unreal Engine 5 Editor Python script that batch-imports FBX/GLB 3D props from a watch folder, enables Nanite where triangle count > 10k, assigns master PBR material instances by naming convention, generates convex collision hulls, and saves organized content folders.
```
</details>

---

<a id="8-spatial-video-to-3d"></a>
## 🎥 8. 多模态空间推理：视频 / 照片还原 3D 场景（6 个案例）

结合 GPT-6.3 Astra 原生 `video_read` 视频理解与 3D 空间推理能力，从实拍视频或参考图直接反推结构化 3D 场景。

<a id="case-43"></a>
<details open>
<summary><strong>案例 43：实拍房间漫游视频 -> 可编辑 Blender 3D 空间布局</strong> &nbsp; <code>video_read</code> <code>spatial-reasoning</code> <code>room-scan</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `tool: video_read` · `engine: Blender 4.3 bpy`
```text
Use `video_read` to inspect this 20-second smartphone room walkthrough video. Estimate room dimensions, window/door positions, furniture bounding boxes, and dominant material colors, then output a clean Blender Python script that reconstructs the 3D room layout accurately to scale.
```
</details>

<a id="case-44"></a>
<details>
<summary><strong>案例 44：单张工业产品实拍图 -> 参数化 3D CAD 复刻</strong> &nbsp; <code>photo-to-cad</code> <code>reverse-engineering</code> <code>cadquery</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: CadQuery Python`
```text
Analyze the attached front and side photos of this minimalist desk lamp. Infer exact proportional ratios, base diameter, gooseneck bend radius, and lampshade frustum angle, then write a parametric CadQuery script recreating the lamp ready for rendering or prototyping.
```
</details>

<a id="case-45"></a>
<details>
<summary><strong>案例 45：建筑师手绘草图 -> 3D 体块与日照分析模型</strong> &nbsp; <code>sketch-to-3d</code> <code>architecture</code> <code>massing</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: Blender bpy`
```text
Interpret this hand-drawn napkin perspective sketch of a hillside café. Reconstruct its 3D architectural massing in Blender bpy with terraced decks, cantilevered roof overhangs, glazing bays, and render 3 sun-angle shadow studies (9 AM, 12 PM, 4 PM).
```
</details>

<a id="case-46"></a>
<details>
<summary><strong>案例 46：实拍运镜视频 -> 3D 虚拟摄像机轨迹还原</strong> &nbsp; <code>camera-tracking</code> <code>video_read</code> <code>cinematography</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `tool: video_read` · `engine: Blender / Three.js`
```text
Inspect this cinematic drone fly-through video with `video_read`, estimate the camera's focal length, arc trajectory, pitch easing, and speed ramp, and export a matching Three.js `CatmullRomCurve3` + Blender camera keyframe script.
```
</details>

<a id="case-47"></a>
<details>
<summary><strong>案例 47：专利黑白线框图 -> 交互式 3D 爆炸视图网页</strong> &nbsp; <code>patent-to-3d</code> <code>exploded-view</code> <code>threejs</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: ultra` · `engine: Three.js HTML`
```text
Parse this vintage mechanical patent drawing (numbered parts 1–12), reconstruct each component as clean procedural 3D geometry in Three.js, and include an interactive 'Explode Assembly' slider with numbered leader-line annotations matching the patent.
```
</details>

<a id="case-48"></a>
<details>
<summary><strong>案例 48：原生音频节拍理解 -> 同步 3D 机械装置动画</strong> &nbsp; <code>native-audio</code> <code>clockwork</code> <code>animation-sync</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `mode: Native Audio + bpy` · `engine: Blender 4.3 bpy`
```text
Listen natively to the attached rhythmic clockwork audio clip, detect exact beat timestamps of ticks, chimes, and gear ratchets, and generate a Blender bpy keyframe script driving an ornate 3D steampunk escapement mechanism synchronized frame-for-frame to the audio.
```
</details>

---

<a id="9-3d-printing-functional"></a>
## 🖨️ 9. 3D 打印与实用功能机械件（FDM / SLA）（6 个案例）

免支撑、一体打印（Print-in-Place）、预留 FDM/SLA 收缩公差的实用功能结构件。

<a id="case-49"></a>
<details open>
<summary><strong>案例 49：免支撑一体打印拖链（Print-in-Place）</strong> &nbsp; <code>print-in-place</code> <code>fdm</code> <code>openscad</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: OpenSCAD / FDM 0.2mm`
```text
Generate a print-in-place articulated drag cable chain in OpenSCAD with 0.35mm hinge clearance, 45-degree max bend stops, snap-open top cable retaining clips, and 45-degree overhang chamfers so it prints flat on an FDM bed with zero supports.
```
</details>

<a id="case-50"></a>
<details>
<summary><strong>案例 50：参数化桌下耳机挂架 + USB 扩展坞一体夹具</strong> &nbsp; <code>desk-setup</code> <code>clamp</code> <code>cadquery</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: CadQuery Python`
```text
Design a heavy-duty parametric under-desk clamp in CadQuery with configurable desk_thickness (18–45mm), printable M10 trapezoidal clamp screw, curved padded-friendly headphone cradle, and side slot sized for a specific USB-C hub.
```
</details>

<a id="case-51"></a>
<details>
<summary><strong>案例 51：参数化梯形螺纹与滚花防滑盖密封盒</strong> &nbsp; <code>screw-threads</code> <code>knurling</code> <code>openscad</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: OpenSCAD`
```text
Create a parametric cylindrical travel pill/SD-card capsule in OpenSCAD featuring diamond-knurled exterior grip, 3D-printer-friendly 45-degree trapezoidal screw threads with 0.3mm tolerance offset, and an O-ring groove seat.
```
</details>

<a id="case-52"></a>
<details>
<summary><strong>案例 52：镂空轻量化人体工学无线鼠标外壳</strong> &nbsp; <code>ergonomics</code> <code>voronoi</code> <code>lightweight</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: max` · `engine: Blender bpy / CadQuery`
```text
Generate an ultralight 3D-printable gaming mouse top shell with an organic curved ergonomic loft, Voronoi honeycomb weight-reduction cutouts away from primary finger contact zones, and clean internal screw bosses for a standard wireless PCB.
```
</details>

<a id="case-53"></a>
<details>
<summary><strong>案例 53：参数化相机镜头滤镜收纳盒与卡口盖</strong> &nbsp; <code>photography</code> <code>bayonet-lock</code> <code>cadquery</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: CadQuery Python`
```text
Build a CadQuery script generating a compact stackable camera ND-filter organizer parameterized by filter_diameter (52mm, 67mm, 77mm, 82mm) and slot_count, with soft-entry chamfers and quarter-turn bayonet locking lid.
```
</details>

<a id="case-54"></a>
<details>
<summary><strong>案例 54：花瓶模式（Vase Mode）螺旋几何自动吸水花盆</strong> &nbsp; <code>vase-mode</code> <code>planter</code> <code>home-decor</code></summary>

- **推荐参数**：`model: gpt-6.3-astra` · `reasoning_effort: high` · `engine: OpenSCAD`
```text
Create a two-part self-watering geometric fluted spiral planter in OpenSCAD optimized for single-wall Vase Mode printing (0.8mm nozzle), including a snap-in lower water reservoir, cotton-wick drainage cone, and side fill spout.
```
</details>


---

## 💻 可直接运行的 3D 实战代码

本仓库已内置 4 份开箱即用的 3D 建模代码模板，Clone 即可本地运行或导入对应软件：

| 文件路径 | 引擎 / 语言 | 运行方式 |
| :--- | :--- | :--- |
| [`examples/threejs_orbital_station.html`](examples/threejs_orbital_station.html) | Three.js r170 + GLSL | 双击直接用浏览器打开（无需安装任何依赖） |
| [`examples/blender_procedural_pavilion.py`](examples/blender_procedural_pavilion.py) | Blender 4.x Python (`bpy`) | `blender --background --python examples/blender_procedural_pavilion.py` |
| [`examples/parametric_gearbox.scad`](examples/parametric_gearbox.scad) | OpenSCAD | 在 OpenSCAD 打开 -> 按 F5 预览 / F6 导出 STL |
| [`examples/cadquery_enclosure.py`](examples/cadquery_enclosure.py) | CadQuery Python | `pip install cadquery && python examples/cadquery_enclosure.py` |

---

## 🛠️ 开源 3D 工具与生态资源

### 核心 3D 引擎与代码化 CAD 框架
- [Blender](https://www.blender.org/) — 开源全能 3D 创作套件，完整支持 Python (`bpy`) 与 Geometry Nodes 自动化
- [Three.js](https://threejs.org/) — 浏览器交互式 WebGL / WebGPU 3D 引擎事实标准
- [CadQuery](https://github.com/CadQuery/cadquery) — Python 参数化 B-Rep 工业 CAD 框架，支持导出 STEP/STL
- [OpenSCAD](https://openscad.org/) — 程序员最爱的纯代码实体 3D CAD 建模工具
- [Godot Engine](https://godotengine.org/) — 开源 3D 游戏引擎，内置简洁的程序化网格 API

### AI 3D 与 MCP 生态联动
- [BlenderMCP](https://github.com/ahujasid/blender-mcp) — 通过 Model Context Protocol 让 AI Agent 直接实时操控 Blender
- [OpenAI GPT-6.3 Astra 文档](https://platform.openai.com/docs) — Persistent Mode、`video_read` 与推理强度官方 API 文档
- [smallchao/awesome-nano-banana-3](https://github.com/smallchao/awesome-nano-banana-3) — 姊妹精选库：54+ Nano Banana 3 图层分解、可编辑 SVG 与 8K 案例

---

## 🤝 欢迎共建投稿

如果你用 GPT-6.3 Astra 做出了惊艳的 3D 场景、Blender 脚本、Three.js 互动网页或 CAD 机械结构，欢迎提交（入选即署名引流）：
- **零门槛投稿**：填写 [**一键投稿 3D 案例表单**](https://github.com/smallchao/awesome-gpt-6.3-3d/issues/new?template=submit-3d-case.yml)
- **提交 PR**：查看 [`CONTRIBUTING.md`](CONTRIBUTING.md) 提交代码或案例！

---

## 📈 Star 趋势

<a href="https://star-history.com/#smallchao/awesome-gpt-6.3-3d&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=smallchao/awesome-gpt-6.3-3d&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=smallchao/awesome-gpt-6.3-3d&type=Date" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=smallchao/awesome-gpt-6.3-3d&type=Date" />
 </picture>
</a>

---

<div align="center">

### ⭐ 如果这 54+ 3D 建模案例帮到了你，欢迎点一颗 **Star** 支持！

由 [**@smallchao**](https://github.com/smallchao) 持续精选维护 · 姊妹仓库：[**awesome-nano-banana-3**](https://github.com/smallchao/awesome-nano-banana-3)。

</div>
