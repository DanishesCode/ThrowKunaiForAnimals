--!nocheck
-- StarterGui.AimingAndRevealGui (UIReferences/23, 24; CoreLoop 11, 12), AimingAndRevealOverlay (edge to edge, no controls)
-- and TrainingQTEGui (UIReferences/05, 06). SA-6 binds them.
local K = require(script.Parent.Kit)
local new, text, icon = K.new, K.text, K.icon
local o2, s2, v2, rgb = UDim2.fromOffset, UDim2.fromScale, Vector2.new, Color3.fromRGB

local RAINBOW = ColorSequence.new({
	ColorSequenceKeypoint.new(0, rgb(110, 255, 120)), ColorSequenceKeypoint.new(0.25, rgb(255, 232, 80)), ColorSequenceKeypoint.new(0.5, rgb(255, 120, 90)),
	ColorSequenceKeypoint.new(0.75, rgb(255, 104, 214)), ColorSequenceKeypoint.new(1, rgb(120, 130, 255)),
})

local function rainbow()
	return new("UIGradient", "Rainbow", { Color = RAINBOW })
end

local function pop()
	return new("UIScale", "Pop")
end

-- Text whose width follows its words, for rows. phone = its size on phones.
local function word(name, value, size, phone, order, color)
	return text(name, value, size, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, S = { TextSize = phone }, T = { TextSize = phone + 1 }, TextColor3 = color, LayoutOrder = order })
end

local function rowIcon(name, key, scale, order)
	return icon(name, key, { Size = s2(scale, scale), SizeConstraint = Enum.SizeConstraint.RelativeYY, LayoutOrder = order })
end

