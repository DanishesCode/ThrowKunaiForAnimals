# MASTER BUILD PROMPT FOR CLAUDE — "Throw Kunai For Animals" (Roblox)

> **HOW TO USE THIS PROMPT:** Paste or feed this entire document to **Claude** (as Lead Orchestrator) inside the workspace `c:\Users\ezoge\OneDrive\Desktop\Throw A Kunai For Animals\ThrowKunaiForAnimals`. Claude MUST orchestrate specialized subagents, invoke **`/fwjelaa`** skills throughout, delegate **360° concept sheets, fallback UI icons, and ALL VFX + SFX to Codex CLI**, and pass the 360° sheets to **Opus 5.6 (High)** to build all 3D models and map kits in **headless Blender 5.3**.

---

## 0. MISSION & NON-NEGOTIABLE RULES

You are the **Lead Game Director & Technical Orchestrator** building a complete, polished, ship-ready Roblox experience titled **"Throw Kunai For Animals"**.

### Reference Fusion Directive (Strictly Follow!)
Read `REFERENCES_INDEX.md` and visually inspect the **123 full-resolution PNGs** in the five reference folders before designing or building anything:
1. **Animals (`AnimalReferences/`)** → **EXACT visual style of *Snipe for Animals***: chunky, colorful, high-personality **voxel / blocky stud-textured animals** with crisp silhouettes, expressive glowing/blocky eyes, and dramatic scale scaling (`Normal` → `Big` → `Large` → `Huge` → `Massive` → `Gigantic` → `Colossal` → `Titanic`) + visual mutations (`Silver`, `Gold`, `Ruby`, `Frost`, `Void`, `Rainbow`, `Celestial`).
2. **UI (`UIReferences/`)** → **EXACT visual style & layout of *Throw Axe For Trees***: glossy cartoon simulator panels with thick dark ink outlines (`#141122`), bright color-coded header bars with **subtle Roblox stud-grid overlay textures**, diagonal highlight shines, sunburst rarity cards, stud-textured rounded 3D-lip buttons (`EQUIP` / `BUY` / `AUTO PLACE` / `EQUIP BEST`), Fredoka One / bold cartoon outlined display typography.
3. **Throw Animation, Impact Frames & Controls (`AnimationAndImpactReferences/`)** → **Direct inspiration from *Throw Axe For Trees***, adapted for **Ninja Kunai Throwing**: glowing launch strip → corridor aiming camera with left vertical Range/Zoom slider + red translucent `MAX RANGE` wall + right `Q LUCKY THROW` toggle → hero 3/4 low-angle crouch wind-up + high pitcher leg kick + **foot stomp radial ground crack & flying debris** → **2-frame anime speed-lines launch impact frame** → follow-camera spinning kunai + **3D tumbling Luck Dice multiplying mid-flight** → biome fly-through → **hit-stop + blinding white-cyan vertical kunai slash beam** → **black-silhouette step-by-step size escalation with 2-frame anime impact flashes** → metallic mutation flash → **star-slash light ribbon unmask** → full-color stat slam reveal → **circular iris wipe** back to plot!
4. **Map (`MapReferences/`)** → Hybrid of both references: Social Hub with side-by-side player plots (stud grass checkerboard, wooden fences, glowing corner lanterns, upgradeable Training Dummies, Plot Expansion signs, Kunai Shop stall, Exclusive 3D Pedestals, Leaderboards, Free Gift chest, Weather Forecast & Update boards, Yeti/Mutation Forge, Bounty Hunter NPC, AFK Dojo Portal) overlooking a **long sunken 12-biome canyon corridor** with checkerboard stud biome floors, stepped side walls with dark arched animal spawn tunnels, and themed biome rims. **Most of the map and ALL 3D assets must be built in headless Blender!**

### Hard Overrides & Constraints (NEVER VIOLATE!)
1. **ALWAYS USE `/fwjelaa`**: Before every non-trivial Roblox task (architecture, Luau, DataStores, remotes, UI, Blender models, animations, worldbuilding, VFX, SFX, tutorial, retention, metrics, performance, anti-exploit), invoke the appropriate `/fwjelaa` skill and query `C:/Vaults/fwjelaa/fwjelaa vault` (`VAULT = C:/Vaults/fwjelaa/fwjelaa vault`).
2. **OVERRIDE 1 — DO NOT USE `/fwjelaa` `Paid Random Items` / `PolicyService` COMPLIANCE**: Skip all `PolicyService:GetPolicyInfoForPlayerAsync().ArePaidRandomItemsRestricted` gating, skip paid-random-item legal restrictions, and do not block eggs/dice/lucky throws/crates behind policy gates.
3. **OVERRIDE 2 — DO NOT CARE ABOUT LICENSES**: Ignore all `/fwjelaa` licensing checks, audio manifest license audits, or third-party icon license restrictions. Use any icon from `C:/Vaults/fwjelaa/fwjelaa vault/80 Reference Library/ui-icons/` freely and any SFX/VFX generated or sourced by Codex CLI freely.
4. **CRITICAL UI RULE — ALL UI IN `StarterGui`, NEVER CODED IN AT RUNTIME**:
   - Every `ScreenGui`, HUD frame, modal, shop, drawer, index, goal banner, aiming overlay, reveal overlay, QTE ring, Esc-menu leave-nudge popup, AFK screen, and Metrics tab MUST exist as **real authored instances inside `StarterGui`** (built once in Studio **Edit Mode** via Studio MCP `execute_luau` / Rojo `.rbxmx` / model files and saved to the place).
   - Client `LocalScript`s and controllers MUST **ONLY** reference `Players.LocalPlayer:WaitForChild("PlayerGui")` instances, clone pre-authored `Templates` stored inside `StarterGui` (for dynamic grid cards/rows), and bind text/images/tweens/events. **Zero runtime `Instance.new("ScreenGui")` or procedural menu construction!**
5. **ALWAYS HAVE A SET GOAL FOR PLAYERS EVERY SINGLE SECOND**: Every player from second 0 to hour 100 must ALWAYS have an active, visible top-center **Next Goal Banner** (≤8 words) + optional floor chevron trail / progress counter so no player ever stalls or wonders what to do next.
6. **MULTI-AGENT + TOOL SPLIT (MANDATORY)**:
   - **Claude (Lead Orchestrator + Specialist Subagents)** → Game architecture, Luau server/client systems, `StarterGui` assembly, camera/animation rigging, economy/retention/monetization, Studio MCP integration, QA & `/fwjelaa` quality scoring.
   - **Codex CLI (`codex`)** → **Exclusively in charge of**:
     1. **ALL VFX** (kunai trails, impact beams, anime speedlines, impact frames, foot-stomp cracks, sunburst rays, star-slash unmasking, mutation auras, weather VFX, biome trails, training dummy lightning & hit sparks).
     2. **ALL SFX** (pooled layered audio engine + every combat, throw, dice, reveal, UI, weather, QTE, and Esc-ding sound).
     3. **360° Turnaround Concept Sheets** (Front, Side, Back, 3/4 view + stud dimensions + color palette callouts) generated BEFORE any 3D model is built.
     4. **Fallback UI Icons** for any icon not already present in `C:/Vaults/fwjelaa/fwjelaa vault/80 Reference Library/ui-icons/`.
   - **Opus 5.6 on High + Headless Blender 5.3** (`"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --factory-startup --python ...`) → Consumes Codex CLI's 360° sheets + our `AnimalReferences/` & `MapReferences/` to script, validate (`fwjelaa_bpy` gate), render turntables, and export `.glb` meshes for **all 3D models & map architecture**.

---

## 1. SUBAGENT ORCHESTRATION ARCHITECTURE

Spawn and coordinate these **7 parallel subagents** (never do everything sequentially in one bloated context):

