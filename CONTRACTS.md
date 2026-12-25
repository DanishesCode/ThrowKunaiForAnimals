# Build contracts

Shared rules for every agent. `MASTER_PROMPT_CLAUDE.md` is the spec; where the two differ, this file wins.
To change a contract, ask the lead. Never change one silently.

## 1. Decisions that override the spec
- **PolicyService check is IN.** Server reads `ArePaidRandomItemsRestricted` per player (pcall, treat failure as restricted) and sets the player attribute `PaidRandomRestricted`. Restricted players cannot buy or use paid random items (Lucky Throws, Shinobi Egg, dice upgrades, Forge 2x chance, server luck, starter pack's random parts). They get the free earnable path, and the button says so. Everyone sees numeric odds that sum to 100%, computed from the same tables the server rolls.
- **All visible 3D is made in Blender.** No visible Parts, Unions or generated Roblox meshes in the map or on props. Allowed in Studio: invisible collision and trigger parts, attachments, lights, particles, beams, decals and SurfaceGuis.
- **First throw by about 10 s**, reveal finished by about 25 s for a new player.
- **Prices:** Bamboo $500, Iron $1,000. **Savanna** unlocks at 1.5K Range. **Index total** is 104.
- **Robux prices:** normal-looking numbers ending in 5 or 9 (user, 2026-12-23), not the odd Throw Axe ones. Change both `ShopConfig.Robux` and the live product; the 2x CLAIM button shows no price.
- **Pace:** very easy at the start (about one unlock a minute for the first 15 minutes), then harder: waits grow slowly to about an hour at the end, no sudden walls; the last biome after about 13 hours of play. Kunai prices, dummies and plot slots are tuned together: check changes with `python tools/pacing_sim.py` (NO REBIRTH while it is off).
- **Offline earnings** pay `RetentionConfig.Offline.Share` (25%) of the plot income, up to 8 hours (VIP 12).
- **SFX** use `Sound` + `SoundGroup` (pooled). The Esc ding uses the Audio API, as its skill ships it.
- **Kid-friendly only (user's rule).** Nothing sexual, suggestive, gory, hateful or otherwise inappropriate in any picture, model, sound, name or text. Look at every picture and listen to or read the title of every sound before it is used; anything doubtful is dropped, not reworded. Only the lead uploads, after looking at each file.
- Never publish the game. Never invent an asset id: unknown ids are `"rbxassetid://0"` with a `-- TODO asset` comment and a row in `Exports/asset_ids.json`.

## 2. Ownership (one writer per path)
Paths starting with a Roblox service are places in the open Studio place. The rest are folders in this repo.
- **SA-1 Core:** `ReplicatedStorage/Shared/**` (except `IconRegistry`, `Config/RetentionConfig` and `Config/MetricBenchmarks`), `ServerScriptService/Services/{PlayerData,Plot,CorridorSpawn,Throw,DummyTraining,EconomyShop}Service`, `ServerScriptService/Main` (Script)
- **SA-2 UI:** `StudioBuilders/ui/**`, `ReplicatedStorage/Shared/IconRegistry`, `StarterPlayer/StarterPlayerScripts/Controllers/{HUD,ShopAndIndex,PlotPlacement}Controller`, everything in `StarterGui`
- **SA-3 Sheets and icons (runs Codex):** `ConceptSheets/**`, `Exports/Images/**`
- **SA-4 Blender:** `BlenderScripts/**`, `Exports/GLB/**`, `Exports/Renders/**`, `StudioBuilders/map/**`, `Workspace.Map`, `ReplicatedStorage.Assets`
- **SA-5 VFX and SFX (runs Codex):** `ReplicatedStorage/VFX/**`, `ReplicatedStorage/Audio/**`, `Exports/Audio/**`
- **SA-6 Throw feel:** `ReplicatedStorage/Anim/**` (except `AnimalRig`, which is the lead's), `StarterPlayer/StarterPlayerScripts/Controllers/{AimAndThrow,ThrowCutsceneAndReveal,DummyQTE}Controller`
- **SA-7 Retention:** `ReplicatedStorage/Shared/Config/{RetentionConfig,MetricBenchmarks}`, `ServerScriptService/Services/{GoalChain,WeatherEvent,MutationForge,PlaytimeRewards,AfkDojo,Metrics,Admin,Streak,Bounty,Rebirth,OfflineVault}Service`, `StarterPlayer/StarterPlayerScripts/Controllers/{GoalGuide,EscapeMenuPopup,AfkDojo,Admin,Retention}Controller`
- **Lead:** this file, `StarterPlayer/StarterPlayerScripts/Main` (LocalScript), `.agents/`, git commits, playtests, uploads, passes and products.

## 3. Working rules
- **Studio lock:** before a bulk Studio build (UI, map, asset inserts), `mkdir .agents/studio.lock` (atomic). Editing a script you own needs no lock. If it exists, do file work and try again later. Remove it when done and hold it for as short a time as possible. A lock older than 15 minutes: ask the lead. Only the lead starts or stops Play.
- **Re-read a file right before editing it.** Don't edit another owner's path; message them or the lead.
- **Scripts live in Studio. Do not use Rojo.** Create and edit them with the Roblox Studio MCP: `multi_edit` (with `className` for a new script), `script_read`, `script_grep`. Studio is the only copy, so read before you edit and never overwrite a whole script you don't own. After writing a module, check that it compiles and requires cleanly with `execute_luau` on a clone.
- **Luau:** `--!strict`, tabs, one table per module. Services and controllers expose `Init()` (no yielding, wire up) then `Start()`. `Main` requires them all, runs every `Init`, then every `Start`, each in its own `xpcall`.
- **Check Roblox APIs** with `get_best_practices` / `http_get` rather than memory, and query the vault with `python "C:/Vaults/fwjelaa/fwjelaa vault/_tools/vault.py" "<question>"`.
- **Use fwjelaa wherever it fits:** load the matching `fwjelaa:*` skill before each part of the work, and list the skills you used in your `.agents/notes/SA-N.md`.
- **Speed:** run independent work at the same time, keep check scripts to about a minute, at most 3 Blender processes at once. Never skip a check to save time.
- **Report** faithfully: what is done, what was tested and how, what failed, what is missing.

## 4. World layout (studs, Y up, corridor runs toward -Z)
- Hub ground top at `Y = 0`, `X -144..144`, `Z 12..120`, checker walls 15 high with terraces around it.
- Launch strip: `X -45..45`, `Z 0..12`, top at `Y = 0`, flush with the lawn. Players throw toward `-Z`.
- Corridor: `X -45..45`, floor top at `Y = -28`. Biome `i` (1..12) covers `Z = -120*(i-1)` to `-120*i`. Rims at `Y = 15` (lane walls 43 high), 40 studs wide on each side.
- Spawn: `(0, 3, 20)` facing `-Z`, a few steps from the throwing strip.
- 5 plots, 48 x 48, in one row along the back wall, gates facing `-Z`: centres `X = -110, -55, 0, 55, 110`, `Z = 90`. **Server size is 5.**
- Hub objects: never write a position in code. Read `Map.Anchors.<Name>` through `Shared.MapAnchors`, which waits for it. Positions are in the layout page.
- **The hub layout is 1 to 1 with Throw Axe (user's decision): `StudioBuilders/map/THROW_AXE_LAYOUT.md` replaces the hub positions below. 5 plots, 5 players per server.**
- `DayNightController` (client) owns ClockTime, Ambient, OutdoorAmbient and the Atmosphere: 12-minute cycle from the server clock, 60% day. Nothing else writes those.
- `Workspace.Map` holds `Hub`, `Corridor.Biome01..12`, `Plots.Plot1..5`, `Anchors`, `Triggers`.
- Each `PlotN` has attribute `PlotId` and children `Fence`, `SignExpand` (with `Panel`), `SignDummy` (the round upgrade pad), `DummyAnchor` (outside the fence), `AnimalArea` (invisible part), `OwnerAnchor`, `SpawnAnchor`. No base.
- **Carried kunai:** at the right hip (`KunaiRig.Carry`), in the hand only while aiming, throwing or training; copies are shown at half the asset (2 studs), and a thrown one grows back to 4 studs in flight (`KunaiRig.Grow`).
- **Streaming:** `Map.Corridor` is a Persistent Model so the lane floor and walls always load; `StreamingTargetRadius` is 2048 because the lane is about 1,800 studs long. Keep both when the map is rebuilt.
- **Biome dressing:** the rims of biomes 3-12 come from `ServerStorage.BuildTools.DressBiomes` (source `StudioBuilders/map/DressBiomes.luau`), 60 props a biome cloned from `MapKit`, no collision, query, touch or shadow. Run it after every BuildMap. The raw clips live in `ServerStorage.BuildTools.{AnimalClips,CharacterClips}` and never reach players; the game plays the uploaded ids in `AnimalRig` and `AnimPlayer`: upload a changed clip again.
- **Training:** stepping into `TrainingRing` starts it: the dummy hops from `DummyAnchor` 4 studs back, the camera goes to the shoulder (client attribute `TrainingView`), and the player throws without clicks. Moving and jumping are off meanwhile; TAP TO EXIT (gamepad B) ends it, and it starts again only after leaving the ring. Speed is `Economy.ShotsPerSecond(player)`: 4/3 a second, 8/3 while `RushUntil` (server, 5 s after a PERFECT) or `FrenzyUntil` is ahead.
- World labels: `StarterGui.WorldLabelsGui` + `HubLabelsController`. Signs need a flat part named `Panel` in `Hub.Shops.{KunaiShop,SellStall,WeatherBoard,UpdateBoard}`, Front face toward the player.
- Spawn caves: 4 per wall per biome, attachments `Cave_L1..L4`, `Cave_R1..R4` under each biome's `Caves` folder. An animal walks straight from one cave into the opposite one and is gone; it never wanders or stops.

## 5. Art pipeline
- 1 Blender unit = 1 stud. Origin at bottom centre (kunai: grip centre, blade toward +Y in Blender). Models face `-Y` in Blender, which must end up as Roblox `-Z`: verify with an asymmetric feature, never assume.
- **Look:** chunky voxels, flat shaded, saturated colour, visible stud bumps. Voxels are greedy-meshed with **vertex colours**, box-projected UVs at 1 stud = 1 UV unit, and one shared tiling stud texture multiplied over the colour. All models share that texture.
- **Stud tile:** one tile = 1 stud holding 2 x 2 bumps (0.5 stud apart), greyscale near white, seamless. **One bump per voxel** on animals, kunais, dummies and other small models: scale their UVs by voxel size, so a model may use finer voxels (0.25 to 0.5 stud) where its sheet needs them. Map pieces keep 1 stud = 1 UV. SA-4 draws the tile by script, so it is exactly seamless, and saves it at `Exports/Images/Textures/StudTile.png`.
- GLBs carry vertex colours **encoded as sRGB** (Studio reads them that way; tested) and tiling UVs, no texture. After import every MeshPart gets `TextureID` = `rbxassetid://133055033177727` (the stud tile), `Color` = white and `Material` = SmoothPlastic. Import scale is 1:1 and models face -Z (tested). The `lf.gate` check for UVs outside 0-1 is waived for this reason only.
- Shared library: `BlenderScripts/_lib/kunai_voxel.py` (SA-4). Every model script uses it and passes `lf.gate()`.
- **Budgets (tris):** animal 4,000, boss 8,000, kunai 2,500, dummy 3,000, prop 1,500, wall module 2,000, building 10,000 total. Nothing over 20,000.
- **Animals are split** into named objects `Body`, `Head`, `LegFL`, `LegFR`, `LegBL`, `LegBR` (two-legged animals: `LegL`, `LegR`), `Tail`, `WingL`, `WingR` as they apply, each with its origin at its joint. Optional extra parts where the animal has them: `Tail2`, `Tail3` (chained behind `Tail`), `Jaw`, `EarL`, `EarR`. Normal size: 3 to 9 studs long.
- **Animals are real rigs with real animation clips (user's request).** Each `Assets.Animals.<Id>` is a Model with an invisible `Root` (PrimaryPart, on the ground, facing -Z), a Motor6D per part (`Root > Body > everything else`), and an `AnimationController` with an `Animator`. The lead builds the rigs at import from the joints in the model's JSON.
- **Hub NPCs idle too (user's request).** Same rig rules with the parts `Body, Head, ArmL, ArmR, LegL, LegR` and `rig` = `Npc`. Placed models carry the CollectionService tag `NPC`; the lead's `NpcController` plays `Npc_Idle` on them.
- Each animal's JSON has `rig`: `Walk` (two or four legs), `Fly`, `Swim` or `Slide` (snakes, slimes). Clips are shared per rig type: `Idle, Walk, Run, Alert, Hit, Happy`. Nothing else moves an animal's parts.
- `ReplicatedStorage/Anim/AnimalRig` (lead) is the only way to show an animal: `AnimalRig.new(id, parent, {scale?, mutation?}) -> rig`, with `rig.Model`, `rig:PivotTo(cf)` (ground point), `rig:Play(clip, {fade?, speed?})`, `rig:Destroy()`. It handles random start times and pauses rigs that are far away.
- **Names:** ids exactly as in the spec, such as `Animal_Farm_Chick`, `Kunai_03_IronShinobi`, `Dummy_01_WoodStraw`, `Prop_Farm_HayBale`, `Hub_KunaiShop_Stall`. In Studio they sit at `ReplicatedStorage.Assets.{Animals,Kunais,Dummies,Dice,Eggs,Props}.<Id>`.
- **Density:** each biome slice has at least 40 placed props on the floor edges and rims, from its 4 props in 3 sizes plus clutter variants. The middle 50 studs of the floor stay clear for animals.
- Sheets: `ConceptSheets/<Category>/<Id>_360.png` + `<Id>_spec.json` = `{id, category, size_studs:{w,d,h}, voxel_studs, palette:[hex], features:[...], references:[...]}`.
- Renders for the user: `Exports/Renders/<Category>/<Id>.png`, 1024 px, 3/4 view.

## 6. Data
Configs return arrays in progression order plus a `ById` map. Money and Range are plain numbers; `Shared/Format` prints `1.5K, 3.2M, 4B, 1T, Qa, Qi, Sx, Sp`.
- `AnimalsConfig`: `{Id, Name, Biome, Rarity, Income, SpawnWeight, Limited?}`
- `BiomesConfig`: `{Id, Index, Name, Emoji, RangeMin, RangeMax, FloorColors, TrailId, TrailStat, TrailBonus}`
- `KunaisConfig`: `{Id, Name, Rarity, Dice = {"Normal","Gold",...}, Price?, RangeUnlock?, Robux?, SizeBonus?}`
- `DiceConfig`: `{Id, Faces = {number}}`. Luck is the product of every die rolled. Every die model has the dots of a normal die (1 to 6, better rolls show more); the real value is only the text beside it.
- `SizesConfig`: `Normal 1, Big 1.5, Large 2.25, Huge 3.4, Massive 5, Gigantic 7.5, Colossal 11, Titanic 17` as the income multiplier, plus a separate `Scale` capped so Titanic still fits a plot.
- Volcano's trail is `Trail_Ember`. There is no Royal trail. The Celestial Kunai counts as a paid random item.
- `MutationsConfig`: Silver, Gold, Ruby, Frost, Void, Rainbow, Celestial with `Multiplier`, `Weight`, `Tint`.
- `RangeMath.RangeToZ(range)` and `ZToRange(z)`: log interpolation inside each biome's 120 studs, shared by client and server.
- Profile key `User_<UserId>`. Fields: `Cash, Range, RangeCap, Kunais, Equipped, DummyTier, DiceUpgrades, Animals = {[uid] = {Id, Size, Mutation, Placed, Slot?}}, PlotSlots, Index, Trail, LuckyThrows, Shards, Goals, Tutorial, Streak, Playtime, Rebirths, Receipts, Settings, LastSeen, Stats`.
- `PlayerDataService`: `Get(player)`, `Update(player, fn)`, `Changed` signal, `WaitForLoaded(player)`. All other services go through it.
- Currency only through `EconomyShopService.Grant(player, currency, amount, reason)` and `Spend(...)`, so analytics and metrics see everything.

### Hooks between SA-1 and SA-7
- Currencies: `Cash, Range, LuckyThrows, Shards`.
- SA-1 fires (`Shared/Signal`): `EconomyShopService.CurrencyChanged(player, currency, delta, balance, reason)`, `EconomyShopService.PurchaseGranted(player, productKey, robux)`, `ThrowService.Caught(player, {animalId, sizeSteps, mutation, luck, lucky, uid})`, `DummyTrainingService.Hit(player, isPerfect)`, `PlotService.Placed(player, uid)`.
- **Spawn:** a player with at least one throw (`Stats.Throws > 0`) spawns and respawns at the gate of the own plot (`PlotConfig.GateZ`), looking at the animals; a new player starts at the `SpawnLocation`. `PlotService` moves the character and sets its attribute `AtPlot`; `PlotPlacementController` turns the camera.
- SA-1 provides `PlotService.GiveAnimal(player, animalId, {Size, Mutation}) -> uid`. Server only, never reachable from a remote.
- SA-7 sets player attributes from the server: `InTutorial`, `FrenzyUntil` (unix time), `LuckMult`, `CashMult`, `RangeMult`. SA-1 treats a missing one as 1 (or 0 for `FrenzyUntil`), clamps it to a sane maximum, and feeds `LuckMult` and the Frenzy die into `Odds` so shown odds match the roll.
- SA-7 provides `WeatherEventService.Get()` and `WeatherEventService.SpawnMods(animalDef, biomeWeight) -> number, forcedMutation?`, where `biomeWeight` is the sum of that biome's own `SpawnWeight`s before mods.
- `SpawnMods` for a normal animal returns a multiplier on `SpawnWeight`. For a `Limited` animal the number is the weight itself, already sized as a share of `biomeWeight` (0 outside its event), and the spawner adds `AnimalsConfig.ByBiome.Event` to every biome's roll.
- SA-7 fires `WeatherEventService.Started(weatherId)`. SA-1 then respawns about 3 of every 10 animals per biome, never one that is the target of a throw in progress.
- `forcedMutation` is a `MutationsConfig` id fixed when the animal spawns, sent in `CorridorAnimals` so its tint shows, and passed to `Odds` as `minMutation`.
- No circular requires: SA-7 services may require SA-1's at the top. SA-1 services require SA-7's only inside functions after `Start`, with a safe default if missing.

## 7. Network (`Shared/Net`)
Typed wrapper: `Net.Event(name)`, `Net.Function(name)`; server handlers get type checks and a per-player rate limit. The client only ever sends intent.
- **State to client:** `ProfileInit`, `ProfilePatch {path, value}`, `Notify {kind, text, icon?}`, `GoalUpdate`, `WeatherUpdate`, `ServerAnnounce`, `PlotUpdate`, `CorridorAnimals`
- **Throw:** `RequestThrow {animalUid, lucky} -> ThrowResult {ok, throwId, animalId, luck, dice = {{type, face}}, sizeSteps, mutation?, income, oneIn, isNew, uid}`, `RevealDone {throwId}`, `SpectateThrow`
- `oneIn` (reveal, leaderboard) is the chance of that catch with the starter kunai and no boosts (`Odds.Starter`), so it says how rare a catch is. The odds windows show the player's own chances.
- **Training:** `DummyHit {}`, `DummyQTE {qteId, clientTime}`, `QTEStart`
- **Plot:** `PlaceAnimal {uid, x?, z?}` (studs from the middle of the plot's area; without them a free slot's spot), `HoldPet {uid?}` (event: the animal in the hands, shown to everyone through the player attribute `HeldPet`), `AutoPlace {uid}`, `PickUp {uid}`, `Sell {uid}`, `SellAll`, `EquipBest`, `ExpandPlot`, `UpgradeDummy`
- **Shop:** `BuyKunai {id}`, `EquipKunai {id}`, `EquipTrail {id}`, `SetRangeCap {value}`, `SetSetting {key, value}`, `RedeemCode {code}`, `PromptProduct {key, giftTo?}`, `GetOdds {key}`
- **Retention:** `ClaimGoal`, `ClaimPlaytime {tier}`, `ClaimFirstGift`, `ClaimOffline`, `ClaimStreak`, `ClaimBounty {id}`, `ForgeMutate {uid, tier}`, `Rebirth`, `AfkSet {on}`, `GetMetrics {range}`, `Admin {action}` (owner only, checked on every call), `AfkRejoin` (function; server checks the player is in AFK mode and idle, and only ever teleports that player to this same place)
- **Retention to client:** `Retention {kind, data}` (event: SA-7 state views, AFK payouts, Frenzy)

### Payloads and the shared client profile
- `Shared/ClientProfile` (SA-1) is the only listener to `ProfileInit` and `ProfilePatch`. API: `Get()`, `WaitForLoaded()`, `Observe(path, fn) -> disconnect`, which also calls `fn` once with the current value. Every controller reads the profile through it.
- `CorridorAnimals`: `{kind = "full", list}` on join or request, then `{kind = "delta", add, remove, move}`. Each animal is `{uid, id, x, z, yaw, tx, tz, t0, t1, speed, stopAt, stopFor, bend, turns, phase, held?, mutation?}`; `RangeMath.WalkerPosition` turns that into a place. The client asks for the full list when its controller starts, so late joiners never miss it.
- `SpectateThrow`: `{userId, throwId, kunaiId, animalId, targetUid, targetPos, sizeSteps, mutation?}`.
- `QTEStart`: `{qteId, startsAt, duration, sweetFrom, sweetTo}` in `workspace:GetServerTimeNow()` time. `DummyQTE.clientTime` uses the same clock; the server clamps it by ping. During the tutorial's Train step a ring comes with the first hit and again whenever none is running; otherwise after `GameConfig.QTE.MinHits` to `MaxHits` hits.
- `DummyHit` answers with `{gain, perfect}` so range pops show the real number.
- `ThrowResult.first = true` on the player's first ever throw.

The server decides the throw result before any cutscene plays, saves it at once, and credits the animal even if the player leaves mid-reveal.

## 8. UI
- The 12 ScreenGuis and child names are those in spec section 5. Repeating items live in a `Templates` folder inside their ScreenGui with `Visible = false`.
- Controllers find elements by those names. Runtime `Instance.new("ScreenGui")` is forbidden, and so is building menus in code.
- **The HUD stays as empty as Throw Axe (user's decision, wins over spec section 5).** Same layout on every device, matching `UIReferences/01` and `04`.
  - Always: Shop and Index on the left; Animals and Auto on the right; a small Lucky Throw with Details at the top right; a gift icon and a settings gear in the top bar row; Range and Cash as small text at the bottom left; the goal as one line of outlined text at the top centre.
  - Only when needed: the Range bar (replaces the goal line) and 2x Range while training; Frenzy while charging or active; PLACE HERE and AUTO while holding an animal; weather text in the last 60 s before an event and during it.
  - Always at the bottom (user, 2026-12-23): the hotbar, hidden only while training. Slot 1 is the kunai, then backpack animals (tap or number key takes one into the hands), and the backpack is always last on key 0.
  - Quests, Daily, Playtime and AFK Dojo are rows in the menu the gift icon opens. Starter Pack is the first card in the Robux shop.
  - The whole HUD hides while a screen is open and during aiming and reveals. New HUD elements need the lead's OK.
- **Icons:** use the vault's `80 Reference Library/ui-icons` wherever a similar one exists (user's request), `_Glossy` versions first. Codex draws only what the vault lacks. No emoji in the finished UI. Files to upload go to `Exports/Images/Icons/<Key>.png`.
- MAX RANGE wall: one invisible, non-colliding part carrying SA-2's `MaxRangeWall` SurfaceGui. It is an effect, so no Blender mesh is needed.
- **Aiming (user, 2026-12-23):** a crosshair fixed in the middle of the screen, the player looks around. W / S (up / down arrows on touch) move farther and back. A click or tap up to 10% of the screen from an animal still counts.
- **Training ring:** presses before the green zone are ignored, a press in it is PERFECT. The next dummy is sold on the training screen; the plot pad's button hides meanwhile.
- **Hub circles:** stepping into the Kunai Shop or Sell circle opens its window. BUY banners and goals take the player there (`Anim.Travel`).
- **Guide arrows** are billboards of a stemless arrowhead (`GuideArrow` icon).
- StarterGui is the master for the UI. `_UIBuilder` has not followed the changes of 2026-12-23: never rebuild a screen from it without porting them.
- Aim mode always has a visible `ExitAimButton` of at least 44 px.
- Font: Fredoka One. Ink `#141122`. Text at least 12 px, touch targets at least 44 px. Check 1920x1080, 667x375 and 390x844.
- Every button gets its silent hover (grow, icon tilt, light) and press from `HUDController.Feel`, bound once for all guis, clones included. Do not add other hover tweens or a second UIScale on a button. A button in a UIListLayout does not grow, or it pushes its neighbours.
- One shared open/close path: `HUDController.OpenScreen(name)` / `CloseScreen(name)`; one modal at a time, none during the 3 tutorial steps (hunt, place, train) or a reveal.

## 9. Throw and reveal hooks
SA-6 owns the timeline and fires named markers. SA-5 supplies the effects:
- `KunaiVFX.Play(marker, ctx)` and `KunaiSFX.Play(marker, ctx)`
- Markers in order: `WindUp, LegKick, Stomp, Release, LaunchFrame, FlightLoop, Lucky, LuckyIn, DiceHop, DiceLand, LuckAdd, LuckTotal, LuckMerge, BiomeCross, Contact, HitStop, Slice, CoreDrop, EggCrack, EggOpen, SilhouetteRise, OddsRoll, Squash, Leap, SizeUp, MutationRoll, StarLoop, Unmask, RevealCard, IrisOut`. `EggCrack` comes twice (`step` 1, 2). `OddsRoll, Squash, Leap, SizeUp` repeat once per size (`step`); without a size-up there is one `OddsRoll`, one `Squash` and one `Leap`. `DiceHop, DiceLand, LuckAdd` repeat once per die; `LuckTotal` only with two or more dice. `Lucky` and `LuckyIn` only on a Lucky Throw; they push the dice back by `ThrowTimeline.LUCKY`. The dice stay about 3 s for two dice, as in Throw Axe. `MutationRoll` only with a mutation.
- `ctx`: `{throwId, origin, target, camera, kunaiId, step?, face?, rarity?, mutation?, size?}`
- Extra `ctx` fields: `lucky` (true on a Lucky Throw), `kunai` (the moving Model or part, on every marker from WindUp to Contact), `luck` (number, for LuckMerge), `spectate` (true for another player's throw: 3D sound, no camera effects). A place can be a Vector3, CFrame, Attachment, BasePart or Model.
- The dice are screen UI, as in Snipe an Animal: `ThrowStage` draws them in `AimingAndRevealOverlay.DiceView`. They tumble in and settle in one flat row (rows of 4 on an upright phone); each number flies to the Luck line while later dice still roll.
- Single Lucky Throw price: `LuckySingle1` / `2` / `3` = first, second, every later one (R$ 5 / 9 / 25), by `data.SingleThrows`. Buttons use the key `LuckyThrow1`; `ShopConfig.For(key, data)` picks the product on server and client. Packs do not count. `RetentionController.LuckyDeal` shows the rainbow price and `% OFF` tag at the top right while the next one is below the live price of `LuckySingle3`. The old product behind `LuckyThrow1` stays only for versions up to v190.
- Timed luck: `data.Boosts.Luck` (2x, also free potions), `Luck3` = the time each ends. Add only through `Odds.AddLuck`: strongest first, weaker ones wait. `Odds.LuckNow` = multiplier now (times 2 in a server luck party); `Odds.SetupFor` rolls with it. Products `Luck2` / `Luck3` (Grant.Type `Luck`, 15 minutes, shop section `Luck`). Admin action `Luck3` = x3 for 1 minute.
- Boost row: `HUDController.Boosts` shows each timed boost above Range (`BottomLeft.Boosts`: Luck, Party, Range, Cash) as icon, multiplier and time, no background; the name shows on hover or a tap. `Odds.OwnLuck(data)` = own luck and its end, `Odds.PartyEnds(player)`, `Odds.LuckNow` = both multiplied.
- Load order (client `Main`, starts at game loaded, reads the screens from StarterGui): throw animations, starter kunai, aiming, reveal, dice and Farm animal cuts together with the HUD and top bar; sounds; first dummy, training and Bamboo kunai; then the windows. No loading screen (user's choice). `ReplicatedFirst.JoinView` shows the hub from above until the character is at its plot (or the HUD is there): without it the camera sits inside the floor, which is black. `MainHUD.Root` is saved hidden and `TopbarGui` disabled; `HUDController` shows both once they are laid out.
- `Kit.gui` refuses to replace a saved screen: MainHUD has parts the builder does not (Hotbar, HotbarSlot, PlaceButton, corner positions). The builder file `HUD` returns one function that builds MainHUD AND TopbarGui; never loop over it.
- Starter Pack button (`MainHUD.Root.LeftStack.Starter`, run by `RetentionController.StarterButton`): from the end of the tutorial for `Retention.StarterPack.Lasts` (3 days of real time, saved as `Playtime.StarterEnds`, so it survives a rejoin) or until bought. Rainbow border, breathing size, countdown tag; opens the shop at the pack.
- Bottom right of the HUD (`MainHUD.Root.BottomRight`): `EventTimer` on the line of the hotbar (next event and countdown, or the running event and its time left), `Offer` above it (`RetentionController.Offers`: icon, name and a tilted `R$` price with no card behind them; the passes, x2 / x3 Luck, Server Luck and the Celestial Kunai, only what the player does not own, another every minute). A pass opens Roblox's purchase window; the others hold random items, so they open the shop at their card with its ODDS button. Admin action `ShowOffer` = next one now.
- Bottom left: Range and Money with `Mult` beside each (`Economy.RangeMult` / `CashMult`, everything included). E on the Celestial Kunai's stand opens the purchase window, R its odds. Walk speed is 24 (`StarterPlayer.CharacterWalkSpeed`). `FriendBoost` under Money: +10% Luck and Cash per friend here, a tap opens the invite window (`RetentionController`).
- On phones the offer hangs centred under the pet button, away from the jump button.
- Opening the Roblox menu shows SEE YOU TOMORROW! (`RetentionController.ComeBack`: what a full absence pays, tomorrow's daily reward). Joining with offline earnings opens their window at once: `OfflineVaultService` sets the player attribute `OfflineWaiting` when it has counted them, after `PassesChecked` (`EconomyShopService`).
- Rebirth (Shinobi Rank) is off: `RetentionConfig.RebirthOn = false` removes its menu row, goal, bonus and remote. Saved ranks stay. When it is back on, the GiftMenu needs 70 more height.
- The endless goals are off: `RetentionConfig.GoalsOn = false`. After the tutorial `GoalUpdate` is `{id = "Off"}`, the line at the top centre is hidden and `ClaimGoal` pays nothing. The tutorial still uses the line. Event rewards are separate and stay.
- `ctx.origin`: ground point at the thrower's front foot for WindUp to Release; that die's or total's position for Lucky to LuckMerge. `ctx.target`: the animal, from Slice to EggOpen an invisible part in its place, and from SilhouetteRise the caught animal's Model.
- `ctx.halves` (Slice) and `ctx.egg` (CoreDrop to EggOpen): the models, moved by `Anim.Hatch`; nil when an asset is missing (then dust, and the old orb). `ctx.bodyColor`: colours of the hit animal for its dust and cubes. `ctx.length`: seconds the odds tick (OddsRoll).
- Assets: `Assets.AnimalCuts.<animal id>` with `CutFront` and `CutBack`, pivot as the animal's; `Assets.Props.Egg_Mystery` with `ShellTop`, `ShellBottom`; every other part of the egg is a spot and takes the rarity colour.
- Children's game: the slice shows no red, no liquid, no wet sounds. Only toy blocks, dust and light.
- SA-5 owns the only Highlight on the revealed animal (silhouette, rim, tint, unmask). SA-6 owns its scale and position. The egg (or orb) lands 0.40 s after CoreDrop. The stage (coloured wall, dark floor, black of the leap) belongs to `Anim.ThrowStage`; SizeUp has no flash.
- IrisOut: SA-5 fades the reveal effects; SA-6 plays the wipe with `CircularIrisWipe`. Speedlines and flashes are drawn in the world, so `ImpactFrameOverlay` stays empty.
- Debris uses the Blender mesh `ReplicatedStorage.Assets.Props.VFX_Chunk` (SA-4). Pooled client-only cubes are the fallback until it is imported.
- **Skip (user, 2026-12-23):** never during the throw; from CoreDrop on, and only when the caught animal was already in the Index. A new one shows a locked button.
- **Music:** hub 1846088038, more intense track while aiming (`KunaiSFX.Mood`), turned down during a throw (`KunaiSFX.Duck`).
- Effects must stop cleanly: `KunaiVFX.Stop(throwId)` cleans up at any point. Honour the Reduced Motion setting: no full-screen flashes.

## Admin panel (owner only)

- `StarterGui.AdminMetricsGui`, opened from Settings > Admin Panel or with K. Tabs TESTS and METRICS. `AdminController` sends the `Action` attribute of the pressed button; `AdminService` holds the only list of allowed actions.
- Reset and undo: `PlayerDataService.ResetProgress` / `RestoreProgress` run on `Releasing`, in the last save before the rejoin. The first old save stays in `data.AdminBackup` until it is restored. Receipts, passes, gifts, paid Lucky Throws and settings are never reset.
- Bottom right offer while training: x2 Range pass, or for its owners a Range pack with its amount (`Card.Amount`, `Economy.PackAmount`). On wide screens it stands 102 px higher then, above Upgrade Dummy (`placeCorner`).
- Player list (leaderstats): `Cash` and `Cash/s`, as text. On big screens it is off until the first Tab, because it opens by itself and covers Lucky Throw; on phones it is under Roblox's menu, Leaderboard (that also counts as MenuOpened, so the come-back pop-up shows behind it).
- A window can open before `HUDController.Start` binds the screens (offline earnings): `bindGui` must not hide the open one, or only its dim stays.
- Hub boards: TopMoney, BiggestRange, LuckiestCatch, LongestPlaytime (`data.Playtime.Total`, active seconds: idle and AFK Dojo time do not count).
- `data.AdminUsed`: that profile no longer writes to the global leaderboards. Currency with reason `admin` is not sent to AnalyticsService.
- Forced weather: Workspace attributes `ForcedWeather` and `ForcedWeatherUntil`, read by `RetentionConfig.WeatherAt`. Forced throw: `ThrowService.Next[player]`.
- **WATCH tab:** `Spectate {userId?}` (no id = list, 0 = stop) goes to `SpectateService`, which checks the owner and asks only the watched client (`SpectateFeed {on}`) for its camera (10 a second) and screen (changes, 0.4 s). The answers go to the owner only (`SpectateView`). `SpectateController` holds both ends, `ScreenReader` reads the UI, `ScreenMirror` redraws it. Text being typed is never sent; Roblox's own menus cannot be. It takes `PlayerLock` as "Spectate" and does not set `AdminUsed`. In Studio you can watch yourself. UI: `StudioBuilders/ui/Spectate.luau`.
- Onboarding funnel (`GoalChainService.FUNNEL`, new players only, last step saved as `Goals.Funnel`): 1 Joined, 2 Threw, 3 Hunt, 4 Place, 5 StartTrain, 6 Train (tutorial done), 7 ThrewAgain, 8 Upgraded. Each goes to Roblox with the custom field "Tutorial v2" and fires `StepDone`, counted as `ob:<step id>` on the day the player first joined (`MetricsServer.ONBOARDING` lists the same ids).
- Everyone starts with dummy 1 (`DummyTier = 1`).
- A new player's first throws have a floor (`GameConfig.EarlyThrows`): 1st at least Large and Uncommon, 2nd at least Huge and Rare. A target of lower rarity becomes one of that rarity from the same biome.
- Small banner (`HUDController.DummyBanner`, `NewDummyUnlockedModal`): playtime gifts and finished quests to claim (`RetentionController.claimOffer`), then a dummy or kunai to buy. One at a time, 12 s apart, only when `HUD.IsFree()`; the button's outline pulses in colour only.
