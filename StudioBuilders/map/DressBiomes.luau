--!strict
-- Edit-mode tool (ServerStorage.BuildTools.DressBiomes), never required by the game: dresses the rims of biomes 3-12.
--   dress(biome?) -> report    one biome by name, or every biome whose props are in MapKit
-- Run it again after BuildMap, which clears Workspace.Map.Dressing. Farm and Forest come from dressing.py.
-- Nothing stands on the lane floor (animals cross it) and nothing on a rim comes closer to the lane than |x| = 46.
local LENGTH = 120

type Piece = { any } -- { prop, scale }
type Set = { Index: number, Low: { Piece }, Mid: { Piece }, High: { Piece }, Back: { Piece }, Hero: Piece }

local SETS: { [string]: Set } = {
	Savanna = { Index = 3,
		Low = { { "TallGrassCluster", 1.2 }, { "TallGrassCluster", 0.9 }, { "DryBoulder", 0.8 } },
		Mid = { { "AcaciaTree", 1 }, { "DryBoulder", 1.3 }, { "TallGrassCluster", 1.5 } },
		High = { { "AcaciaTree", 1.4 }, { "TermiteMound", 1.2 } },
		Back = { { "AcaciaTree", 1.9 }, { "AcaciaTree", 1.6 } },
		Hero = { "TermiteMound", 1.5 } },
	Jungle = { Index = 4,
		Low = { { "GiantFlower", 1 }, { "GiantFlower", 0.75 } },
		Mid = { { "PalmTree", 0.9 }, { "GiantFlower", 1.4 }, { "StoneTotem", 1 } },
		High = { { "PalmTree", 1.3 }, { "PalmTree", 1.1 } },
		Back = { { "PalmTree", 1.7 }, { "PalmTree", 1.5 } },
		Hero = { "VineArch", 1 } },
	Desert = { Index = 5,
		Low = { { "SaguaroCactus", 0.6 }, { "SaguaroCactus", 0.45 } },
		Mid = { { "SaguaroCactus", 1 }, { "SandstonePillar", 0.8 } },
		High = { { "SaguaroCactus", 1.4 }, { "SandstonePillar", 1.2 }, { "OasisPalm", 1.1 } },
		Back = { { "SandstonePillar", 1.6 }, { "MiniPyramid", 2 } },
		Hero = { "MiniPyramid", 1.1 } },
	Snow = { Index = 6,
		Low = { { "IceCrystalCluster", 0.9 }, { "Snowman", 0.8 }, { "IceCrystalCluster", 0.7 } },
		Mid = { { "FrostedPine", 0.9 }, { "Snowman", 1.1 }, { "IceCrystalCluster", 1.2 } },
		High = { { "FrostedPine", 1.3 }, { "FrostedPine", 1.1 } },
		Back = { { "FrostedPine", 1.8 }, { "FrostedPine", 1.6 } },
		Hero = { "IglooMini", 1.4 } },
	Swamp = { Index = 7,
		Low = { { "LilyPad", 1 }, { "GlowMushroom", 0.7 } },
		Mid = { { "GlowMushroom", 1.2 }, { "WillowTree", 0.8 }, { "BubbleCauldronRock", 1 } },
		High = { { "WillowTree", 1.3 }, { "GlowMushroom", 1.7 } },
		Back = { { "WillowTree", 1.8 }, { "WillowTree", 1.6 } },
		Hero = { "BubbleCauldronRock", 1.6 } },
	Ocean = { Index = 8,
		Low = { { "SeaweedCluster", 0.8 }, { "GiantClam", 0.9 }, { "CoralTree", 0.5 } },
		Mid = { { "CoralTree", 0.9 }, { "SeaweedCluster", 1.2 } },
		High = { { "CoralTree", 1.5 }, { "SeaweedCluster", 1.6 } },
		Back = { { "CoralTree", 2.1 }, { "CoralTree", 1.8 } },
		Hero = { "Anchor", 1.4 } },
	Volcano = { Index = 9,
		Low = { { "ObsidianSpire", 0.5 }, { "LavaGeyser", 0.7 } },
		Mid = { { "FernTree", 0.9 }, { "ObsidianSpire", 0.9 }, { "LavaGeyser", 1.1 } },
		High = { { "FernTree", 1.3 }, { "ObsidianSpire", 1.4 } },
		Back = { { "ObsidianSpire", 2 }, { "FernTree", 1.8 } },
		Hero = { "DinoRibcage", 1 } },
	Spooky = { Index = 10,
		Low = { { "Tombstone", 0.9 }, { "JackOLantern", 0.8 } },
		Mid = { { "TwistedDeadTree", 1 }, { "JackOLantern", 1.2 }, { "Tombstone", 1.2 } },
		High = { { "TwistedDeadTree", 1.5 }, { "TwistedDeadTree", 1.3 } },
		Back = { { "TwistedDeadTree", 2 }, { "TwistedDeadTree", 1.8 } },
		Hero = { "IronGate", 1.2 } },
	Sakura = { Index = 11,
		Low = { { "StoneLantern", 0.9 }, { "BlossomTree", 0.35 } },
		Mid = { { "BlossomTree", 0.8 }, { "StoneLantern", 1.3 }, { "BlossomTree", 0.65 } },
		High = { { "BlossomTree", 1.1 }, { "CastleTurret", 0.9 }, { "BlossomTree", 1.25 } },
		Back = { { "BlossomTree", 1.6 }, { "PagodaTower", 1.4 }, { "BlossomTree", 1.4 } },
		Hero = { "PagodaTower", 1 } },
	Alien = { Index = 12,
		Low = { { "NeonSpiralPlant", 0.6 }, { "FloatingCrystal", 0.6 } },
		Mid = { { "FloatingCrystal", 1 }, { "NeonSpiralPlant", 1 }, { "PlasmaPillar", 0.8 } },
		High = { { "PlasmaPillar", 1.2 }, { "FloatingCrystal", 1.5 }, { "NeonSpiralPlant", 1.5 } },
		Back = { { "PlasmaPillar", 1.7 }, { "FloatingCrystal", 2.1 } },
		Hero = { "UFOWreck", 1.4 } },
}

