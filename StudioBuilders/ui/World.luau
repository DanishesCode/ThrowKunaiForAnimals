--!nocheck
-- WorldLabelsGui.Templates: every label that hangs in the hub. Cloned by PlotPlacementController and HubLabelsController.
-- Billboards are sized in studs plus pixels: they grow as the player comes near and stay readable (12 px) from far on a phone.
local K = require(script.Parent.Kit)
local new, icon = K.new, K.icon
local s2, o2, v2 = UDim2.fromScale, UDim2.fromOffset, Vector2.new
local rgb = Color3.fromRGB

local GREEN, RED, BLUE = rgb(98, 236, 78), rgb(255, 72, 72), rgb(92, 190, 255)
local M = {}

-- Text that fills its box: x, y, w, h are shares of the parent.
local function text(name, words, x, y, w, h, props)
	props = props or {}
	props.Position, props.Size, props.TextScaled, props.TextTruncate = s2(x, y), s2(w, h), true, Enum.TextTruncate.None
	return K.text(name, words, 20, props)
end

-- studs and extra pixels, width and height
local function billboard(name, studsX, pxX, studsY, pxY, far, children)
	return new("BillboardGui", name, { Enabled = false, Size = UDim2.new(studsX, pxX, studsY, pxY), MaxDistance = far, DistanceLowerLimit = 20, LightInfluence = 0, ResetOnSpawn = false }, children)
end

local function surface(name, props, children)
	props.Enabled, props.SizingMode, props.PixelsPerStud, props.LightInfluence = false, Enum.SurfaceGuiSizingMode.PixelsPerStud, 30, 0
	return new("SurfaceGui", name, props, children)
end

local function round(name, x, y, size, color)
	return new("Frame", name, { AnchorPoint = K.MID, Position = s2(x, y), Size = s2(size, size), SizeConstraint = Enum.SizeConstraint.RelativeYY, BackgroundColor3 = color }, { K.round() })
end

-- Sun behind a cloud, drawn from circles. The dark copies underneath are the outline.
local function clearSky()
	local f = new("Frame", "ClearSky", { AnchorPoint = K.UP, Position = s2(0.5, 0.05), Size = s2(1, 0.46) })
	local sky = new("Frame", "Box", { AnchorPoint = K.UP, Position = s2(0.5, 0), Size = s2(1.6, 1), SizeConstraint = Enum.SizeConstraint.RelativeYY, Parent = f })
	local puffs = { { 0.3, 0.66, 0.42 }, { 0.5, 0.52, 0.6 }, { 0.68, 0.66, 0.44 } }
	round("SunEdge", 0.68, 0.32, 0.6, K.INK).Parent = sky
	round("Sun", 0.68, 0.32, 0.54, rgb(255, 208, 54)).Parent = sky
	for _, layer in { { "Edge", 0.06, K.INK }, { "Puff", 0, K.WHITE } } do
		for _, p in puffs do
			round(layer[1], p[1], p[2], p[3] + layer[2], layer[3]).Parent = sky
		end
		new("Frame", layer[1], { AnchorPoint = K.MID, Position = s2(0.49, 0.77), Size = s2(0.5 + layer[2] * 0.6, 0.2 + layer[2]), BackgroundColor3 = layer[3], Parent = sky }, { K.round() })
	end
	return f
end

