--!nocheck
-- The four hub leaderboards, on plain parts in ServerStorage.BuildTools.Leaderboards until the models are placed.
-- Everything is sized by scale, so the SurfaceGuis fit whatever size the model's Header and Panel turn out to be.
local K = require(script.Parent.Kit)
local new, text = K.new, K.text
local s2, v2, rgb = UDim2.fromScale, Vector2.new, Color3.fromRGB

local BOARDS = {
	{ "TopMoney", "TOP MONEY", "Total money earned", "Cash" },
	{ "BiggestRange", "BIGGEST RANGE", "Longest throw range", "Range" },
	{ "LuckiestCatch", "LUCKIEST CATCH", "Rarest animal caught", "LuckyThrow" },
	{ "LongestPlaytime", "LONGEST PLAYTIME", "Total time played", "Trophy" },
}
local COLORS = {
	Row1 = { rgb(255, 226, 92), rgb(240, 160, 24) }, Row2 = { rgb(226, 234, 246), rgb(146, 160, 186) }, Row3 = { rgb(240, 164, 98), rgb(180, 94, 42) },
	Row = { rgb(70, 152, 240), rgb(36, 98, 200) },
}

local function surface(name, part)
	return new("SurfaceGui", name, {
		Face = Enum.NormalId.Front, SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud, PixelsPerStud = 60, LightInfluence = 0, MaxDistance = 150,
		ClipsDescendants = true, ZIndexBehavior = Enum.ZIndexBehavior.Sibling, Parent = part,
	})
end

-- Text that always fills its box: boards are read from a distance, so there is no fixed size.
local function big(name, words, x, w, align, color, y, h)
	return text(name, words, 40, { Position = s2(x, y or 0.12), Size = s2(w, h or 0.76), TextScaled = true, RichText = false, TextXAlignment = align, TextColor3 = color, TextTruncate = Enum.TextTruncate.None })
end

local function row(name, height)
	local c = COLORS[name]
	local avatar = new("ImageLabel", "Avatar", { AnchorPoint = v2(0, 0.5), Position = s2(0.13, 0.5), Size = s2(0.9, 0.86), SizeConstraint = Enum.SizeConstraint.RelativeYY, BackgroundColor3 = K.INK }, { K.round() })
	avatar.BackgroundTransparency = 0.7
	return new("Frame", name, { Size = s2(1, height), BackgroundColor3 = K.WHITE }, {
		new("UICorner", "Corner", { CornerRadius = UDim.new(0.18, 0) }), K.border(3), K.grad(c[1], c[2]),
		big("Rank", "#10", 0.015, 0.105, Enum.TextXAlignment.Center, K.WHITE),
		avatar,
		big("PlayerName", "PlayerName", 0.235, 0.465, K.LEFT, K.WHITE, 0.17, 0.66),
		big("Score", "$1.5K", 0.7, 0.28, K.RIGHT, K.MONEY),
	})
end

return function()
	local tools = game.ServerStorage.BuildTools
	local old = tools:FindFirstChild("Leaderboards")
	if old then
		old:Destroy()
	end
	local folder = new("Folder", "Leaderboards")
	for i, b in BOARDS do
		local model = new("Model", b[1], { Parent = folder })
		local function part(name, y, h)
			return new("Part", name, { Anchored = true, Size = Vector3.new(11, h, 0.4), CFrame = CFrame.new((i - 2) * 16, y, 0), Color = rgb(42, 49, 74), Material = Enum.Material.SmoothPlastic, Parent = model })
		end
		local title = surface("Title", part("Header", 11, 3))
		new("Frame", "Bar", { Size = s2(1, 1), BackgroundColor3 = K.WHITE, Parent = title }, {
			K.grad(K.Theme.Green[1], K.Theme.Green[2]), K.studs(100000, 0.86), K.shine(0.22),
			K.icon("Icon", b[4], { AnchorPoint = v2(0, 0.5), Position = s2(0.025, 0.5), Size = s2(0.8, 0.8), SizeConstraint = Enum.SizeConstraint.RelativeYY }),
			big("Title", b[2], 0.25, 0.72, K.LEFT, K.WHITE, 0.08, 0.52),
			big("Subtitle", b[3], 0.25, 0.72, K.LEFT, K.WHITE, 0.62, 0.28),
		})
		local board = surface("Board", part("Panel", 4.9, 9))
		new("Frame", "Back", { Size = s2(1, 1), BackgroundColor3 = K.PANEL, ZIndex = 0, Parent = board })
		new("Frame", "List", { Position = s2(0.02, 0.018), Size = s2(0.96, 0.964), Parent = board }, {
			new("UIListLayout", "Layout", { Padding = UDim.new(0.01, 0), SortOrder = Enum.SortOrder.LayoutOrder }),
		})
		local empty = big("Empty", "No scores yet", 0.15, 0.7, Enum.TextXAlignment.Center, K.WHITE, 0.42, 0.12)
		empty.Parent = board
		local t = new("Frame", "Templates", { Size = s2(1, 1), Visible = false, Parent = board })
		for _, r in { { "Row1", 0.118 }, { "Row2", 0.118 }, { "Row3", 0.118 }, { "Row", 0.079 } } do
			row(r[1], r[2]).Parent = t
		end
	end
	folder.Parent = tools
	return folder
end