local function aim(root)
	local f = new("Frame", "Aim", { Size = s2(1, 1), Parent = root })
	text("Header", "THROW AT AN ANIMAL!", 46, { AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 22), Size = o2(640, 56), -- a sideways phone has no room between the top bar and the MAX RANGE label, so it sits in the bar's empty middle
		S = { Size = o2(330, 34), Position = UDim2.new(0.5, 0, 0, -38) }, T = { Size = o2(330, 38), Position = UDim2.new(0.5, 0, 0, 14) }, Rotation = -4, Fit = true, Parent = f })

	-- range slider
	local slider = new("Frame", "RangeSlider", { AnchorPoint = v2(0, 0.5), Position = UDim2.new(0, 34, 0.5, 0), Size = o2(66, 440), S = { Position = UDim2.new(0, 14, 0.5, 0), Size = o2(58, 372) }, T = { Position = UDim2.new(0, 12, 0.5, 0), Size = o2(60, 430) }, Parent = f })
	for i, b in { { "UpButton", 0 }, { "DownButton", 1 } } do
		local button = K.button(b[1], "", "Red", { AnchorPoint = v2(0.5, b[2]), Position = s2(0.5, b[2]), Size = o2(64, 64), S = { Size = o2(58, 58) }, T = { Size = o2(60, 60) }, Parent = slider }, { corner = 14, plain = true })
		local arrow = new("Frame", "Arrow", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.62, 0.62), Rotation = if i == 1 then 0 else 180, Parent = button.Face })
		for layer = 1, 2 do -- outline first, then white on top, so the outline does not cut the tip
			for _, side in { -1, 1 } do
				new("Frame", "Bar", { AnchorPoint = K.MID, Position = s2(0.5 + side * 0.2, 0.5), Size = s2(0.62, 0.22), Rotation = side * 42, BackgroundColor3 = K.WHITE, ZIndex = layer, Parent = arrow }, { K.round(), if layer == 1 then K.border(2.5) else nil })
			end
		end
	end
	local track = new("TextButton", "Track", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = UDim2.new(1, 0, 1, -164), S = { Size = UDim2.new(1, 0, 1, -140) }, T = { Size = UDim2.new(1, 0, 1, -150) }, Text = "", Parent = slider }, {
		new("Frame", "Bar", { AnchorPoint = K.UP, Position = s2(0.5, 0), Size = UDim2.new(0, 14, 1, 0), BackgroundColor3 = K.WHITE }, { K.round(), K.border(3), K.grad(rgb(255, 150, 110), rgb(226, 46, 56)) }),
	})
	local thumb = icon("Thumb", "Range", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = o2(48, 48), ZIndex = 2, Parent = track })
	text("RangeLabel", "0", 21, { AnchorPoint = v2(0, 0.5), Position = UDim2.new(1, 6, 0.5, 0), Size = o2(96, 28), S = { Size = o2(80, 24) }, Fit = true, TextXAlignment = K.LEFT, TextColor3 = K.RED, Parent = thumb })

	-- Lucky Throw switch
	local lucky = new("TextButton", "LuckyThrowToggle", { AnchorPoint = v2(1, 0.5), Position = UDim2.new(1, -42, 0.5, 0), Size = o2(108, 108), S = { Position = UDim2.new(1, -30, 0.5, -24), Size = o2(80, 80) }, T = { Position = UDim2.new(1, -26, 0.5, 0), Size = o2(84, 84) }, Text = "", AutoButtonColor = false, Rotation = -3, Parent = f }, {
		new("Frame", "OnGlow", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(1.8, 1.8), Visible = false }, { K.burst(1, 0.15, 14, rgb(180, 255, 120)) }),
		new("Frame", "Face", { Size = s2(1, 1), BackgroundColor3 = K.WHITE }, {
			K.corner(18), K.grad(rgb(192, 124, 255), rgb(120, 54, 232)),
			new("UIStroke", "Border", { Thickness = 5, Color = K.WHITE, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, { rainbow() }),
			icon("Icon", "LuckyThrow", { AnchorPoint = K.UP, Position = s2(0.5, 0.06), Size = s2(0.6, 0.6) }),
			new("Frame", "Price", { AnchorPoint = v2(0.5, 1), Position = s2(0.5, 0.96), Size = s2(0.9, 0.28) }, { K.list("X", 4, "Center", "Center"), rowIcon("Coin", "Robux", 0.8, 1), word("Label", "13", 22, 18, 2) }),
			text("Count", "x3", 24, { AnchorPoint = v2(0.5, 1), Position = s2(0.5, 0.97), Size = s2(0.9, 0.3), Fit = true, Visible = false }),
		}),
	})
	lucky.OnGlow.Burst.Size = s2(1, 1)
	new("Frame", "KeyHint", { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -20, 0.5, 64), Size = o2(152, 34), S = { Position = UDim2.new(1, -8, 0.5, 24), Size = o2(124, 26) }, T = { Position = UDim2.new(1, -6, 0.5, 50), Size = o2(124, 26) }, Parent = f }, {
		K.list("X", 6, "Center", "Center"),
		new("Frame", "Key", { Size = o2(30, 30), BackgroundColor3 = K.WHITE, LayoutOrder = 1 }, { K.corner(7), K.border(2.5), text("Label", "Q", 20, { TextColor3 = K.INK, Outline = 0 }) }),
		word("Label", "PURCHASE", 22, 17, 2),
	})
	K.button("ExitAimButton", "X", "Red", { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -14, 0, 12), Size = o2(60, 60), S = { Position = UDim2.new(1, -8, 0, 6), Size = o2(56, 56) }, T = { Position = UDim2.new(1, -8, 0, 8), Size = o2(56, 56) }, Parent = f }, { size = 30, plain = true })
end