-- x from the lane's middle, ledge height, spacing, first z
local ROWS = {
	{ Key = "Low", X = 53, Y = 15, Every = 16, From = 12 },
	{ Key = "Mid", X = 63, Y = 28, Every = 16, From = 8 },
	{ Key = "High", X = 76, Y = 41, Every = 18, From = 14 },
	{ Key = "Back", X = 93, Y = 41, Every = 20, From = 8 },
	{ Key = "Back", X = 108, Y = 41, Every = 20, From = 18 },
}

return function(only: string?): string
	local kit = (script.Parent :: any).MapKit
	local dressing = (workspace :: any).Map.Dressing
	local report = {}
	for biome, set in SETS do
		if (only and only ~= biome) or not kit:FindFirstChild(`Prop_{biome}_{set.Hero[1]}`) then
			continue
		end
		local old = dressing:FindFirstChild(biome)
		if old then
			old:Destroy()
		end
		local folder = Instance.new("Folder")
		folder.Name = biome
		local count = 0
		local function put(piece: Piece, x: number, y: number, z: number, faceLane: boolean, turn: number)
			local model = kit[`Prop_{biome}_{piece[1]}`]:Clone()
			model:ScaleTo(piece[2])
			count += 1
			model.Name = `{piece[1]}_{count}`
			-- fronts look down -Z: turned to the lane, with a small twist so a row is not a stencil
			local yaw = (if x < 0 then -90 else 90) + (if faceLane then 0 else turn)
			model:PivotTo(CFrame.new(x, y, -(set.Index - 1) * LENGTH - z) * CFrame.Angles(0, math.rad(yaw), 0))
			for _, part in model:GetDescendants() do
				if part:IsA("BasePart") then
					part.CanCollide, part.CanQuery, part.CanTouch, part.CastShadow = false, false, false, false
				end
			end
			model.Parent = folder
		end
		for _, side in { -1, 1 } do
			for r, row in ROWS do
				local pieces = (set :: any)[row.Key] :: { Piece }
				local k = if side > 0 then 1 else 0
				for z = row.From, LENGTH - 6, row.Every do
					k += 1
					if not (row.Key == "Mid" and math.abs(z - LENGTH / 2) < 14) then
						put(pieces[(k + r) % #pieces + 1], side * row.X, row.Y, z, false, (k * 7 % 5 - 2) * 8)
					end
				end
			end
			put(set.Hero, side * 64, 28, LENGTH / 2, true, 0)
		end
		folder.Parent = dressing
		table.insert(report, `{biome} {count}`)
		task.wait()
	end
	return table.concat(report, ", ")
end