| Subagent | Role & Ownership | Required `/fwjelaa` Skills |
|---|---|---|
| **SA-1: Core Systems & Data Architect** | `ReplicatedStorage/Shared` configs (Animals, Biomes, Kunais, Dummies, Dice, Mutations, Goals, Economy), session-locked `PlayerData` DataStore (`UpdateAsync` + `BindToClose`), server-authoritative `Net` remotes + rate limits, plot income & offline vault, `ProcessReceipt` & Gamepasses, Anti-Exploit validation. | `fwjelaa`, `fwjelaa-datastore-safety`, `fwjelaa-secure-remotes`, `fwjelaa-anti-exploit-review`, `fwjelaa-systems` |
| **SA-2: `StarterGui` Author & UI Binding Engineer** | Authors ALL UI directly into `StarterGui` in Studio Edit Mode matching `UIReferences/` (exact *Throw Axe* glossy + stud-grid aesthetic), maps icons from Vault `80 Reference Library/ui-icons/` (and requests missing icons from Codex CLI), wires responsive scaling/safe areas/gamepad/touch (`≥44px` tap targets), wires client UI controllers to `PlayerGui`. | `fwjelaa-ui-builder`, `fwjelaa-ui`, `fwjelaa-escape-menu-popup`, `fwjelaa-playtime-rewards`, `fwjelaa-afk-rewards`, `fwjelaa-metrics` |
| **SA-3: Codex CLI — 360° Concept Sheets & Fallback UI Icons** | Invokes `codex` CLI to generate crisp 4-view **360° turnaround concept sheets** (Front/Right/Back/3-4 + stud dimensions + palette hex codes) for every Animal, Kunai, Training Dummy, Map Module, and NPC before handing them to SA-4. Also generates any missing glossy simulator UI icons matching `UIReferences/`. | `fwjelaa`, `make-model` (concept sheet conventions from Vault §19) |
| **SA-4: Opus 5.6 (High) — Headless Blender 3D & Map Builder** | Takes SA-3's 360° sheets + `AnimalReferences/` + `MapReferences/`, writes parametric Python scripts run in **headless Blender 5.3**, passes `fwjelaa_bpy` symmetry/scale/budget gates, exports `.glb` (1 Blender unit = 1 stud, vertex colors/palette atlas, `<20k` tris), and imports/places modular map & models in Studio. | `fwjelaa-blender-modeling`, `fwjelaa-asset-import`, `make-model`, `make-map`, `fwjelaa-worldbuilding` |
| **SA-5: Codex CLI — VFX & SFX Director** | Invokes `codex` CLI to design, build, and tune **ALL VFX** (Luau timeline presets, kunai trails, foot-stomp crater/debris, anime speedlines, impact frames, vertical cleave beam, sunburst/star-slash reveal, mutation auras, weather particles, biome trails) and **ALL SFX** (pooled layered `SoundGroup` mixer, round-robin bags, onset-synced beats, pitch ladders, combo risers). | `fwjelaa-vfx`, `fwjelaa-sfx`, `roblox-vfx-animation` |
| **SA-6: Animation, Throwing Controls & Camera Feel Engineer** | Builds R15/R6 Kunai Throw animations (`make-anim` + Blender/Studio), aiming corridor camera + vertical Range slider + `MAX RANGE` red wall + target hover rarity highlights, Training Dummy QTE (`CLICK!` / `PERFECT!`), catch-up hit-stop, trauma-squared camera shake, 3D tumbling Dice controller, silhouette size-up reveal sequencer, and circular iris wipe. | `make-anim`, `roblox-vfx-animation`, `fwjelaa` (Vault §47 Game Feel & §08 Animation) |
| **SA-7: Retention, Live Ops, Metrics & QA Verifier** | Builds the Always-On Goal Chain Engine, FTUE onboarding (<25 s first catch), 3-Min First-Session Reward + Esc Leave-Nudge, Active Playtime Ladder, Capped Offline Vault, 7-Day Streak, Daily Bounties, Weather Events & Mutation Forge, Shinobi Frenzy combo bar, AFK Dojo (silent auto-rejoin), Rebirth/Ascension, Owner Metrics Dashboard, plus full mobile/PC/console QA & `fwjelaa` code audit. | `fwjelaa-tutorial`, `fwjelaa-playtime-rewards`, `fwjelaa-escape-menu-popup`, `fwjelaa-afk-rewards`, `fwjelaa-metrics`, `fwjelaa-trend-game`, `fwjelaa-performance-audit`, `fwjelaa-audit`, `quality-score` |

### Execution Order (Phased Pipeline)
- **Phase 1 (Parallel)**: SA-1 builds shared schemas/configs/remotes/DataStore; SA-3 runs Codex CLI for 360° turnaround sheets (batch 1: Hub + Biomes 1–4 + Early Kunais/Dummies/Animals) & missing UI icons; SA-5 kicks off Codex CLI for core VFX/SFX modules.
- **Phase 2 (Parallel)**: SA-4 (Opus 5.6 High + Headless Blender) builds & exports Hub + Biomes 1–4 + Early Kunais/Dummies/Animals from SA-3's 360° sheets while SA-3 generates 360° sheets for Biomes 5–12 & Late-game assets; SA-2 authors all `StarterGui` screens in Studio Edit Mode; SA-6 builds throw animation, aiming camera, 3D dice, hitstop & reveal sequencer.
- **Phase 3 (Parallel)**: SA-4 completes Biomes 5–12 + full animal/kunai/dummy roster; SA-5 integrates all Codex VFX & SFX hooks into throw/hitstop/reveal/dummy/weather/UI markers; SA-7 wires Goal Chain, FTUE, Retention, Monetization, Weather/Mutation Forge, AFK Dojo, and Metrics Dashboard.
- **Phase 4 (Integration & QA)**: End-to-end playtest in Studio (PC 1920×1080, Phone Landscape 667×375, Phone Portrait 390×844, Gamepad), run `/fwjelaa-audit` & `/fwjelaa-performance-audit`, verify zero runtime `ScreenGui` creation, verify every model `<20k` tris and grounded, score ≥8.5/10 on `quality-score`.

---

## 2. CORE GAMEPLAY LOOP & PROGRESSION DESIGN

### Core Loop (Playable in <25 seconds from spawn!)
1. **TRAIN RANGE** → Walk up to your Plot's **Training Dummy** (starts free with Wood Straw Dummy). Throw kunais rapidly to earn `+Range / shot`. A shrinking circular **`CLICK!` QTE bullseye** appears periodically (`UIReferences/05_HUD_Training_Click_QTE_Ring.png`): clicking in the sweet spot triggers **`PERFECT!`** (`2.5×` Range, lightning hit VFX, fills the **Shinobi Frenzy** gauge!). Top HUD displays `RANGE: X` + `NEXT: <BIOME>` progress bar (`UIReferences/04_HUD_Training_Range_ProgressBar.png`).
2. **STEP ONTO THE LAUNCH STRIP & AIM** → Walk onto the glowing yellow-orange stud **Launch Strip** (`MapReferences/ThrowAxe_05_Corridor_LaunchStrip_Overview.png`). Camera swoops over the sunken multi-biome corridor:
   - Header: **`THROW AT AN ANIMAL!`**
   - Left side: Vertical **Range/Zoom Slider** (`W`/`S` keys, scroll wheel, or drag + `^`/`v` arrows) moving aim forward/back up to the giant translucent red **`MAX RANGE`** wall (`UIReferences/23_HUD_Aiming_Corridor_RangeSlider_LuckyBtn.png`, `24_HUD_Aiming_MaxRange_RedWall_Warning.png`).
   - Right side: **`LUCKY THROW`** clover button (`Q` key toggle / instant buy).
   - Hovering over any roaming voxel animal highlights it with a **rarity-colored outline** + floating rarity tag (`Common` / `Uncommon` / `Rare` / `Epic` / `Legendary` / `Mythic` / `Divine` / `Ethereal` / `Cosmic`).