local function reveal(root)
	local f = new("Frame", "Reveal", { Size = s2(1, 1), Visible = false, Parent = root })
	K.button("SkipRevealBtn", "SKIP", "Dark", { AnchorPoint = v2(1, 1), Position = UDim2.new(1, -18, 1, -18), Size = o2(124, 60), S = { Position = UDim2.new(1, -8, 1, -120), Size = o2(96, 56) }, T = { Position = UDim2.new(1, -10, 1, -130), Size = o2(104, 56) }, Visible = false, Parent = f }, { size = 24, plain = true })

	local luck = new("Frame", "LuckTotalBanner", { AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 56), Size = o2(720, 78), S = { Position = UDim2.new(0.5, 0, 0, 2), Size = o2(480, 48) }, T = { Position = UDim2.new(0.5, 0, 0, 56), Size = o2(460, 52) }, Visible = false, Parent = f }, {
		K.list("X", 10, "Center", "Center"), pop(),
		rowIcon("IconLeft", "LuckyThrow", 0.7, 1), word("Label", "Luck", 38, 24, 2, rgb(122, 255, 134)), word("Value", "x1", 66, 40, 3), rowIcon("IconRight", "LuckyThrow", 0.7, 4),
	})
	rainbow().Parent = luck.Value

	-- top centre, over the luck total; sideways phones have room for it only beside Roblox's top bar buttons
	new("Frame", "BiomeFlythroughToast", { AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 4), Size = o2(440, 50), S = { Position = UDim2.new(0.5, 0, 0, -44), Size = o2(260, 40) }, T = { Position = UDim2.new(0.5, 0, 0, 8), Size = o2(340, 42) }, Visible = false, Parent = f }, {
		K.list("X", 10, "Center", "Center"), pop(), rowIcon("Icon", "Biome_Forest", 0.9, 1), word("Label", "Forest", 42, 28, 2), rowIcon("IconRight", "Biome_Forest", 0.9, 3),
	}).IconRight.Visible = false
	-- a Lucky Throw, in the same place until the biome's name comes
	local pill = new("Frame", "LuckyPill", { AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 4), Size = o2(320, 46), S = { Position = UDim2.new(0.5, 0, 0, -44), Size = o2(230, 36) }, T = { Position = UDim2.new(0.5, 0, 0, 8), Size = o2(250, 40) }, BackgroundTransparency = 0, BackgroundColor3 = K.WHITE, Visible = false, Parent = f }, {
		K.list("X", 10, "Center", "Center"), pop(), K.round(), K.grad(rgb(96, 30, 170), rgb(52, 12, 104)),
		rowIcon("Icon", "LuckyThrow", 0.72, 1), word("Label", "LUCKY THROW", 26, 18, 2), rowIcon("IconRight", "LuckyThrow", 0.72, 3),
		new("UIStroke", "Border", { Thickness = 4, Color = K.WHITE, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, { rainbow() }),
	})
	rainbow().Parent = pill.Label
	-- the odds tick up over the silhouette
	text("OddsTicker", "[1 in 1]", 84, { AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 62), Size = o2(700, 104), S = { Position = UDim2.new(0.5, 0, 0, 14), Size = o2(480, 66) }, T = { Position = UDim2.new(0.5, 0, 0, 50), Size = o2(460, 78) }, Rotation = -2, Fit = true, Visible = false, ZIndex = 2, Parent = f })

	-- sizes and mutation reached so far, small at the bottom
	new("Frame", "SizeStack", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -18), Size = o2(400, 300), S = { Position = UDim2.new(0.5, 0, 1, -8), Size = o2(300, 220) }, T = { Position = UDim2.new(0.5, 0, 1, -90), Size = o2(300, 260) }, Visible = false, Parent = f }, { K.list("Y", 0, "Center", "Bottom") })

	-- the catch: loose texts round the animal, no card
	local card = new("Frame", "FinalRevealCard", { Size = s2(1, 1), Visible = false, Parent = f }, {
		text("NameLabel", "FOREST STAG", 70, { AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 16), Size = o2(900, 78), S = { Position = UDim2.new(0.5, 0, 0, -4), Size = o2(560, 52) }, T = { Position = UDim2.new(0.5, 0, 0, 34), Size = o2(460, 62) }, Rotation = -2, Fit = true }),
		text("RarityLabel", "EPIC", 34, { AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 92), Size = o2(500, 38), S = { Position = UDim2.new(0.5, 0, 0, 44), Size = o2(360, 28) }, T = { Position = UDim2.new(0.5, 0, 0, 96), Size = o2(400, 34) }, TextColor3 = K.Icons.Rarity.Epic.Text, Fit = true }),
		text("MutationLabel", "SILVER", 30, { AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 128), Size = o2(500, 34), S = { Position = UDim2.new(0.5, 0, 0, 70), Size = o2(360, 26) }, T = { Position = UDim2.new(0.5, 0, 0, 128), Size = o2(400, 30) }, TextColor3 = rgb(222, 232, 246), Fit = true }),
		text("OddsLabel", "[1 in 2,400]", 74, { AnchorPoint = K.MID, Position = UDim2.new(0.84, 0, 0, 55), Size = o2(400, 88), S = { Position = UDim2.new(0.85, 0, 0, 22), Size = o2(280, 60) }, T = { Position = UDim2.new(0.67, 0, 0, 194), Size = o2(290, 62) }, Rotation = 0, Fit = true }),
		text("NewBadge", "NEW!", 62, { AnchorPoint = K.MID, Position = UDim2.new(0.16, 0, 0, 55), Size = o2(260, 74), S = { Position = UDim2.new(0.15, 0, 0, 22), Size = o2(180, 56) }, T = { Position = UDim2.new(0.22, 0, 0, 190), Size = o2(180, 56) }, TextColor3 = rgb(255, 232, 80), Rotation = -12, Fit = true }),
		text("IncomeLabel", "+$940/s", 48, { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -70), Size = o2(520, 56), S = { Position = UDim2.new(0.5, 0, 1, -42), Size = o2(360, 42) }, T = { Position = UDim2.new(0.5, 0, 1, -142), Size = o2(400, 50) }, TextColor3 = K.MONEY, Fit = true }),
		text("SizeLabel", "BIG", 44, { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -20), Size = o2(520, 52), S = { Position = UDim2.new(0.5, 0, 1, -6), Size = o2(360, 38) }, T = { Position = UDim2.new(0.5, 0, 1, -94), Size = o2(400, 48) }, Fit = true }),
	})
	for _, label in { f.OddsTicker, card.OddsLabel } do
		local colors = rainbow()
		colors.Enabled, colors.Parent = false, label -- on from a million
	end
	for _, label in card:GetChildren() do
		pop().Parent = label
	end
