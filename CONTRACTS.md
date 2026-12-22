# Build contracts

Shared rules for every agent. `MASTER_PROMPT_CLAUDE.md` is the spec; where the two differ, this file wins.
To change a contract, ask the lead. Never change one silently.

## 1. Decisions that override the spec
- **PolicyService check is IN.** Server reads `ArePaidRandomItemsRestricted` per player (pcall, treat failure as restricted) and sets the player attribute `PaidRandomRestricted`. Restricted players cannot buy or use paid random items (Lucky Throws, Shinobi Egg, dice upgrades, Forge 2x chance, server luck, starter pack's random parts). They get the free earnable path, and the button says so. Everyone sees numeric odds that sum to 100%, computed from the same tables the server rolls.
- **All visible 3D is made in Blender.** No visible Parts, Unions or generated Roblox meshes in the map or on props. Allowed in Studio: invisible collision and trigger parts, attachments, lights, particles, beams, decals and SurfaceGuis.
- **First throw by about 10 s**, reveal finished by about 25 s for a new player.
- **Prices:** Bamboo $500, Iron $1,000. **Savanna** unlocks at 1.5K Range. **Index total** is 104.
- **SFX** use `Sound` + `SoundGroup` (pooled). The Esc ding uses the Audio API, as its skill ships it.
- Never publish the game. Never invent an asset id: unknown ids are `"rbxassetid://0"` with a `-- TODO asset` comment and a row in `Exports/asset_ids.json`.

## 2. Ownership (one writer per path)
Paths starting with a Roblox service are places in the open Studio place. The rest are folders in this repo.
- **SA-1 Core:** `ReplicatedStorage/Shared/**` (except `IconRegistry`), `ServerScriptService/Services/{PlayerData,Plot,CorridorSpawn,Throw,DummyTraining,EconomyShop}Service`, `ServerScriptService/Main` (Script)
- **SA-2 UI:** `StudioBuilders/ui/**`, `ReplicatedStorage/Shared/IconRegistry`, `StarterPlayer/StarterPlayerScripts/Controllers/{HUD,ShopAndIndex,PlotPlacement}Controller`, everything in `StarterGui`
- **SA-3 Sheets and icons (runs Codex):** `ConceptSheets/**`, `Exports/Images/**`
- **SA-4 Blender:** `BlenderScripts/**`, `Exports/GLB/**`, `Exports/Renders/**`, `StudioBuilders/map/**`, `Workspace.Map`, `ReplicatedStorage.Assets`
- **SA-5 VFX and SFX (runs Codex):** `ReplicatedStorage/VFX/**`, `ReplicatedStorage/Audio/**`, `Exports/Audio/**`
- **SA-6 Throw feel:** `ReplicatedStorage/Anim/**`, `StarterPlayer/StarterPlayerScripts/Controllers/{AimAndThrow,ThrowCutsceneAndReveal,DummyQTE}Controller`
- **SA-7 Retention:** `ServerScriptService/Services/{GoalChain,WeatherEvent,MutationForge,PlaytimeRewards,AfkDojo,Metrics,Streak,Bounty,Rebirth,OfflineVault}Service`, `StarterPlayer/StarterPlayerScripts/Controllers/{GoalGuide,EscapeMenuPopup,AfkDojo,MetricsTab,Retention}Controller`
- **Lead:** this file, `StarterPlayer/StarterPlayerScripts/Main` (LocalScript), `.agents/`, git commits, playtests, uploads, passes and products.

## 3. Working rules
- **Studio lock:** before a bulk Studio build (UI, map, asset inserts), `mkdir .agents/studio.lock` (atomic). Editing a script you own needs no lock. If it exists, do file work and try again later. Remove it when done and hold it for as short a time as possible. A lock older than 15 minutes: ask the lead. Only the lead starts or stops Play.
- **Re-read a file right before editing it.** Don't edit another owner's path; message them or the lead.
- **Scripts live in Studio. Do not use Rojo.** Create and edit them with the Roblox Studio MCP: `multi_edit` (with `className` for a new script), `script_read`, `script_grep`. Studio is the only copy, so read before you edit and never overwrite a whole script you don't own. After writing a module, check that it compiles and requires cleanly with `execute_luau` on a clone.
- **Luau:** `--!strict`, tabs, one table per module. Services and controllers expose `Init()` (no yielding, wire up) then `Start()`. `Main` requires them all, runs every `Init`, then every `Start`, each in its own `xpcall`.
- **Check Roblox APIs** with `get_best_practices` / `http_get` rather than memory, and query the vault with `python "C:/Vaults/fwjelaa/fwjelaa vault/_tools/vault.py" "<question>"`.
- **Speed:** run independent work at the same time, keep check scripts to about a minute, at most 3 Blender processes at once. Never skip a check to save time.
- **Report** faithfully: what is done, what was tested and how, what failed, what is missing.

## 4. World layout (studs, Y up, corridor runs toward -Z)
- Hub ground top at `Y = 0`, `X -110..110`, `Z 0..270`, stud-grass walls around it.
- Launch strip: `X -45..45`, `Z 0..12`, top at `Y = 1`. Players throw toward `-Z`.
- Corridor: `X -45..45`, floor top at `Y = -28`. Biome `i` (1..12) covers `Z = -120*(i-1)` to `-120*i`. Rims at `Y = 0`, 40 studs wide on each side.
- Spawn: `(0, 3, 40)` facing `-Z`. The avenue `X -30..30` stays clear from spawn to the strip.
- 8 plots, 48 x 48, facing the avenue: centres `X = -70` and `+70`, `Z = 60, 115, 170, 225`. Plots 1-4 on the left, 5-8 on the right. **Server size is 8.**
- Kunai Shop `(-75, 0, 20)`, Sell stall `(75, 0, 20)`, Exclusive kunai pedestal `(-40, 0, 22)`, Exclusive egg pedestal `(40, 0, 22)`, Free Gift chest `(30, 0, 34)`, Mutation Forge `(-95, 0, 34)`, Yeti `(-84, 0, 36)`, Bounty Hunter `(95, 0, 34)`, AFK Torii gate `(0, 0, 262)`, leaderboards `(-40 / 0 / 40, 0, 250)`, Weather board `(-100, 0, 14)`, Update board `(100, 0, 14)`.
- `Workspace.Map` holds `Hub`, `Corridor.Biome01..12`, `Plots.Plot1..8`, `Anchors`, `Triggers`.
- Each `PlotN` has attribute `PlotId` and children `Base`, `Fence`, `SignExpand`, `SignDummy`, `DummyAnchor`, `AnimalArea` (invisible part), `OwnerAnchor`, `SpawnAnchor`.
- Spawn caves: 4 per wall per biome, attachments `Cave_L1..L4`, `Cave_R1..R4` under each biome's `Caves` folder.

## 5. Art pipeline
- 1 Blender unit = 1 stud. Origin at bottom centre (kunai: grip centre, blade toward +Y in Blender). Models face `-Y` in Blender, which must end up as Roblox `-Z`: verify with an asymmetric feature, never assume.
- **Look:** chunky voxels, flat shaded, saturated colour, visible stud bumps. Voxels are greedy-meshed with **vertex colours**, box-projected UVs at 1 stud = 1 UV unit, and one shared tiling stud texture multiplied over the colour. All models share that texture.
- Shared library: `BlenderScripts/_lib/kunai_voxel.py` (SA-4). Every model script uses it and passes `lf.gate()`.
- **Budgets (tris):** animal 4,000, boss 8,000, kunai 2,500, dummy 3,000, prop 1,500, wall module 2,000, building 10,000 total. Nothing over 20,000.
- **Animals are split** into named objects `Body`, `Head`, `LegFL`, `LegFR`, `LegBL`, `LegBR`, `Tail`, `WingL`, `WingR` as they apply, each with its origin at its joint, so idle and walk are driven by code. Normal size: 3 to 9 studs long.
- **Names:** ids exactly as in the spec, such as `Animal_Farm_Chick`, `Kunai_03_IronShinobi`, `Dummy_01_WoodStraw`, `Prop_Farm_HayBale`, `Hub_KunaiShop_Stall`. In Studio they sit at `ReplicatedStorage.Assets.{Animals,Kunais,Dummies,Dice,Eggs,Props}.<Id>`.
- **Density:** each biome slice has at least 40 placed props on the floor edges and rims, from its 4 props in 3 sizes plus clutter variants. The middle 50 studs of the floor stay clear for animals.
- Sheets: `ConceptSheets/<Category>/<Id>_360.png` + `<Id>_spec.json` = `{id, category, size_studs:{w,d,h}, voxel_studs, palette:[hex], features:[...], references:[...]}`.
- Renders for the user: `Exports/Renders/<Category>/<Id>.png`, 1024 px, 3/4 view.

## 6. Data
Configs return arrays in progression order plus a `ById` map. Money and Range are plain numbers; `Shared/Format` prints `1.5K, 3.2M, 4B, 1T, Qa, Qi, Sx, Sp`.
- `AnimalsConfig`: `{Id, Name, Biome, Rarity, Income, SpawnWeight, Limited?}`
- `BiomesConfig`: `{Id, Index, Name, Emoji, RangeMin, RangeMax, FloorColors, TrailId, TrailStat, TrailBonus}`
- `KunaisConfig`: `{Id, Name, Rarity, Dice = {"Normal","Gold",...}, Price?, RangeUnlock?, Robux?, SizeBonus?}`
- `DiceConfig`: `{Id, Faces = {number}}`. Luck is the product of every die rolled.
- `SizesConfig`: `Normal 1, Big 1.5, Large 2.25, Huge 3.4, Massive 5, Gigantic 7.5, Colossal 11, Titanic 17` as the income multiplier, plus a separate `Scale` capped so Titanic still fits a plot.
- `MutationsConfig`: Silver, Gold, Ruby, Frost, Void, Rainbow, Celestial with `Multiplier`, `Weight`, `Tint`.
- `RangeMath.RangeToZ(range)` and `ZToRange(z)`: log interpolation inside each biome's 120 studs, shared by client and server.
- Profile key `User_<UserId>`. Fields: `Cash, Range, RangeCap, Kunais, Equipped, DummyTier, DiceUpgrades, Animals = {[uid] = {Id, Size, Mutation, Placed, Slot?}}, PlotSlots, Index, Trail, LuckyThrows, Shards, Goals, Tutorial, Streak, Playtime, Rebirths, Receipts, Settings, LastSeen, Stats`.
- `PlayerDataService`: `Get(player)`, `Update(player, fn)`, `Changed` signal, `WaitForLoaded(player)`. All other services go through it.
- Currency only through `EconomyShopService.Grant(player, currency, amount, reason)` and `Spend(...)`, so analytics and metrics see everything.

## 7. Network (`Shared/Net`)
Typed wrapper: `Net.Event(name)`, `Net.Function(name)`; server handlers get type checks and a per-player rate limit. The client only ever sends intent.
- **State to client:** `ProfileInit`, `ProfilePatch {path, value}`, `Notify {kind, text, icon?}`, `GoalUpdate`, `WeatherUpdate`, `ServerAnnounce`, `PlotUpdate`, `CorridorAnimals`
- **Throw:** `RequestThrow {animalUid, lucky} -> ThrowResult {ok, throwId, animalId, luck, dice = {{type, face}}, sizeSteps, mutation?, income, oneIn, isNew, uid}`, `RevealDone {throwId}`, `SpectateThrow`
- **Training:** `DummyHit {}`, `DummyQTE {qteId, clientTime}`, `QTEStart`
- **Plot:** `PlaceAnimal {uid, slot?}`, `AutoPlace {uid}`, `PickUp {uid}`, `Sell {uid}`, `SellAll`, `EquipBest`, `ExpandPlot`, `UpgradeDummy`
- **Shop:** `BuyKunai {id}`, `EquipKunai {id}`, `EquipTrail {id}`, `SetRangeCap {value}`, `RedeemCode {code}`, `PromptProduct {key, giftTo?}`, `GetOdds {key}`
- **Retention:** `ClaimGoal`, `ClaimPlaytime {tier}`, `ClaimFirstGift`, `ClaimOffline`, `ClaimStreak`, `ClaimBounty {id}`, `ForgeMutate {uid, tier}`, `Rebirth`, `AfkSet {on}`, `GetMetrics {range}`

The server decides the throw result before any cutscene plays, saves it at once, and credits the animal even if the player leaves mid-reveal.

## 8. UI
- The 12 ScreenGuis and child names are those in spec section 5. Repeating items live in a `Templates` folder inside their ScreenGui with `Visible = false`.
- Controllers find elements by those names. Runtime `Instance.new("ScreenGui")` is forbidden, and so is building menus in code.
- Font: Fredoka One. Ink `#141122`. Text at least 12 px, touch targets at least 44 px. Check 1920x1080, 667x375 and 390x844.
- One shared open/close path: `HUDController.OpenScreen(name)` / `CloseScreen(name)`; one modal at a time, none during the first 5 tutorial steps or a reveal.

## 9. Throw and reveal hooks
SA-6 owns the timeline and fires named markers. SA-5 supplies the effects:
- `KunaiVFX.Play(marker, ctx)` and `KunaiSFX.Play(marker, ctx)`
- Markers in order: `WindUp, LegKick, Stomp, Release, LaunchFrame, FlightLoop, DiceSpawn, DiceLand, LuckMerge, BiomeCross, Contact, HitStop, CoreDrop, SilhouetteRise, SizeUp, MutationRoll, Unmask, RevealCard, IrisOut`
- `ctx`: `{throwId, origin, target, camera, kunaiId, step?, face?, rarity?, mutation?, size?}`
- Everything must be skippable: `KunaiVFX.Stop(throwId)` cleans up at any point. Honour the Reduced Motion setting: no full-screen flashes.