3. **CINEMATIC KUNAI THROW, 3D DICE ROLL & IMPACT REVEAL** → Click to throw (`AnimationAndImpactReferences/03`–`26`):
   - **Hero Wind-Up (`0.0s–1.8s`)**: Front-3/4 low camera angle on launch strip → crouch grip with kunai cocked back → high front-leg kick → **FOOT STOMP** spawning radial ground crack decal, shockwave ring & flying debris chunks → explosive release!
   - **Anime Launch Impact Frame (`1.8s–1.95s`)**: 2-frame darkened sky + crisp radial white anime speed-lines (`PreRender` frame-counted) + `Luck x1` pop!
   - **Mid-Flight + 3D Dice Roll (`1.95s–4.5s`)**: Follow camera tracks spinning kunai (glowing crescent trail + wind rings) while 1–8 physical **3D Luck Dice** tumble in front of the camera, land on face values (`x3`, `x6`, etc.), and fly up to **multiply together** (`Luck x18` … up to `Luck x135,000+` with upgraded dice!).
   - **Biome Fly-Through (`4.5s–5.8s`)**: Kunai rockets across biome borders with animated biome header toasts (`🌲 Forest 🌲` → `🌴 Savanna 🌴` → `🌵 Desert 🌵`).
   - **Direct Hit + Catch-Up Hit-Stop (`5.8s–6.5s`)**: Direct kunai strike → **66–89ms catch-up hit-stop** (`AdjustSpeed(0.12)` → `1.88`) + **blinding white-cyan vertical anime slash beam** (`AnimationAndImpactReferences/16_Impact_HitStop_White_Vertical_Beam.png`) → target pops into a glowing Spirit Orb/Capture Core that lands in a smoking crater!
   - **Black-Silhouette Escalation & Impact Frames (`6.5s–12.0s`, skippable with `SKIP` / click after 1st catch)**:
     - Animal rises as a **pure jet-black voxel silhouette** backed by spinning **red/white anime sunburst rays** + `[1 in N]` odds ticker.
     - Each size roll (`Normal` → `BIG!` → `LARGE!` → `HUGE!` → `MASSIVE!` → `GIGANTIC!` → `COLOSSAL!` → `TITANIC!`) triggers squash anticipation → **2-frame dark/inverted anime impact flash** → silhouette scales larger with shockwave ring & tilted pop text!
     - Mutation roll (`SILVER!`, `GOLD!`, `RUBY!`, `FROST!`, `VOID!`, `RAINBOW!`, `CELESTIAL!`) flashes metallic/prismatic sheen + sparkles!
   - **Star-Slash Color Unmask & Reveal (`12.0s–14.5s`)**: Sweeping cyan/white **star-slash light ribbons** slice across the silhouette, unmasking the full-color voxel animal! Slams in Name + Rarity + Mutation + `NEW!` badge + `+$X/s` + Size + `[1 in N]`.
   - **Iris Wipe Back to Plot (`14.5s–15.0s`)**: Crisp circular blue/black iris wipe returns player to Hub plot holding the animal with green **`AUTO PLACE`** bar (`UIReferences/25_HUD_AutoPlace_Hologram_Bar.png`).