end

local function templates(gui)
	local t = K.templates(gui)
	local tag = new("BillboardGui", "AnimalTag", { Size = o2(170, 46), StudsOffsetWorldSpace = Vector3.new(0, 3, 0), AlwaysOnTop = true, LightInfluence = 0, MaxDistance = 220, Enabled = false, ResetOnSpawn = false, Parent = t }, {
		text("NameLabel", "Forest Stag", 17, { Size = s2(1, 0.52), Fit = true }),
		text("RarityLabel", "Epic", 14, { Position = s2(0, 0.52), Size = s2(1, 0.44), TextColor3 = K.Icons.Rarity.Epic.Text, Fit = true }),
	})
	for _, d in tag:GetDescendants() do -- a billboard is drawn 1:1, whatever the HUD scale
		d:RemoveTag("FitText")
	end
	text("DicePop", "x5", 58, { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = o2(406, 72), S = { Size = o2(290, 49) }, T = { Size = o2(290, 49) }, TextColor3 = rgb(204, 150, 255), Fit = true, Visible = false, Parent = t })
	-- size and mutation words beside the animal
	text("SizeMutationPopText", "HUGE!", 92, { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = o2(400, 104), S = { Size = o2(270, 70) }, T = { Size = o2(215, 62) }, Fit = true, Visible = false, Parent = t })
	pop().Parent, pop().Parent = t.DicePop, t.SizeMutationPopText
	new("Frame", "SizeChip", { Size = o2(320, 38), S = { Size = o2(240, 28) }, T = { Size = o2(240, 32) }, Visible = false, Parent = t }, { pop(), text("Label", "BIG", 32, { Fit = true }) })
	new("SurfaceGui", "MaxRangeWall", { SizingMode = Enum.SurfaceGuiSizingMode.FixedSize, CanvasSize = v2(1000, 500), LightInfluence = 0, Brightness = 1.4, Enabled = false, ResetOnSpawn = false, Parent = t }, {
		new("Frame", "Wall", { Size = s2(1, 1), BackgroundColor3 = rgb(255, 40, 62), BackgroundTransparency = 0.45 }, {
			new("UIGradient", "Gradient", { Rotation = 90, Transparency = NumberSequence.new(0, 0.35) }),
			new("Frame", "Row", { Position = s2(0, 0.62), Size = s2(1, 0.24) }, {
				K.list("X", 18, "Center", "Center"), icon("Icon", "Range", { Size = o2(96, 96), LayoutOrder = 1 }),
				text("Label", "MAX RANGE", 100, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 2 }),
			}),
		}),
	})
end