function M.Build()
	local gui = K.gui("WorldLabelsGui", 1)
	local t = K.templates(gui)
	local function add(o)
		o.Parent = t
		return o
	end

	---------------------------------------------------------------- plots
	add(new("BillboardGui", "PlotAnimalTag", { Enabled = false, Size = o2(230, 44), MaxDistance = 45, LightInfluence = 0 }, {
		K.text("NameLabel", "Golden Rooster", 17, { Size = s2(1, 0.5) }),
		K.text("Income", "$81.9/s", 17, { Position = s2(0, 0.5), Size = s2(1, 0.5), TextColor3 = K.MONEY }),
	}))
	add(billboard("PlotOwnerTag", 9, 100, 7, 66, 190, {
		text("NameLabel", "Player", 0, 0, 1, 0.22),
		new("ImageLabel", "Avatar", { AnchorPoint = K.UP, Position = s2(0.5, 0.26), Size = s2(0.46, 0.46), SizeConstraint = Enum.SizeConstraint.RelativeYY, BackgroundColor3 = rgb(150, 214, 255) }, { K.round(), K.border(2.5, K.WHITE) }),
		text("Income", "$0/s", 0, 0.76, 1, 0.24, { TextColor3 = K.MONEY }),
	})).SizeOffset = v2(0, 0.5)
	local pill = K.button("Price", "$500K", "Green", { AnchorPoint = v2(0.5, 1), Position = s2(0.5, 0.95), Size = s2(0.62, 0.29), Active = false, Interactable = false }, { plain = true, corner = 10 })
	pill.Face.Label:Destroy()
	text("Label", "$500K", 0.05, 0.08, 0.9, 0.84).Parent = pill.Face
	add(surface("PlotSign", { MaxDistance = 130 }, {
		new("Frame", "Board", { Size = s2(1, 1), BackgroundColor3 = rgb(58, 34, 24) }),
		text("Title", "EXPAND PLOT", 0.05, 0.05, 0.9, 0.22),
		new("Frame", "Row", { Position = s2(0, 0.31), Size = s2(1, 0.3) }, {
			icon("Icon", "Paw", { AnchorPoint = K.MID, Position = s2(0.28, 0.5), Size = s2(1.05, 1.05), SizeConstraint = Enum.SizeConstraint.RelativeYY }),
			text("Slots", '8 &gt; <font color="#62EC4E">10</font>', 0.41, 0, 0.55, 1, { RichText = true, TextXAlignment = K.LEFT }),
		}),
		pill,
	}))
	add(billboard("PadTag", 6, 96, 2, 36, 60, {
		text("Price", "$1K", 0, 0, 1, 0.56, { TextColor3 = GREEN, Attr = { Good = GREEN, Bad = RED } }),
		text("Gain", "+140 Range / throw", 0, 0.6, 1, 0.4, { TextColor3 = BLUE }),
	})).SizeOffset = v2(0, 0.5)
	-- What the E prompt looks like. Touch taps the button.
	local up = K.button("Button", "UPGRADE", "Green", { Position = o2(56, 22), Size = o2(150, 46) }, { size = 22, plain = true, corner = 14 })
	local prompt = add(billboard("PlotPrompt", 0, 212, 0, 72, 60, {
		new("Frame", "Key", { Position = o2(4, 24), Size = o2(42, 42), BackgroundColor3 = K.WHITE }, { K.corner(10), K.border(3), K.text("Label", "E", 24, { TextColor3 = K.INK, Outline = 0, Fit = true }) }),
		K.text("NameLabel", "Stone Golem", 17, { Position = o2(46, 0), Size = o2(166, 20), Fit = true }),
		up,
	}))
	prompt.SizeOffset, prompt.AlwaysOnTop, prompt.Active = v2(0, -0.5), true, true
	add(billboard("ShotTag", 10, 46, 2.6, 12, 170, {
		text("Amount", "+90", 0, 0, 0.4, 1, { TextColor3 = rgb(255, 158, 44), TextXAlignment = K.RIGHT }),
		icon("Icon", "Range", { AnchorPoint = K.MID, Position = s2(0.51, 0.5), Size = s2(0.9, 0.9), SizeConstraint = Enum.SizeConstraint.RelativeYY }),
		text("Unit", "/ shot", 0.62, 0.08, 0.38, 0.84, { TextXAlignment = K.LEFT }),
	})).SizeOffset = v2(0, 0.5)

	---------------------------------------------------------------- hub
	add(billboard("GiftTag", 9, 110, 4.2, 48, 130, {
		text("Title", "FREE GIFT!", 0, 0, 1, 0.38, { TextColor3 = rgb(200, 120, 255) }),
		text("Reward", "+1 Lucky Throw", 0, 0.4, 1, 0.29, { TextColor3 = rgb(96, 226, 255) }),
		text("State", "Ready to Claim!", 0, 0.71, 1, 0.29, { TextColor3 = GREEN, Attr = { Good = GREEN, Wait = K.WHITE } }),
	})).SizeOffset = v2(0, 0.5)
	add(billboard("ExclusiveTag", 9, 110, 4.2, 48, 130, {
		text("Tag", "[EXCLUSIVE]", 0, 0, 1, 0.3, { TextColor3 = RED }),
		text("NameLabel", "Celestial Kunai", 0, 0.31, 1, 0.36, { TextColor3 = K.GOLD }),
		new("Frame", "Price", { Position = s2(0, 0.69), Size = s2(1, 0.31) }, {
			text("Only", "ONLY", 0, 0, 0.42, 1, { TextXAlignment = K.RIGHT }),
			text("Icon", "R$", 0.435, 0, 0.15, 1),
			text("Label", "999", 0.59, 0, 0.41, 1, { TextXAlignment = K.LEFT }),
		}),
	})).SizeOffset = v2(0, 0.5)
	add(billboard("UpdateTag", 9, 80, 3.6, 34, 170, {
		text("Title", "UPDATE 1", 0, 0, 1, 0.56),
		text("Line", "COMING SOON", 0, 0.58, 1, 0.42),
	})).SizeOffset = v2(0, 0.5)
	add(surface("UpdateScreen", { MaxDistance = 150 }, {
		new("Frame", "Board", { Size = s2(1, 1), BackgroundColor3 = rgb(14, 13, 18) }),
		text("Mark", "???", 0.08, 0.08, 0.84, 0.62, { TextColor3 = rgb(255, 216, 46) }),
		text("Line", "NEW ANIMALS", 0.06, 0.76, 0.88, 0.16),
	}))
	local sky = new("Frame", "Sky", { Position = s2(0, 0.2), Size = s2(1, 0.8), BackgroundColor3 = K.WHITE, ClipsDescendants = true }, {
		K.grad(rgb(74, 168, 255), rgb(168, 224, 255)),
		clearSky(),
		icon("Icon", "Weather_Blizzard", { AnchorPoint = K.UP, Position = s2(0.5, 0.05), Size = s2(0.46, 0.46), SizeConstraint = Enum.SizeConstraint.RelativeYY, Visible = false }),
		text("State", "CLEAR SKIES", 0.04, 0.54, 0.92, 0.2),
		text("Next", "NEXT EVENT 01:52", 0.06, 0.78, 0.88, 0.15),
	})
	add(surface("WeatherScreen", { MaxDistance = 150 }, {
		new("Frame", "Header", { Size = s2(1, 0.2), BackgroundColor3 = rgb(92, 56, 34) }, { text("Title", "WEATHER FORECAST", 0.05, 0.14, 0.9, 0.72) }),
		sky,
	}))
	add(surface("ShopSign", { MaxDistance = 170 }, {
		new("Frame", "Board", { Size = s2(1, 1), BackgroundColor3 = rgb(74, 44, 28) }),
		text("Title", "KUNAI SHOP", 0.05, 0.12, 0.9, 0.76),
	}))
	gui.Parent = game.StarterGui
	return gui
end

return M