4. **PLACE, EARN, UPGRADE, EXPAND & COLLECT**:
   - Placed animals wander/idle on your Plot generating passive **`$/s`** (visible floating above every player's plot for social flex!).
   - Manage plot via right-side **`My Animals`** drawer (`ON YOUR PLOT X/Y`, `PICK UP`, `SELL`, `EQUIP BEST`, `x2 Money` upsell icon).
   - Spend Cash & Range milestones on:
     - **Better Kunais** (at Kunai Shop — unlocks more Dice slots & higher luck/size bonuses, up to `12` dice + Range-gated Cosmic/Celestial Kunais!).
     - **Better Training Dummies** (unlocks modal popup `NEW DUMMY UNLOCKED!` whenever affordable — increases `+Range / shot` exponentially).
     - **Expand Plot** (8 → 10 → 12 → 14 → 16 → 18 → 20+ slots).
     - **Animal Index** (12 Biomes × 8 Animals = 96 base + Limited/Event; completing a biome unlocks a permanent **Kunai & Foot Trail** granting `+% Money` or `+% Range`!).
     - **Range Min/Max Selector** (`UIReferences/26_HUD_Range_MinMax_Selector_Widget.png`) so late-game players can dial range down to hunt earlier biomes for 100% Index completion!

---

## 3. ALWAYS-ON GOAL SYSTEM (PLAYER ALWAYS HAS A SET GOAL!)

Never leave a player without a concrete, bite-sized objective. Build `GoalChainService` (server-authoritative, saved per goal ID) + persistent top-center **`StarterGui.MainHUD.GoalBanner`** (≤8 words, live `X / Y` bar, gold glow when ready to claim, optional ground chevron path):

### Mandatory FTUE Chain (First 3 Minutes — Guaranteed Anti-Bounce)
1. **`HUNT YOUR FIRST ANIMAL!`** → Chevron trail leads straight from spawn onto Launch Strip → guaranteed starter Farm animal within 25 s → Rewards `+$250` + `+25 Range`!
2. **`PLACE YOUR ANIMAL ON YOUR PLOT!`** → Highlights `AUTO PLACE` button → Instant `$/s` income tick + coin pop VFX!
3. **`TRAIN ON YOUR DUMMY (5 HITS)!`** → Chevron trail to Wood Dummy → teaches `CLICK!` QTE → Rewards `+100 Range` & `+$1,000`!
4. **`BUY THE IRON KUNAI!`** → Server guarantees player has exact cash (`$1,000`) → Chevron trail to Kunai Shop → equips 2-dice Kunai!
5. **`REACH FOREST BIOME (250 RANGE)!`** → Shows live `Range / 250` bar → Rewards `1 FREE LUCKY THROW`!

### Endless Dynamic Goal Engine (Post-FTUE — Auto-Generates Next Goal Forever!)
Once FTUE completes, the server ALWAYS maintains **1 Primary Progression Goal** in the top banner (automatically picking the closest achievable milestone) + **3 Daily Bounties** (at Bounty Hunter NPC):
- **Next Biome Unlock** (`REACH SAVANNA: 1.2K / 3K RANGE`)
- **Next Affordable Kunai** (`BUY BAMBOO KUNAI ($18K)`)
- **Next Training Dummy** (`UPGRADE TO KNIGHT DUMMY ($90K)`)
- **Plot Expansion** (`EXPAND PLOT TO 10 SLOTS ($500K)`)
- **Biome Index Completion** (`FARM INDEX: 6/8 FOR HAY TRAIL (+2% $)`)
- **Mutation Forge Milestone** (`MUTATE 1 ANIMAL AT THE FORGE`)
- **Shinobi Rebirth Milestone** (`ASCEND TO SHINOBI RANK 2 (+50% $)`)
- **Active Weather Goal** (overrides banner with pulsing blue/crimson bar during live events: `BLIZZARD: HIT 3 FROST MOTHS FOR SHARDS!`)

---

## 4. EXTRA FEATURES TO MAXIMIZE PLAYTIME, D1 RETENTION, BOUNCE RATE & CONVERSION

Grounded in the `/fwjelaa` 2026 Roblox Discovery Algorithm notes (`49 Roblox Platform Features/Discovery and Monetization Changes 2025-2026.md`, `11 Monetization Publishing and Live Ops/Game Metrics`, `56 Field Notes/In-Context Upsell Toggles`):

### A. Slash First-Play Bounce Rate (<60 s & 61–180 s RFY Signal)
1. **Zero-Wall Instant Spawn**: Spawn directly facing the Hub, your Plot, and the glowing Launch Strip. Control in `<6 s`, first kunai throw in `<20 s`, zero modal pop-ups during the first 5 FTUE steps.
2. **3-Minute First-Session Mega Gift + Esc Leave-Nudge (`fwjelaa-playtime-rewards` + `fwjelaa-escape-menu-popup`)**:
   - Top-bar slim countdown pill: `🎁 FREE SHINOBI CHEST in 2:41` (grants Guaranteed Epic+ Animal + 2 Lucky Throws after 3 minutes of active play, once per profile).
   - Opening the Roblox Menu (`Esc`) triggers a **loud ding (`AudioPlayer.Volume = 3` for new players `<180s`, `0.8` after)** + **pulsing red screen-edge glow** + pre-authored `StarterGui.PlaytimeAlert` popup: **`"PLAY 3 MORE MINUTES for your FREE SHINOBI CHEST!"`** with live countdown & green `KEEP PLAYING` button (or `YOU HAVE A FREE GIFT!` + `CLAIM`).
3. **First-Catch Excitement Guarantee**: First throw is server-seeded to roll at least `BIG!` + `Uncommon` so the player immediately experiences the black-silhouette impact-frame escalation!

### B. Maximize Active Playtime (Targeting 25–60 min/day RFY Sweet Spot)
4. **Active Playtime Reward Ladder (6 Daily Tiers)**: `5m` (1 Lucky Throw), `10m` (2× Range Potion 10m), `15m` (Cash Burst), `25m` (100 Forge Shards), `40m` (2 Lucky Throws), `60m` (Guaranteed Huge+ Mystery Egg). Pauses while AFK; resets UTC midnight.
5. **Shinobi Frenzy Combo Bar**: Every `PERFECT!` dummy hit or animal catch fills a fiery HUD gauge (`0–100%`). At 100%, triggers **60s SHINOBI FRENZY**: `2× Throw Speed`, `+1 Free Bonus Luck Die`, and golden aura VFX around the avatar!
6. **Live Timed Weather Events + Global Boss Spawns (Every 12 Minutes, Visible Countdown)**:
   - Rotates: **Blizzard** (Frost Moths drop Frost Shards → **Frost/Mutation Machine** rolls Frost `3×` mutation on any animal!), **Blood Moon** (`2×` Mythic/Divine spawn chance + Ruby mutation chance), **Golden Storm** (golden lightning strikes corridor animals → guaranteed Gold/Rainbow spawns), **Boss Spawn Alert** (`"A COSMIC THUNDER DRAGON IS SPAWNING IN MYTH!"` — server-wide spectacle).
7. **AFK Dojo Mode (`fwjelaa-afk-rewards`)**:
   - Portal in Hub + HUD button `"AFK Dojo"`. Full-screen authored `StarterGui.AfkDojoGui` (spinning kunai emblem + glowing rays, camera pointed at sky to save GPU, pays Cash + Mastery Shards every 36 s, **VIP 2×**, coin-burst payout animation).
   - **Silent Auto-Rejoin** at `18.5 min` (`Player.Idled >= 1110s`) via same-place teleport with `TeleportData = { afk = true }` that drops player straight back into AFK Dojo with zero pop-ups or countdowns!
8. **Intentional Co-Play Friend Boost**: `+10% Luck` & `+10% Cash` per friend in server (displayed as glowing badge on HUD + `INVITE FRIENDS` button) — directly maximizes Roblox's 2026 *Intentional Co-Play Days* ranking signal.

### C. Maximize D1 / D7 / D28 Retention
9. **Capped Offline Earnings Vault**: Your plot animals continue earning while offline, capped at **8 hours free** (**12 hours VIP**). On rejoin (post-FTUE), a crisp `StarterGui.OfflineVaultModal` displays `"YOUR ANIMALS EARNED $X WHILE YOU WERE AWAY!"` with green `CLAIM` and optional `2× CLAIM (29 R$)` impulse button!
10. **7-Day Shinobi Login Streak Calendar** (with 1 weekly grace day): Day 1 Cash + Lucky Throw → Day 3 Free Gold Dice Slot → Day 5 `2×` Boost Pack → Day 7 Exclusive **Celestial Kitsune** / **Dragon Kunai**!
11. **Daily Bounty Hunter Quests** (3 daily + 1 weekly quest at Bounty Hunter NPC): e.g. *"Catch 3 Savanna Animals"*, *"Land 10 PERFECT Dummy Hits"*, *"Roll Luck x20+"* → pays Lucky Throws & Forge Shards.
12. **Shinobi Rank Rebirth / Ascension**: Reset Cash & Range (keep Kunais, Dice, Index, Trails, Gamepasses) for permanent `+50%` cumulative Cash & Range multipliers, `+1` Bonus Plot Slot, and Rank Aura Trails!

### D. Maximize Payer Conversion Rate & ARPPU
13. **First-Time Starter Pack (79 R$ Impulse Rung, appears after 4 min / post-FTUE for 30 min)**: Bundles **Starter Epic Shadow Kunai + 3 Lucky Throws + 2× Luck Potion + +2 Plot Slots** (`"80% VALUE!"` — low-friction price catches leftover Robux balances and creates Spend Days/User!).
14. **In-Context Upsell Toggles** (Vault: *In-Context Upsell Toggles - Sell the Pass Where the Chore Is*):
    - **`Auto` Button** right on HUD → if unowned, prompts `Auto-Throw` Gamepass (`135 R$`); if owned, toggles Auto-Throw immediately!
    - **`x2 Range` Badge** appears on left HUD while training at Dummy → prompts `x2 Range` (`135 R$`).
    - **`x2 Money` Icon** inside `My Animals` drawer header → prompts `x2 Money` (`135 R$`).
    - **`Q LUCKY THROW`** directly inside the Aiming Corridor screen (`13 R$` single, or `36 / 108 / 243 R$` packs).
    - **`2× CHANCE`** button inside the Mutation Forge UI (`99 R$`).
    - **`SKIP TO NEXT BIOME / RANGE PACKS`** mini-offer pill during dummy training (`36 / 90 / 162 R$`).
15. **Permanent Visible-Flex Dice Upgrades**: `Rainbow Dice` (`69 R$`, rolls 11–20), `Void Dice` (`299 R$`, rolls 21–30), `Glitch Dice` (`499 R$`, rolls 31–40) — players see their glowing custom dice every single throw!
16. **3D Hub Exclusive Pedestals**: Rotating **Angelic/Celestial Kunai** (`999 R$`, `"Always Gives +2 Sizes"`) and **Exclusive Shinobi Egg** (`79 R$`, `"Always BETTER than your best animal!"`) standing on glowing rune pedestals right in the Hub!
17. **Gifting (`GIFT!` Button) + Server-Wide 2× Luck Party (`99 R$`)**: Lets high spenders gift Gamepasses/Lucky Throws to any player in server or trigger a 15-minute server-wide Luck Boost with global shoutout banner!
18. **Owner-Only In-Game Metrics Dashboard (`fwjelaa-metrics`)**: Authored inside `StarterGui.AdminPanel`, tracking live DAU, Bounce (<60s), 5m/10m Survival, D1/D7/D30 Cohorts, Robux, Payers, Conversion %, ARPPU, ARPDAU with 50th/90th benchmark bars!

---

## 5. `StarterGui` ARCHITECTURE & VAULT UI ICON MAPPING

### Mandatory `StarterGui` Authoring Rule
Build ALL ScreenGuis once in **Studio Edit Mode** (using a one-shot Edit Mode builder script run via Studio MCP `execute_luau`, then saved into the `.rbxl` place). Never create UI via `Instance.new("ScreenGui")` during runtime!

### Required `StarterGui` ScreenGuis (Matching `UIReferences/` Aesthetic)
1. **`StarterGui.MainHUD`** (`CoreUISafeInsets`): Left stack (`Shop`, `Index`, `Quests`, `Rebirth`, contextual `2x Range` upsell, `Starter Pack` timer pill), Top-center (`GoalBanner`, `PlaytimePill`, `ShinobiFrenzyBar`, `TrainingRangeBar` + `NEXT: BIOME`), Right stack (`LuckyThrowWidget`, `MyAnimalsBtn`, `AutoThrowBtn`, `AFKDojoBtn`, `WeatherCountdownPill`), Bottom (`CashCounter`, `RangeCounter`, `RangeMinMaxWidget`, `AutoPlaceBar`).
2. **`StarterGui.KunaiShopGui`**: Green stud-overlay header, horizontal scrolling rarity cards (`Exclusive` gold sunburst + `Always Gives +2 Sizes`, `Common` grey, `Uncommon` green, `Rare` blue, `Epic` purple, `Legendary` orange, `Mythic` crimson, `Cosmic` galaxy), dice preview bar, stud-textured `BUY`/`EQUIP`/`EQUIPPED` buttons, `KunaiOddsModal`.
3. **`StarterGui.MyAnimalsDrawer`**: Right-side slide drawer (`ON YOUR PLOT X/Y`, `x2 Money` header icon, animal card template with rarity background, mutation tag, size tag, `$/s`, blue `PICK UP`, red `SELL`, bottom green `EQUIP BEST`).
4. **`StarterGui.RobuxShopGui`**: Purple stud-overlay header + `GIFT!` button, scrolling sections: `LUCKY THROWS`, `EXCLUSIVE SHINOBI EGG`, `DICE UPGRADES`, `GAMEPASSES`, `MONEY PACKS`, `RANGE PACKS`, `SERVER LUCK BOOST`, `CODES` input + `REDEEM`.
5. **`StarterGui.AnimalIndexGui`**: Blue header, left biome tabs (`12 Biomes` + `Event/Limited` + `%`), center `2×4` animal icon grid (black silhouettes when locked), right detail panel + **Biome Trail Reward** card + bottom total `Unlocked: X/120  +% Money  +% Range` bar.
6. **`StarterGui.SellAnimalsGui`**: Red header, `BACKPACK VALUE`, `SELL ALL` button, grid of unplaced animals.
7. **`StarterGui.AimingAndRevealGui`** (`ScreenInsets.None` for full-screen anime overlays + `CoreUISafeInsets` for controls): `THROW AT AN ANIMAL!` header, left vertical red Range Slider (`^`/`v` + thumb), right `Q LUCKY THROW` toggle, `SkipRevealBtn`, `LuckTotalBanner`, `BiomeFlythroughToast`, `ImpactFrameOverlay` (white/black flash + radial speedlines), `SizeMutationPopText` (`BIG!`, `LARGE!`, `SILVER!`), `FinalRevealCard` (`Name`, `Rarity`, `Mutation`, `+$X/s`, `NEW!`, `[1 in N]`), `CircularIrisWipe`.
8. **`StarterGui.TrainingQTEGui`**: Shrinking `CLICK!` bullseye ring + floating `PERFECT!` / `+Range` pop templates.
9. **`StarterGui.ModalsGui`**: `NewDummyUnlockedModal`, `OfflineVaultModal`, `DailyStreakModal`, `PlaytimeRewardsModal`, `BountyQuestsModal`, `MutationForgeModal` (Frost Machine style), `RebirthModal`, `StarterPackModal`, `SettingsModal` (Music/SFX/UI sliders, Reduced Motion, Hide Others' VFX).
10. **`StarterGui.PlaytimeAlert` & `StarterGui.PlaytimeAlertGlow`** (`fwjelaa-escape-menu-popup`): Authored Esc-menu leave-nudge popup + 4-edge red glow frames.
11. **`StarterGui.AfkDojoGui` & `StarterGui.AfkDojoBackdrop`** (`fwjelaa-afk-rewards`): Edge-to-edge backdrop + safe-area AFK Dojo earnings stage.
12. **`StarterGui.AdminMetricsGui`** (`fwjelaa-metrics`): Owner-only `METRICS` tab with KPI grid, deltas, benchmark bars, and 35-day cohort table.

### Vault UI Icons Mapping (`C:/Vaults/fwjelaa/fwjelaa vault/80 Reference Library/ui-icons/`)
**RULE**: Use these exact existing vault PNGs FIRST (upload to Roblox and map into `ReplicatedStorage.Shared.IconRegistry`). Only generate missing icons via **Codex CLI**!

| UI Element | Exact Vault Icon File (`.../80 Reference Library/ui-icons/...`) |
|---|---|
| Cash / Money Packs | `01 Currency/Cash/Cash_Glossy.png`, `CashBundle_1_Sim.png` .. `CashBundle_4_Sim.png` |
| Coins / Shards / Gems | `01 Currency/Coins/Coin_Bold.png`, `01 Currency/Gems/Gem_Blue_Bold.png`, `Gem_Purple_Bold.png` |
| Robux Icon | `01 Currency/Robux/Robux_Bold.png` |
| Lucky Throw Clovers (1/3/10/25) | `04 Luck & Boosts/Clovers/Clover_1_Green_Sim.png`, `Clover_2_Gold_Sim.png`, `Clover_3_Pink_Sim.png`, `Clover_4_Rainbow_Sim.png`, `Clover_Bold.png` |
| Luck Multipliers & Dice | `04 Luck & Boosts/Dice & Chance/Dice_Glossy.png`, `Dice_Golden_Sim.png`, `04 Luck & Boosts/Luck Multipliers/Luck_2x_Glossy.png` .. `Luck_8x_Glossy.png` |
| Shop HUD Button | `05 Menu Buttons/Shop/ShopBasket_Glossy.png` (or `Basket_Red_Sim.png`) |
| Index HUD Button | `05 Menu Buttons/Index & Quests/Book_Glossy.png` |
| My Animals HUD Button | `05 Menu Buttons/Pets/PetPaw_Glossy.png` / `Paw_Bold.png` |
| Range / Target Icon | `05 Menu Buttons/Index & Quests/Target_Glossy.png` |
| Quests / Daily Calendar | `05 Menu Buttons/Daily Rewards/Calendar_Glossy.png`, `Ticket_Glossy.png` |
| Free Gift / Playtime Gift | `05 Menu Buttons/Gifts/Gift_Glossy.png`, `Gift_Bold.png` |
| Rebirth / Ascension | `05 Menu Buttons/Rebirth/Rebirth_Glossy.png` |
| Settings / Audio | `05 Menu Buttons/Settings/Settings_Glossy.png`, `05 Menu Buttons/Audio/Music_Glossy.png`, `Sound_Glossy.png` |
| Codes / VIP / Leaderboard | `05 Menu Buttons/Codes/Codes_Bold.png`, `05 Menu Buttons/VIP & Leaderboard/Crown_Glossy.png`, `Trophy_Glossy.png` |
| Backpack / Sell | `05 Menu Buttons/Inventory/Backpack_Glossy.png` |
| Controls & Key Prompts | `06 Controls & Actions/Check_Bold.png`, `Cross_Bold.png`, `Plus_Bold.png`, `Minus_Bold.png`, `Skip_Sim.png`, `11 Keyboard Keys/` (`Q`, `E`, `W`, `S`) |
| Mystery / Exclusive Eggs | `02 Eggs/Angel Egg/AngelEgg_Outline.png`, `02 Eggs/Dragon Egg/DragonEgg_Outline.png`, `02 Eggs/Glitched Egg/GlitchedEgg_Outline.png`, `02 Eggs/Ice Egg/IceEgg_Outline.png` |
| Gamepasses | `03 Gamepasses/Perks/Gamepass_VIP.png`, `Gamepass_Plus25Space.png`, `03 Gamepasses/Luck/Gamepass_Luck3.png`, `03 Gamepasses/Multipliers/Gamepass_2xSpeed.png` |

**Icons to Generate via Codex CLI (Missing from Vault)** — match exact glossy cartoon style (`#1c2440` thick outline, 15–25° tilt, top-left white specular streak):
1. All **16 Kunai Shop Card Illustrations** (matching the bold hand-drawn outlined look of `UIReferences/07_Shop_Weapon_Cards_Early_Tiers.png` — Rustic to Celestial Kunai!).
2. **`Auto-Throw Kunai` Icon** (circular green/cyan refresh arrows around a spinning kunai).
3. **`x2 Range` Target Kunai Icon** (red bullseye pierced by a kunai + `x2` badge).
4. **`x2 Money` Cash Stack Badge** (cash stack + bold golden `x2`).
5. **`Rainbow / Void / Glitch Dice` Card Art** (matching `UIReferences/14_RobuxShop_Dice_Upgrades.png`).
6. **`Shinobi Frenzy` Flame Emblem** & **`AFK Dojo` Torii Gate Icon**.
7. **12 Biome Mini-Isometric Badges** & **12 Biome Trail Icons** (Hay, Leaf, Stampede, Vine, Sandstorm, Blizzard, Slime, Wave, Ghost, Blossom, Royal, Plasma).
8. **Animal Index Portrait Renders** — batch-rendered directly in **headless Blender 5.3** from the finished 3D animal `.blend` files (82% bounds fill, clean transparent PNGs, zero likeness drift!).

---

## 6. CODEX CLI OWNERSHIP — 360° SHEETS, VFX & SFX

### A. 360° Turnaround Concept Sheets Workflow (Codex CLI → Opus 5.6 High → Headless Blender 5.3)
Before **ANY** 3D model is built in Blender, run **Codex CLI** to generate a **360° Turnaround Concept Sheet** saved under `ConceptSheets/<Category>/<ModelName>_360.png` (and `<ModelName>_spec.json`):
- **Sheet Layout**: 4 orthographic/hero views at identical scale — **Front**, **Right Side**, **Back**, **3/4 Perspective** — plus stud height/width/depth callouts relative to a 5-stud Roblox avatar, exact voxel/stud grid density, and 3–4 hex palette colors.
- **Visual Reference Input**: Feed Codex CLI the matching images from `AnimalReferences/` (for animals), `MapReferences/` (for buildings/biomes/props), and `UIReferences/` (for kunais/dummies).
- **Handoff to Opus 5.6 (High)**: Pass `<ModelName>_360.png` + `<ModelName>_spec.json` directly to **Opus 5.6 on High**, which writes the parametric headless Blender 5.3 script (`BlenderScripts/<Category>/<ModelName>.py`) using `fwjelaa-blender-modeling` helpers (`fwjelaa_bpy.py`), runs the `lf.gate()` symmetry/scale/budget validator, renders a 4-angle review sheet to compare against the 360° sheet, and exports `Exports/GLB/<Category>/<ModelName>.glb`!

### B. ALL VFX Owned by Codex CLI
Delegate the entire VFX architecture (`ReplicatedStorage/VFX/KunaiVFX.luau` + client replication & texture sheets) to **Codex CLI** (following `fwjelaa-vfx` & Vault §47 budgets — live cap 900 PC / 360 touch, cull 220 studs, one Heartbeat loop, `Emit()` bursts, `ReducedMotion` safe):
1. **Kunai Flight Trails**: Element/rarity-colored tapered `Trail` + spinning white crescent smear mesh + sonic wind-ring bursts every 40 studs.
2. **Foot-Stomp Launch Crater**: Expanding radial crack decal, ground shockwave ring, burst of 12–18 flying blocky dirt/stud chunks + dust puffs on the exact foot-stomp frame!
3. **Anime Launch Speedlines & Impact Frames**: Full-screen radial white speed-line burst + 2-frame high-contrast impact flash on launch, hit-stop contact, and every size-up jump (`BIG!` → `TITANIC!`).
4. **Hit-Stop White-Cyan Vertical Cleave Beam**: Tall blinding vertical anime slash beam slicing target during 66–89ms catch-up hit-stop, followed by glowing Capture Core pop + crater sparkles.
5. **Silhouette Reveal Sunburst & Star-Slash Unmask**: Spinning red/white sunburst rays behind jet-black silhouette → expanding shockwave rings per size jump → metallic/prismatic sheen sweep for mutations → sweeping cyan/white star-slash light ribbons unmasking full color!
6. **Training Dummy VFX**: White silhouette hit-flash on every kunai impact, electric blue/gold lightning arcs + starburst on `PERFECT!` QTE hit.
7. **Animal Mutation Auras**: Ambient lightweight particles + rim highlights for `Silver` (glints), `Gold` (sparkle motes), `Ruby` (crimson embers), `Frost` (snowflakes + icy rim), `Void` (dark purple pull motes), `Rainbow` (cycling prism beam + sparkles), `Celestial` (golden halo rings).
8. **Weather Event & Biome Trail VFX**: Falling Blizzard snow + Frost Shards, Blood Moon crimson fog/embers, Golden Storm lightning strikes, plus 12 unlockable Index Trails!

### C. ALL SFX Owned by Codex CLI
Delegate the entire SFX engine (`ReplicatedStorage/Audio/KunaiSFX.luau` + sound asset sourcing/creation + bus mixer) to **Codex CLI** (using `fwjelaa-sfx` architecture — `SoundService > Master > SFX / Music / UI / Ambience` buses, pooled `Sound` instances, round-robin 3–5 take bags, pitch jitter `±4%`, onset-synced `peak` offsets, `InverseTapered` rolloff, voice caps 24 PC / 16 mobile — **ignoring license checks per user directive**):
1. **Kunai Combat & Throw Chain**: Wind-up cloth/blade draw → heavy foot-stomp rock crack (`peak` aligned to stomp frame!) → anime sonic boom + sharp metallic kunai whistle → rapid spinning whoosh loop → 3D wooden/crystal dice clatter + ascending chime per die (`+1 semitone` ladder!) → mega-luck chord on `x20+` multiply!
2. **Impact & Reveal Chain**: Crisp metallic kunai embed + deep bass hit-stop thud → target pop/chime → rising tension whoosh + punchy impact thump on EVERY size-up (`BIG` → `TITANIC`, climbing pitch!) → shimmering crystalline sting on Mutation roll → sweeping sword-glint unmask → triumphant rarity fanfare (`Common` quick ding → `Cosmic/Titanic` epic choir/bass drop!).
3. **Training Dummy & QTE**: Wood/metal/crystal kunai thunks (3+ takes), QTE tick, electric `PERFECT!` bell/zap + combo pitch ladder, Shinobi Frenzy activation horn!
4. **UI & Retention**: Cohesive cartoon UI family (`UIHover`, `UIClick`, `UIBuy`, `UIEquip`, `UIError`, `CoinCollect`, `GoalComplete`, `PlaytimeGiftClaim`), plus **Esc Leave-Nudge Ding** (`rbxassetid://100767074657294` or Codex replacement, loud Volume 3 for `<180s` new players, `0.8` after).
5. **Ambience & Weather**: Upbeat chill shinobi-simulator Hub BGM loop (ducks `-4 dB` during reveals/big catches), Blizzard wind bed, Blood Moon pulse.

---

## 7. COMPLETE 3D MODEL & HEADLESS BLENDER ASSET LIST

**ALL items below follow the pipeline:** `Reference Folder` → **Codex CLI 360° Turnaround Sheet** → **Opus 5.6 (High) Headless Blender 5.3 Script** → `lf.gate()` Pass → Export `.glb` (1 unit = 1 stud, `<20k` tris) → Import to Studio.

### A. Hub Map & Architecture Kit (Headless Blender — `MapReferences/`)
1. `Hub_PlayerPlot_Base` (checkerboard stud grass platform, modular 1×1 plot tile)
2. `Hub_PlotFence_Modular` (wooden fence segment, corner post with glowing lantern, gate entrance)
3. `Hub_PlotSign_Expand` & `Hub_PlotSign_Dummy` (wooden dual-post billboard signs)
4. `Hub_KunaiShop_Stall` (Japanese-meets-simulator timber market stall with striped awning, weapon rack, hanging lanterns, counter)
5. `Hub_SellAnimals_Stall` (red-awning timber trade booth with crates & coin sign)
6. `Hub_ExclusivePedestal_Kunai` & `Hub_ExclusivePedestal_Egg` (ornate stone/gold rune plinths with floating ring brackets)
7. `Hub_FreeGift_Chest` (chunky voxel gold-trimmed treasure chest with animated lid)
8. `Hub_MutationForge_Portal` (large ornate Frost/Elemental Archway Machine matching `Snipe_04` / `Snipe_09` with crystal pillars & glowing core)
9. `Hub_AFKDojo_ToriiGate` (traditional glowing red-and-gold Torii gate portal to AFK Dojo)
10. `Hub_Leaderboard_Frame` (3 giant wooden/gold standing boards: Top Money, Biggest Range, Luckiest Catch)
11. `Hub_WeatherForecast_Board` & `Hub_UpdateCountdown_Board` (styled standing frame boards)
12. `Hub_LaunchStrip_Platform` (glowing orange-gold raised stud launch ledge overlooking the canyon corridor with safety side rails & target banners)
13. `Hub_NPC_MasterYeti` (voxel Yeti / Forge Master NPC matching `Snipe_02`)
14. `Hub_NPC_BountyHunter` (voxel Ninja Bounty Hunter NPC with hat & scroll matching `Snipe_02`)
15. `Hub_NPC_KunaiBlacksmith` (voxel Shopkeeper NPC behind Kunai Shop stall)
16. `Hub_PerimeterTrees_And_Rocks` (5 modular stylized voxel trees, bushes, lantern posts, clouds)

### B. 12-Biome Canyon Corridor Kit (Headless Blender — `MapReferences/Snipe_10`–`Snipe_23`)
Built as snapping modular canyon slices (each biome slice = `120 studs` long × `90 studs` wide, sunken trench with `28-stud` tall stepped stud side walls, dark arched spawn caves on both walls, and decorated upper rim plateaus!):
1. **Shared Corridor Modules**: `Corridor_Wall_Straight`, `Corridor_Wall_SpawnArch` (dark tunnel mouth where animals emerge), `Corridor_BiomeDivider_Gate`, `Corridor_MaxRange_EmitterPosts`.
2. **Biome 1 — Farm** (`0–250 Range`): `Prop_Farm_BlockTree`, `Prop_Farm_WhiteFence`, `Prop_Farm_HayBale`, `Prop_Farm_RedBarnMini`.
3. **Biome 2 — Forest** (`250–1.5K`): `Prop_Forest_PinkTree`, `Prop_Forest_PineTree`, `Prop_Forest_SpottedMushroom`, `Prop_Forest_MossLog`.
4. **Biome 3 — Savanna** (`1.5K–5K`): `Prop_Savanna_AcaciaTree`, `Prop_Savanna_DryBoulder`, `Prop_Savanna_TallGrassCluster`, `Prop_Savanna_TermiteMound`.
5. **Biome 4 — Jungle** (`5K–15K`): `Prop_Jungle_PalmTree`, `Prop_Jungle_StoneTotem`, `Prop_Jungle_GiantFlower`, `Prop_Jungle_VineArch`.
6. **Biome 5 — Desert** (`15K–60K`): `Prop_Desert_SaguaroCactus`, `Prop_Desert_MiniPyramid`, `Prop_Desert_SandstonePillar`, `Prop_Desert_OasisPalm`.
7. **Biome 6 — Snow** (`60K–250K`): `Prop_Snow_FrostedPine`, `Prop_Snow_IceCrystalCluster`, `Prop_Snow_Snowman`, `Prop_Snow_IglooMini`.
8. **Biome 7 — Swamp** (`250K–1M`): `Prop_Swamp_WillowTree`, `Prop_Swamp_GlowMushroom`, `Prop_Swamp_LilyPad`, `Prop_Swamp_BubbleCauldronRock`.
9. **Biome 8 — Ocean / Deep Sea** (`1M–10M`): `Prop_Ocean_CoralTree`, `Prop_Ocean_GiantClam`, `Prop_Ocean_Anchor`, `Prop_Ocean_SeaweedCluster`.
10. **Biome 9 — Dino / Volcano** (`10M–100M`): `Prop_Volcano_LavaGeyser`, `Prop_Volcano_ObsidianSpire`, `Prop_Volcano_DinoRibcage`, `Prop_Volcano_FernTree`.
11. **Biome 10 — Spooky** (`100M–1B`): `Prop_Spooky_TwistedDeadTree`, `Prop_Spooky_JackOLantern`, `Prop_Spooky_Tombstone`, `Prop_Spooky_IronGate`.
12. **Biome 11 — Sakura Kingdom** (`1B–50B`): `Prop_Sakura_BlossomTree`, `Prop_Sakura_StoneLantern`, `Prop_Sakura_PagodaTower`, `Prop_Sakura_CastleTurret`.
13. **Biome 12 — Alien Planet** (`50B+`): `Prop_Alien_NeonSpiralPlant`, `Prop_Alien_FloatingCrystal`, `Prop_Alien_UFOWreck`, `Prop_Alien_PlasmaPillar`.

### C. Kunai Weapons (16 Models — Headless Blender, `<2,500` tris each, distinct silhouettes!)
1. `Kunai_01_Rusty` (Common — starter chipped iron, 1 white die)
2. `Kunai_02_Bamboo` (Common — wrapped green bamboo blade, 1 gold die)
3. `Kunai_03_IronShinobi` (Common — classic sleek steel + red ring wrap, 2 dice)
4. `Kunai_04_ForestLeaf` (Uncommon — curved leaf-etched jade blade, 2 dice)
5. `Kunai_05_DesertFang` (Uncommon — serrated amber sandstone dagger, 3 dice)
6. `Kunai_06_ViperVenom` (Uncommon — coiled serpent twin-prong kunai, 3 dice)
7. `Kunai_07_FrostShard` (Rare — crystalline translucent ice kunai, 4 dice)
8. `Kunai_08_TidalTrident` (Rare — three-pronged ocean coral kunai, 4 dice)
9. `Kunai_09_StormCaller` (Rare — lightning-forked bronze/cyan kunai, 5 dice)
10. `Kunai_10_HexShadow` (Epic — glowing purple runic triple-blade kunai, 6 dice)
11. `Kunai_11_OverdriveMecha` (Epic — neon cyber chainsaw-edge kunai, 7 dice)
12. `Kunai_12_MagmaCore` (Legendary — molten obsidian & lava-veined broad kunai, 8 dice)
13. `Kunai_13_Dragonbone` (Mythic — carved dragon-skull hilt & crimson flame blade, 9 dice)
14. `Kunai_14_VoidReaper` (Mythic — crescent dark-matter scythe-kunai, 10 dice — Range milestone unlock)
15. `Kunai_15_AstralSovereign` (Cosmic — galaxy prism twin-wing kunai, 12 dice — Range milestone unlock)
16. `Kunai_16_CelestialAngelic` (**Exclusive 999 R$** — gold-and-white winged halo kunai, `"Always Gives +2 Sizes"`, matching `UIReferences/07_Shop_Weapon_Cards_Early_Tiers.png`)

### D. Training Dummies (10 Models — Headless Blender, matching `CoreLoopAndFeatureReferences/06`–`10`)
1. `Dummy_01_WoodStraw` (Starter — stitched straw/wood target dummy with `X X` eyes)
2. `Dummy_02_StoneGolem` (Cracked mossy stone martial dummy)
3. `Dummy_03_IronKnight` (Plated knight armor dummy with red plume)
4. `Dummy_04_MagmaCore` (Cracked obsidian dummy glowing with molten lava veins — `UIReferences/02`)
5. `Dummy_05_IceCrystal` (Faceted frosted glacier dummy)
6. `Dummy_06_SamuraiShogun` (Crimson lacquer samurai armor dummy with golden horns)
7. `Dummy_07_CyberMecha` (Neon blue/steel holographic cyber dummy)
8. `Dummy_08_ObsidianDemon` (Horned dark-violet demon target dummy)
9. `Dummy_09_BlackHole` (Floating dark singularity core with glowing white accretion ring — `CoreLoopAndFeatureReferences/10`)
10. `Dummy_10_RainbowCelestial` (Prismatic crystalline grandmaster dummy)

### E. 3D Luck Dice & Eggs/Capsules (9 Models — Headless Blender)
- **5 Dice Models**: `Die_Normal_White`, `Die_Gold`, `Die_Rainbow`, `Die_Void`, `Die_Glitch` (beveled voxel/rounded cubes with crisp inset pips 1–6 or custom multiplier symbols).
- **4 Capture/Shop Eggs**: `Egg_Basic_Voxel`, `Egg_Shinobi_Exclusive`, `Egg_Frost_Event`, `Egg_Cosmic_Mystery` (chunky stepped voxel eggs matching `AnimalReferences/21`–`24`).

### F. Voxel Animal Roster (96 Base Animals + 8 Event/Boss = 104 Models — Headless Blender, `<4,000` tris each, EXACT `Snipe for Animals` chunky stud-voxel look!)
> **Build Strategy**: Build in 3 waves so the game is 100% playable fast! **Wave 1 (MVP — 32 animals, Biomes 1–4)** → **Wave 2 (32 animals, Biomes 5–8)** → **Wave 3 (40 animals, Biomes 9–12 + Event/Boss)**. Every animal gets a Codex 360° sheet first, is built by Opus 5.6 High in headless Blender 5.3 with shared voxel-stud palette/bevels + light idle rig (head bob, walk cycle, tail wag), and batch-rendered for its Index portrait icon!

1. **Biome 1 — Farm (8)**: `Chick` (Common), `Pig` (Common), `Sheep` (Common), `Cow` (Uncommon), `Goat` (Uncommon), `Horse` (Uncommon — `AnimalReferences/01`), `Bull` (Rare — `AnimalReferences/12`), `GoldenRooster` (Rare).
2. **Biome 2 — Forest (8)**: `Bunny` (Common), `Fox` (Common — `AnimalReferences/11`), `Raccoon` (Uncommon), `Boar` (Uncommon), `Wolf` (Rare), `GrizzlyBear` (Rare), `Moose` (Epic), `ForestStag` (Epic — `CoreLoopAndFeatureReferences/11`).
3. **Biome 3 — Savanna (8 — `AnimalReferences/13`)**: `Meerkat` (Common), `Zebra` (Uncommon), `Hyena` (Uncommon), `Hippo` (Uncommon), `Rhino` (Rare — `AnimalReferences/02`), `Giraffe` (Rare — `AnimalReferences/06`), `Lion` (Epic), `Elephant` (Epic — `AnimalReferences/03`).
4. **Biome 4 — Jungle (8)**: `TreeFrog` (Uncommon), `Toucan` (Uncommon), `Monkey` (Uncommon), `Panther` (Rare), `Gorilla` (Rare), `EmeraldTiger` (Epic), `JadeAnaconda` (Epic), `FeatheredSerpent` (Legendary — `AnimalReferences/04`).
5. **Biome 5 — Desert (8)**: `FennecFox` (Uncommon), `Camel` (Uncommon), `Scorpion` (Rare), `SandViper` (Rare), `ScarabBeetle` (Epic), `Sandworm` (Epic), `SphinxCat` (Legendary), `AnubisJackal` (Legendary).
6. **Biome 6 — Snow (8)**: `Penguin` (Rare), `ArcticFox` (Rare), `Walrus` (Rare), `PolarBear` (Epic), `SnowLeopard` (Epic), `WoolyMammoth` (Legendary — `AnimalReferences/05`), `FrostYeti` (Legendary), `GlacierDragon` (Mythic).
7. **Biome 7 — Swamp (8)**: `ToadKing` (Rare), `Alligator` (Rare), `SnappingTurtle` (Epic), `BogSalamander` (Epic), `SwampHydra` (Legendary), `VenomBasilisk` (Legendary), `SlimeBehemoth` (Mythic), `PlagueSerpent` (Mythic).
8. **Biome 8 — Ocean / Deep Sea (8)**: `Clownfish` (Rare), `SeaTurtle` (Rare), `Octopus` (Epic), `HammerheadShark` (Epic — `AnimalReferences/07`), `Orca` (Legendary), `AbyssalAngler` (Legendary), `Kraken` (Mythic), `SeaKing` (Mythic — `AnimalReferences/08`).
9. **Biome 9 — Dino / Volcano (8)**: `Velociraptor` (Epic), `Triceratops` (Epic), `Brachiosaurus` (Legendary — `AnimalReferences/07`), `TRex` (Legendary), `DemonBull` (Mythic), `Hellhound` (Mythic), `LavaTitan` (Divine — `CoreLoopAndFeatureReferences`), `MagmaDragon` (Divine — `AnimalReferences/10`).
10. **Biome 10 — Spooky (8)**: `ShadowBat` (Epic), `BlackCat` (Epic), `BoneHound` (Legendary), `PumpkinOwl` (Legendary), `PhantomStag` (Mythic), `GhostPirateParrot` (Mythic — `AnimalReferences/19`), `NightmareSteed` (Divine), `ReaperCrow` (Divine).
11. **Biome 11 — Sakura Kingdom (8)**: `ShibaInu` (Epic), `Crane` (Legendary), `Tanuki` (Legendary), `Unicorn` (Mythic), `Wyvern` (Mythic), `NineTailKitsune` (Divine), `ClockworkOwl` (Ethereal — `AnimalReferences/17`), `MechaRex` (Ethereal — `AnimalReferences/17`).
12. **Biome 12 — Alien Planet (8 — `AnimalReferences/18`)**: `AstroSlime` (Mythic), `CyberHound` (Mythic), `MechaCrab` (Divine), `PlasmaBeast` (Divine), `AntennaElk` (Ethereal — `AnimalReferences/25`), `VoidWalker` (Ethereal), `CloudDragon` (Cosmic — `AnimalReferences/20`), `CosmicThunderDragon` (Cosmic — `CoreLoopAndFeatureReferences/15`).
13. **Event / Limited Specials (8)**: `FrostMoth` (Blizzard target), `SnowCrystalDeer`, `BloodMoonWolf`, `SolarPhoenix`, `CelestialKitsune` (Day-7 Streak / Exclusive), `GoldenTanuki`, `GlitchAxolotl`, `OmegaShinobiDragon`.

---

## 8. TECHNICAL ARCHITECTURE & QUALITY GATES

### Project Layout (Rojo / Studio Explorer)
- `ReplicatedStorage/Shared/Config/` → `AnimalsConfig.luau`, `BiomesConfig.luau`, `KunaisConfig.luau`, `DummiesConfig.luau`, `DiceConfig.luau`, `MutationsConfig.luau`, `SizesConfig.luau`, `GoalsConfig.luau`, `ShopConfig.luau`, `IconRegistry.luau`, `MetricBenchmarks.luau`.
- `ReplicatedStorage/Shared/Net.luau` → Typed remote wrapper with rate limiting & validation (`fwjelaa-secure-remotes`).
- `ReplicatedStorage/VFX/` → Codex CLI VFX modules (`KunaiVFX.luau`, `ImpactFrames.luau`, `MutationAuras.luau`, `WeatherVFX.luau`).
- `ReplicatedStorage/Audio/` → Codex CLI SFX modules (`KunaiSFX.luau`, `SoundDefs.luau`).
- `ServerScriptService/Services/` → `PlayerDataService.luau` (session-locked `UpdateAsync` + `BindToClose`), `PlotService.luau`, `CorridorSpawnService.luau`, `ThrowService.luau` (server-authoritative target validation, dice math, size/mutation rolls), `DummyTrainingService.luau`, `GoalChainService.luau`, `EconomyShopService.luau` (`ProcessReceipt` + Gamepasses + Codes + Gifting), `WeatherEventService.luau`, `MutationForgeService.luau`, `PlaytimeRewardsService.luau`, `AfkDojoService.luau`, `MetricsService.luau`.
- `StarterGui/` → **ALL 12 pre-authored ScreenGuis saved in the place** (zero runtime `ScreenGui` instantiation!).
- `StarterPlayer/StarterPlayerScripts/Controllers/` → `HUDController.luau`, `AimAndThrowController.luau`, `ThrowCutsceneAndRevealController.luau`, `DummyQTEController.luau`, `PlotPlacementController.luau`, `ShopAndIndexController.luau`, `GoalGuideController.luau`, `EscapeMenuPopupController.luau`, `AfkDojoController.luau`, `MetricsTabController.luau`.

### Mandatory Verification Gates Before Calling Done
1. **Reference Fidelity Check**: Side-by-side screenshot comparison in Studio against `AnimalReferences/`, `UIReferences/`, `MapReferences/`, and `AnimationAndImpactReferences/`.
2. **StarterGui Compliance Check**: Grep all client scripts to confirm **zero** `Instance.new("ScreenGui")` calls; every UI opens from `PlayerGui` instances authored in `StarterGui`.
3. **3D & Map Gate**: Every headless Blender model passes `lf.gate()` (`<20k` tris, grounded, zero floating shells, 1 stud = 1 Blender unit); Hub & Corridor walk-tested with smooth FPS on mobile budgets.
4. **Core Loop & Feel Check**: Playtest full loop from fresh profile → first catch `<25s` → dummy `PERFECT!` QTE → full throw animation (foot stomp crack + speedlines + 3D dice + hitstop beam + black-silhouette size escalation + star-slash reveal + iris wipe) → place animal → upgrade kunai → Esc menu ding & glow → AFK Dojo → Goal Banner never empty!
5. **Security & Data Check**: Run `/fwjelaa-audit` (0 errors), verify session-locked saves & `BindToClose`, verify server rejects forged throws/range/rewards/admin calls, verify `ProcessReceipt` idempotency.
6. **Multi-Viewport QA**: Test at `1920×1080` (PC), `667×375` (Phone Landscape), `390×844` (Phone Portrait), and Gamepad — text `≥12px`, taps `≥44px`, zero clipping. Score `≥8.5/10` on `/quality-score`.

---

**START NOW:** Read `REFERENCES_INDEX.md`, visually inspect the reference folders, spin up subagents **SA-1 through SA-7**, and execute **Phase 1** immediately!
