<div align="center">

<img src="assets/banner.svg" width="100%" alt="रामायण — The Rise of a Legend. Rama draws his golden bow at dusk in Dandakaranya while a flaming arrow flies toward a horned asura beneath a rising sun mandala.">

<img src="assets/tagline.svg" width="100%" alt="Draw the bow. Awaken the astras. Hold Dandakaranya. Rise again.">

<img src="https://img.shields.io/badge/GENRE-3D%20WAVE%20SURVIVAL-ffc23a?style=for-the-badge&labelColor=1a0f0a" alt="Genre: 3D wave survival">
<img src="https://img.shields.io/badge/ENGINE-THREE.JS%20r128-ff7a1a?style=for-the-badge&labelColor=1a0f0a" alt="Engine: Three.js r128">
<img src="https://img.shields.io/badge/PLAYS%20IN-DESKTOP%20BROWSER-7be8b8?style=for-the-badge&labelColor=1a0f0a" alt="Plays in a desktop browser">
<img src="https://img.shields.io/badge/MADE%20BY-THE%20BEURA%20LABS-d7b274?style=for-the-badge&labelColor=1a0f0a" alt="Made by The Beura Labs">

<br><br>

**You are Rama. Dandakaranya, the forest of the ascetics, is filling with asuras.**<br>
**Awaken the astras of your bow before the night does.**

<br>