return function()
	local gui = K.gui("AimingAndRevealGui", 40)
	local root = K.root(gui)
	aim(root)
	reveal(root)
	templates(gui)
	gui.Parent = game.StarterGui

	-- Edge to edge: nothing here takes input.
	local over = K.gui("AimingAndRevealOverlay", 38, "None")
	local cross = new("Frame", "Crosshair", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = o2(44, 44), Visible = false, Parent = K.root(over) })
	for _, a in { { 0.5, 0.12, 4, 12 }, { 0.5, 0.88, 4, 12 }, { 0.12, 0.5, 12, 4 }, { 0.88, 0.5, 12, 4 } } do
		new("Frame", "Line", { AnchorPoint = K.MID, Position = s2(a[1], a[2]), Size = o2(a[3], a[4]), BackgroundColor3 = K.WHITE, Parent = cross }, { K.border(1.5) })
	end
	new("Frame", "Dot", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = o2(9, 9), BackgroundColor3 = rgb(255, 60, 70), Parent = cross }, { K.round(), K.border(1.5) })
	-- Anim/ThrowStage rolls the dice in here; its background darkens the lane behind them.
	new("ViewportFrame", "DiceView", { Size = s2(1, 1), Visible = false, BackgroundColor3 = rgb(0, 0, 0), Ambient = rgb(225, 225, 225), LightColor = rgb(70, 70, 70), LightDirection = Vector3.new(-0.4, -1, -0.8), Parent = over })
	new("Frame", "ImpactFrameOverlay", { Size = s2(1, 1), Visible = false, Parent = over })
	new("Frame", "CircularIrisWipe", { Size = s2(1, 1), Visible = false, ZIndex = 5, Parent = over }, {
		new("Frame", "Hole", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(1.3, 1.3), SizeConstraint = Enum.SizeConstraint.RelativeXX }, {
			K.round(), new("UIStroke", "Black", { Thickness = 3000, Color = K.INK, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }),
			new("Frame", "Rim", { Size = s2(1, 1), ZIndex = 2 }, { K.round(), new("UIStroke", "White", { Thickness = 7, Color = K.WHITE, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }) }),
		}),
		new("Frame", "Disc", { Size = s2(1, 1), BackgroundColor3 = K.INK, Visible = false, ZIndex = 2 }),
	})
	over.Parent = game.StarterGui

	local qte = K.gui("TrainingQTEGui", 12)
	local ring = new("TextButton", "Ring", { AnchorPoint = K.MID, Position = s2(0.52, 0.5), Size = o2(200, 200), S = { Size = o2(150, 150) }, T = { Size = o2(170, 170) }, Text = "", AutoButtonColor = false, Visible = false, Parent = K.root(qte) })
	local eye = new("Frame", "Bullseye", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.48, 0.48), BackgroundColor3 = rgb(244, 62, 70), ZIndex = 2, Parent = ring }, { K.round(), K.border(3.5, rgb(130, 16, 34)), pop() })
	new("Frame", "White", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.64, 0.64), BackgroundColor3 = K.WHITE, Parent = eye }, { K.round() })
	new("Frame", "Red", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.34, 0.34), BackgroundColor3 = rgb(244, 62, 70), ZIndex = 2, Parent = eye }, { K.round() })
	new("Frame", "SweetRing", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.56, 0.56), Parent = ring }, { K.round(), new("UIStroke", "Stroke", { Thickness = 9, Color = rgb(122, 240, 96), Transparency = 0.45 }) })
	new("Frame", "ShrinkRing", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(1, 1), ZIndex = 3, Parent = ring }, { K.round(), new("UIStroke", "Stroke", { Thickness = 6, Color = rgb(255, 214, 82) }) })
	text("ClickLabel", "CLICK!", 40, { AnchorPoint = K.MID, Position = s2(0.5, 0.98), Size = s2(1.2, 0.26), Rotation = -5, TextColor3 = K.GOLD, Fit = true, ZIndex = 4, Parent = ring })
	local exit = K.button("ExitBtn", "TAP TO EXIT", "Red", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -14), Size = o2(250, 60), S = { Position = UDim2.new(0.5, 0, 1, -6), Size = o2(210, 56) }, T = { Position = UDim2.new(0.5, 0, 1, -150), Size = o2(220, 56) }, Visible = false, Parent = ring.Parent }, { size = 26 })
	-- the tutorial's nudge out of training; the point of the arrow is its anchor
	icon("Cursor", "Cursor", { AnchorPoint = v2(0.2, 0.12), Position = s2(0.85, 0.12), Size = o2(76, 76), S = { Size = o2(64, 64) }, T = { Size = o2(64, 64) }, Visible = false, ZIndex = 6, Parent = exit })
	new("UIScale", "Press").Parent = exit.Cursor
	local t = K.templates(qte)
	new("Frame", "PerfectPop", { AnchorPoint = K.MID, Position = s2(0.52, 0.34), Size = o2(360, 76), S = { Size = o2(240, 50) }, T = { Size = o2(260, 54) }, Rotation = -5, Visible = false, Parent = t }, { pop(), text("Label", "PERFECT!", 60, { TextColor3 = K.GOLD, Fit = true }) })
	new("Frame", "RangePop", { AnchorPoint = K.MID, Position = s2(0.52, 0.26), Size = o2(220, 44), S = { Size = o2(160, 32) }, T = { Size = o2(170, 34) }, Visible = false, Parent = t }, {
		K.list("X", 5, "Center", "Center"), pop(), word("Plus", "+", 34, 24, 1, K.GOLD), rowIcon("Icon", "Range", 0.9, 2), word("Label", "90", 34, 24, 3, K.RED),
	})
	qte.Parent = game.StarterGui
end