[I. The Vow](#i-the-vow) · [II. Enter the Forest](#ii-enter-the-forest) · [III. The Five Astras](#iii-the-five-astras) · [IV. The Eight Asuras](#iv-the-eight-asuras) · [V. The Waves](#v-the-waves) · [VI. Controls](#vi-controls) · [VII. Sanjeevani and Tulsi](#vii-sanjeevani-and-tulsi) · [VIII. Under the Hood](#viii-under-the-hood) · [IX. Honest Limits](#ix-honest-limits) · [X. The Art Department](#x-the-art-department)

</div>

<img src="assets/divider.svg" width="100%" alt="">

## I. The Vow

In the *Aranya Kanda*, the forest book of the Ramayana, Rama, Sita and Lakshmana walk into Dandakaranya and the sages ask for protection from the rakshasas. This game is that vow turned into a fight.

You get one bow, a third-person camera, and a forest that does not stop sending asuras. Your plain arrows are free. The **astras** are not: they run on energy, they each do something different, and every asura in the forest has an opinion about which ones hurt. Learn the table, spend energy where it counts, drink from the Tulsi shrines, and survive the wave that brings **Meghnad**.

|  |  |
|---|---|
| **Genre** | 3D wave-survival archery |
| **You play** | Rama, third-person follow camera |
| **Arsenal** | A free normal arrow plus five astras |
| **Enemies** | Eight asura types, a boss on every 5th wave |
| **Goal** | Last as many waves as you can |
| **Tech** | Three.js r128, one web page, no build step |
| **Made by** | The Beura Labs |

> The game is *inspired by* the epic, not a retelling. Figures from different Kandas share one forest, so Tataka, Maricha, Kumbhakarna and Meghnad can all be at the same fight.

<img src="assets/divider.svg" width="100%" alt="">

## II. Enter the Forest

```bash
git clone https://github.com/SatyajitBeura2468/ramayana-the-rise-of-a-legend.git
cd ramayana-the-rise-of-a-legend
python3 -m http.server 8000
```

Open **http://localhost:8000** and press <kbd>Enter</kbd>.

- **Why a server?** `index.html` is a tiny loader that fetches the game from `/game-parts/` at the site root, so opening the file straight from disk will not work.
- **Hosting it:** any static host that serves the repo at the **root of a domain** works (Vercel, Netlify, Cloudflare Pages). On GitHub Pages under a project sub-path, the absolute `/game-parts/...` URLs in `index.html` would 404 and need to become relative.
- **You need internet** for the first load: Three.js and the fonts come from CDNs.

<img src="assets/divider.svg" width="100%" alt="">

## III. The Five Astras

<img src="assets/astras.svg" width="100%" alt="The five astras: Agni burns, Varuna slows, Vayu hurls enemies back, Naga poisons, Brahma delivers the hardest knockback. Energy costs 12, 14, 18, 24 and 70.">

| Key | Weapon | Energy | What it does |
|:---:|---|:---:|---|
| <kbd>0</kbd> | Normal arrow | 0 | Plain damage, always available |
| <kbd>1</kbd> | **Agni** | 12 | Area blast, sets asuras ablaze for 5 s |
| <kbd>2</kbd> | **Varuna** | 14 | Area blast, slows for 5 s |
| <kbd>3</kbd> | **Vayu** | 18 | Area blast, knocks back and stuns for 0.8 s |
| <kbd>4</kbd> | **Naga** | 24 | Area blast, poisons for 6 s |
| <kbd>5</kbd> | **Brahma** | 70 | Area blast with the hardest knockback, stuns for 0.8 s |

- **Energy** tops out at 100, refills at 8 per second, and each kill gives back 8.
- **Blast damage falls off** toward the edge of the radius, so aim at the middle of the crowd.
- **Drawing the bow:** hold <kbd>E</kbd> to draw, release to fire. A longer draw flies faster and farther.
- **Aim mode** (<kbd>Q</kbd>) shows your arrow's arc and nudges shots toward an asura near your crosshair.

<img src="assets/divider.svg" width="100%" alt="">

## IV. The Eight Asuras

<img src="assets/matrix.svg" width="100%" alt="Astra effectiveness matrix. Agnidaitya is immune to Agni and takes double from Varuna; Tataka is immune to Naga; Maricha takes 1.5 times from Vayu; Mayavi 1.4 times from Vayu; Meghnad and Kumbhakarna resist nearly everything.">

That table is not hand-drawn: the art build **reads the resistance numbers out of the game's own source**, so it cannot drift from the game. Gold cells are your friends, blue cells are a waste of energy, red cells are a trap.

HP is the base value before wave scaling. Every wave also makes asuras faster (×(1 + 0.05 × wave)) and harder-hitting (×(1 + 0.12 × (wave − 1))).

<details>
<summary><b>Field notes on each asura</b> (click to open)</summary>

<br>

- **Rakshasa** (wave 1+, 45 HP). The forest's rank and file. No resistances, so plain arrows are the efficient answer.
- **Danava** (wave 2+, 130 HP + 60 shield). Armored: plain arrows do only ×0.4. Spend an astra.
- **Mayavi** (wave 3+, 80 HP). Wielders of *maya*, illusion. Vayu hits them for ×1.4.
- **Agnidaitya** (wave 4+, 130 HP). Fire-forged. **Agni does nothing** (×0) and Varuna does double (×2). Pick the right key or waste 12 energy.
- **Maricha** (wave 5+, 55 HP, speed 6.5). In the epic, the shape-shifter who becomes the golden deer. Here he is the fastest thing in the forest. Vayu ×1.5 and Naga ×1.2 catch him.
- **Tataka** (wave 6+, 110 HP). In the epic, the yakshini turned rakshasi whom Rama fells in the *Bala Kanda*. Here she **regenerates 6 HP every second** and is **immune to Naga**, so burst her down.
- **Kumbhakarna** (wave 7+, 650 HP, speed 1.6). Ravana's colossal brother. Slow, enormous, and resists everything. Naga is the least bad at ×0.8, Vayu barely moves him at ×0.2.
- **Meghnad** (boss, every 5th wave, 1000 HP). Ravana's son, the one the epic also calls Indrajit. He resists every astra (×0.3 to ×0.8) and takes only a third of the knockback. Brahma is your best key at ×0.8.

</details>

<img src="assets/divider.svg" width="100%" alt="">

## V. The Waves

<img src="assets/waves.svg" width="100%" alt="Wave chart, waves 1 to 15. Asura count is two plus two per wave, capped at fourteen, minus four on boss waves where Meghnad also appears. Modifiers cycle Frenzied, Ironbound, Furious.">

Watch the playhead walk through waves 1 to 15 above. The rules behind it:

- **Count:** `min(14, 2 + 2 × wave)` asuras. On a boss wave that drops by 4 and **Meghnad** walks in as well.
- **Variety:** a new asura type joins each wave until wave 7. About half of every wave is the newest type, the rest are drawn from everything unlocked so far.
- **Modifiers** from wave 2 on, cycling in a fixed order: **Frenzied** (×1.3 speed), **Ironbound** (×1.4 health), **Furious** (×1.3 damage).
- **Boss waves** are every 5th wave and each one grants **+1 Sanjeevani**.
- Asuras spawn in a ring around you, so there is no safe side of the clearing.

<img src="assets/divider.svg" width="100%" alt="">

## VI. Controls

<img src="assets/controls.svg" width="100%" alt="Animated keyboard showing every control: W S walk, A D turn, Space jump, Shift run, Q aim, E single shot, F rapid shots, X Raksha shield, 0 to 5 arrows and astras, R rise again, V settings, mouse look.">

| Input | Action |
|---|---|
| <kbd>W</kbd> <kbd>S</kbd> | Walk forward / back |
| <kbd>A</kbd> <kbd>D</kbd> | Turn Rama (the camera follows) |
| <kbd>Space</kbd> | Jump |
| <kbd>Shift</kbd> | Run |
| <kbd>Q</kbd> | Toggle aim (with lock-on assist) |
| <kbd>E</kbd> | Single shot: hold to draw, release to fire |
| <kbd>F</kbd> | Continuous shots: hold |
| <kbd>X</kbd> | **Raksha** shield: 25 energy, lasts 1.4 s, 6 s cooldown |
| <kbd>0</kbd> | Normal arrow |
| <kbd>1</kbd> – <kbd>5</kbd> | Agni · Varuna · Vayu · Naga · Brahma |
| <kbd>R</kbd> | Rise again after falling (restarts the run) |
| <kbd>V</kbd> | Settings: mouse sensitivity, shadows |
| Mouse | Optional extra look-around |

<img src="assets/divider.svg" width="100%" alt="">

## VII. Sanjeevani and Tulsi

The forest gives back, if you know where to stand.

- **Sanjeevani** is your second life. You start with **1**, gain **+1 on every 5th wave**, and can hold **2**. When you would fall, one is spent automatically and Rama rises again with 45% health.
- **Tulsi shrines:** five glow in the clearing. Stand within a few steps and they heal you at 14 HP per second from a pool of 60 each, then recharge once drained.
- **Catching your breath:** stay out of harm for 5 seconds and health starts regenerating by itself.

<details>
<summary><b>Fell in battle?</b></summary>

<br>

If Sanjeevani is spent and you go down, press <kbd>R</kbd>. The run restarts from wave 1. The forest remembers nothing, but you should.

</details>

<img src="assets/divider.svg" width="100%" alt="">

## VIII. Under the Hood

```mermaid
flowchart LR
  A([index.html<br/>1 KB loader]) -->|fetch 16 files in parallel| B[(game-parts/<br/>part-01 … part-16)]
  B -->|join and document.write| C{{Full game<br/>3.86 MB}}
  C --> D[Three.js r128<br/>from cdnjs]
  C --> E[17 GLB models<br/>embedded as base64]
  C --> F[Web Audio<br/>sound effects]
  D --> G((Dandakaranya))
  E --> G
  F --> G
```

| | |
|---|---|
| **Entry point** | `index.html`, a 1 KB loader |
| **Game source** | `game-parts/part-01.txt` … `part-16.txt`, up to 250 KB each, 3.86 MB in total |
| **Of which code** | about 100 KB; the rest is 3D model data |
| **3D** | Three.js r128 with `GLTFLoader` and `SkeletonUtils`, 17 embedded `.glb` models |
| **Audio** | Web Audio API |
| **Fonts** | Cinzel, Cinzel Decorative, Tiro Devanagari Hindi, Yatra One, Khand |
| **Build step** | None |

<img src="assets/divider.svg" width="100%" alt="">

## IX. Honest Limits

- **Keyboard first.** There are no touch or gamepad controls yet, so it is a desktop-browser game for now.
- **Internet needed** on load for Three.js and fonts.
- **Root hosting only** as described in [II](#ii-enter-the-forest).
- **No save.** A run is a run: the game keeps no progress between sessions.
- **~3.9 MB first load**, mostly the embedded models.

<img src="assets/divider.svg" width="100%" alt="">

## X. The Art Department

Every animated picture in this README is **generated by code**, not drawn in an editor: text is converted to outlines with HarfBuzz, so it renders identically everywhere, and the tables are computed from the game's own numbers.

```bash
pip install fonttools uharfbuzz
python tools/readme-art/build.py     # rewrites everything in assets/
```

A GitHub Action (`.github/workflows/readme-art.yml`) re-runs the build whenever the generator or the game source changes and commits the fresh SVGs, so the README can never go stale relative to the game.

<br>

<div align="center">

<img src="assets/footer.svg" width="100%" alt="Nine clay diyas flicker beneath a rotating mandala. Sri Ram Jai Ram. May your arrows fly true. The Beura Labs.">

</div>
