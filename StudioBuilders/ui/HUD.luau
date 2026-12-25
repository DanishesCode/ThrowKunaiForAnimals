--!nocheck
-- StarterGui.MainHUD and TopbarGui. Kept as empty as the reference: UIReferences/01 (normal) and 04 (training).
local K = require(script.Parent.Kit)
local new, text, icon = K.new, K.text, K.icon
local o2, s2, v2, rgb = UDim2.fromOffset, UDim2.fromScale, Vector2.new, Color3.fromRGB

-- Square button, anchored at its middle because it grows on hover: icon, then its label along the bottom edge. No label = icon only.
local function square(name, label, key, role, at, props)
	props = props or {}
	props.AnchorPoint, props.Position, props.Size = K.MID, at[1], props.Size or o2(112, 112)
	props.S, props.T = props.S or { Size = o2(78, 78) }, props.T or { Size = o2(82, 82) }
	props.S.Position, props.T.Position = at[2], at[3]
	local b = K.button(name, "", role, props, { corner = 13 })
	icon("Icon", key, { AnchorPoint = K.UP, Position = s2(0.5, if label then 0.04 else 0.1), Size = if label then s2(0.64, 0.64) else s2(0.8, 0.8), Parent = b.Face })
	if label then
		text("Label", label, 30, { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -2), Size = UDim2.new(1, 6, 0.34, 0), Fit = true, ZIndex = 2, Parent = b.Face })
	end
	return b
end

-- A bright slab drawn smaller than its tap area: the button is invisible, Lip and Face are the visible part.
local function slab(name, colors, at, props)
	props.Text, props.AutoButtonColor = "", false
	return new("TextButton", name, props, {
		new("Frame", "Lip", { AnchorPoint = v2(at.x, 0), Position = UDim2.new(at.x, 0, 0, at.y + 3), Size = at.size, S = { Size = at.phone }, T = { Size = at.phone }, BackgroundColor3 = colors[3] }, { K.corner(8), K.border(3) }),
		new("Frame", "Face", { AnchorPoint = v2(at.x, 0), Position = UDim2.new(at.x, 0, 0, at.y), Size = at.size, S = { Size = at.phone }, T = { Size = at.phone }, BackgroundColor3 = K.WHITE }, { K.corner(8), K.grad(colors[1], colors[2]) }),
	})
end

-- Every colour on `parent`; RetentionController's modules turn it.
local function rainbow(parent, on, strength)
	local colors = {}
	for i = 0, 6 do
		table.insert(colors, ColorSequenceKeypoint.new(i / 6, Color3.fromHSV(i / 6 % 1, strength, 1)))
	end
	new("UIGradient", "Rainbow", { Color = ColorSequence.new(colors), Enabled = on, Parent = parent })
end

local function pricePill(price, props)
	props.BackgroundColor3 = K.INK
	return new("Frame", "Price", props, {
		K.round(), K.list("X", 4, "Center", "Center"),
		icon("Coin", "Robux", { Size = s2(0.72, 0.72), SizeConstraint = Enum.SizeConstraint.RelativeYY, LayoutOrder = 1 }),
		text("Label", tostring(price), 21, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, S = { TextSize = 19 }, T = { TextSize = 19 }, LayoutOrder = 2 }),
	})
end

-- One line of outlined text with an icon.
local function counter(name, key, value, color, order, class, height)
	return new(class, name, { Size = UDim2.new(1, 0, 0, height), LayoutOrder = order }, {
		K.list("X", 6, "Left", "Bottom"),
		icon("Icon", key, { Size = o2(52, 52), LayoutOrder = 1, S = { Size = o2(34, 34) }, T = { Size = o2(35, 35) } }),
		text("Value", value, 42, { Size = o2(0, 52), AutomaticSize = Enum.AutomaticSize.X, TextColor3 = color, LayoutOrder = 2, S = { Size = o2(0, 34), TextSize = 27 }, T = { Size = o2(0, 35), TextSize = 28 } }),
		text("Mult", "(x1)", 30, { Size = o2(0, 46), AutomaticSize = Enum.AutomaticSize.X, TextColor3 = K.GOLD, LayoutOrder = 3, S = { Size = o2(0, 30), TextSize = 19 }, T = { Size = o2(0, 31), TextSize = 19 } }),
	})
end

-- Bottom right: the next event as plain text, always; while it runs its big icon with the time left. The shop offer
-- (RetentionController.Offers) stands above it.
local function corner(root)
	local stack = new("Frame", "BottomRight", { AnchorPoint = v2(1, 1), Position = s2(1, 1), Size = o2(300, 300), Parent = root })

	-- RetentionController moves both aside when a jump button is in the way.
	local offer = new("Frame", "Offer", {
		AnchorPoint = v2(1, 1), Position = UDim2.new(1, -12, 1, -80), Size = o2(190, 156), Visible = false, Parent = stack,
		S = { Size = o2(94, 112) }, T = { Size = o2(94, 112) }, -- on phones under the pet button
	})
	local slide = new("Frame", "Slide", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(1, 1), Parent = offer }, { new("UIScale", "Pop") })
	-- no card: picture, name and a tilted price straight on the game
	new("TextButton", "Card", { Size = s2(1, 1), Text = "", AutoButtonColor = false, Parent = slide }, {
		new("Frame", "Art", { AnchorPoint = K.UP, Position = s2(0.5, 0), Size = s2(0.76, 0.76), SizeConstraint = Enum.SizeConstraint.RelativeYY, S = { Size = s2(0.7, 0.7) }, T = { Size = s2(0.7, 0.7) } }, {
			icon("Icon", "Cash1", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.96, 0.96), ZIndex = 2 }),
		}),
		text("Title", "Cash Stack", 28, { AnchorPoint = v2(0.5, 1), Position = s2(0.5, 1), Size = s2(1, 0.25), Fit = true, ZIndex = 3, S = { Size = s2(0.86, 0.31) }, T = { Size = s2(0.86, 0.31) } }),
		text("Amount", "+13.2K", 40, { AnchorPoint = v2(0.5, 1), Position = s2(0.5, 0.79), Size = s2(1, 0.3), TextColor3 = rgb(255, 98, 98), Fit = true, Visible = false, ZIndex = 4, S = { Position = s2(0.5, 0.76), Size = s2(1, 0.33) }, T = { Position = s2(0.5, 0.76), Size = s2(1, 0.33) } }), -- Range packs
		text("Price", "R$ 25", 32, { AnchorPoint = K.MID, Position = s2(0.74, 0.14), Size = s2(0.56, 0.27), Rotation = 14, TextColor3 = rgb(255, 224, 64), Fit = true, ZIndex = 4, S = { Position = s2(0.6, 0.12), Size = s2(0.66, 0.24) }, T = { Position = s2(0.6, 0.12), Size = s2(0.66, 0.24) } }),
	})
	new("UIScale", "Pulse").Parent = slide.Card.Price

	new("Frame", "EventTimer", {
		AnchorPoint = v2(1, 0.5), Position = UDim2.new(1, -12, 1, -40), Size = o2(300, 0), AutomaticSize = Enum.AutomaticSize.Y, Parent = stack, -- on the line of the hotbar
		S = { Position = UDim2.new(1, -8, 1, -34) }, T = { Position = UDim2.new(1, -8, 1, -298) },
	}, {
		new("Frame", "Next", { Size = UDim2.new(1, 0, 0, 32), S = { Size = UDim2.new(1, 0, 0, 24) }, T = { Size = UDim2.new(1, 0, 0, 26) } }, {
			K.list("X", 6, "Right", "Center"),
			icon("Icon", "Weather_Blizzard", { Size = s2(1, 1), SizeConstraint = Enum.SizeConstraint.RelativeYY, LayoutOrder = 1 }),
			text("Label", '<font color="#6EC8FF">BLIZZARD</font> IN 8:59', 25, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, S = { TextSize = 18 }, T = { TextSize = 19 }, RichText = true, LayoutOrder = 2 }),
		}),
		new("Frame", "Live", { Size = UDim2.new(1, 0, 0, 56), S = { Size = UDim2.new(1, 0, 0, 38) }, T = { Size = UDim2.new(1, 0, 0, 42) }, Visible = false }, {
			icon("Icon", "Weather_Blizzard", { AnchorPoint = K.MID, Position = UDim2.new(1, -128, 0.5, 0), Size = o2(56, 56), S = { Position = UDim2.new(1, -92, 0.5, 0), Size = o2(38, 38) }, T = { Position = UDim2.new(1, -96, 0.5, 0), Size = o2(42, 42) } }),
			new("Frame", "Time", { AnchorPoint = v2(1, 0.5), Position = s2(1, 0.5), Size = o2(92, 32), S = { Size = o2(68, 28) }, T = { Size = o2(72, 30) }, BackgroundColor3 = K.WELL, BackgroundTransparency = 0.15, ZIndex = 2 }, { K.round(), K.border(2.5), text("Label", "2:59", 22, { Fit = true }) }),
			text("Title", "BLIZZARD", 25, { AnchorPoint = v2(1, 0.5), Position = UDim2.new(1, -162, 0.5, 0), Size = o2(196, 32), S = { Position = UDim2.new(1, -116, 0.5, 0), Size = o2(150, 28) }, T = { Position = UDim2.new(1, -122, 0.5, 0), Size = o2(160, 30) }, TextXAlignment = K.RIGHT, Fit = true }),
		}),
	})
	-- the tap on the event timer: RetentionController lays it over the text that shows
	new("TextButton", "EventInfo", { AnchorPoint = v2(1, 0.5), Position = UDim2.new(1, -12, 1, -24), Size = o2(230, 48), BackgroundTransparency = 1, Text = "", AutoButtonColor = false, ZIndex = 2, Parent = stack, S = { Size = o2(150, 56) }, T = { Size = o2(150, 56) } }, {
		new("Frame", "Badge", { AnchorPoint = v2(0, 0.5), Position = s2(0, 0.5), Size = o2(28, 28), S = { Size = o2(22, 22) }, T = { Size = o2(22, 22) }, BackgroundColor3 = rgb(52, 140, 255) }, { K.round(), K.border(2.5), text("Label", "?", 20, { Size = s2(1, 1), Fit = true }) }),
	})
end

-- The Starter Pack for new players, under Index (sideways and upright beside it). RetentionController.StarterButton runs it.
local function starterButton(stack)
	local holder = new("Frame", "Starter", { AnchorPoint = K.MID, Position = o2(60, 306), Size = o2(112, 112), S = { Position = o2(217, 39), Size = o2(78, 78) }, T = { Position = o2(227, 41), Size = o2(82, 82) }, Visible = false, Parent = stack }, {
		new("UIScale", "Pulse"),
		square("StarterBtn", "Starter", "StarterPack", "Purple", { o2(56, 56), o2(39, 39), o2(41, 41) }),
		K.tag("Time", "2d 23h", rgb(226, 46, 56), { AnchorPoint = K.MID, Position = s2(0.5, 0.02), Size = o2(0, 26), S = { Size = o2(0, 22) }, T = { Size = o2(0, 22) }, ZIndex = 3 }, 16),
	})
	local border = holder.StarterBtn.Border
	border.Color, border.Thickness = K.WHITE, 5
	rainbow(border, true, 0.75)
end

return function()
	local gui = K.gui("MainHUD", 10, nil, true)
	local root = K.root(gui)

	-- Top centre: the goal line, or the range block while training. Either rises into the top bar row where it fits.
	local top = new("Frame", "TopCenter", {
		AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 10), Size = o2(640, 0), AutomaticSize = Enum.AutomaticSize.Y, Parent = root,
		S = { Position = UDim2.new(0.5, 0, 0, -10), Size = o2(470, 0) }, T = { Position = UDim2.new(0.5, 0, 0, 4), Size = o2(470, 0) },
		Attr = { Dock = "Center", DockWidth = 244, DockWhen = "TrainingRangeBar" },
	}, { K.list("Y", 18, "Center") }) -- 18: the TAP TO CLAIM tag hangs 10 below the goal line
	local goal = new("TextButton", "GoalBanner", { Size = UDim2.new(1, 0, 0, 76), S = { Size = UDim2.new(1, 0, 0, 56) }, T = { Size = UDim2.new(1, 0, 0, 58) }, LayoutOrder = 1, Text = "", Active = false, Interactable = false, Visible = false, Parent = top }, {
		text("Title", "HUNT YOUR FIRST ANIMAL!", 42, { Size = UDim2.new(1, 0, 0, 50), S = { Size = UDim2.new(1, 0, 0, 30) }, T = { Size = UDim2.new(1, 0, 0, 32) }, Fit = true }),
	})
	goal:SetAttribute("Off", true) -- until the server says there is a goal
	new("Frame", "Progress", { AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 53), Size = o2(260, 10), S = { Position = UDim2.new(0.5, 0, 0, 33), Size = o2(180, 8) }, T = { Position = UDim2.new(0.5, 0, 0, 35), Size = o2(200, 8) }, BackgroundColor3 = K.WELL, Visible = false, Parent = goal }, {
		K.round(), K.border(2.5), new("Frame", "Fill", { Size = s2(0, 1), BackgroundColor3 = K.WHITE }, { K.round(), K.grad(rgb(255, 226, 104), rgb(255, 160, 32)) }),
	})
	new("Frame", "ClaimTag", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, 10), Size = o2(0, 42), S = { Size = o2(0, 32) }, T = { Size = o2(0, 32) }, AutomaticSize = Enum.AutomaticSize.X, BackgroundColor3 = rgb(66, 206, 40), Visible = false, Parent = goal }, {
		K.round(), K.border(2.5), K.pad(14, 0), K.list("X", 6, "Center", "Center"),
		text("Label", "CLAIM", 26, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 1, S = { TextSize = 19 }, T = { TextSize = 19 } }),
		icon("CashIcon", "Cash", { Size = o2(36, 36), LayoutOrder = 2, S = { Size = o2(28, 28) }, T = { Size = o2(28, 28) } }),
		text("Cash", "$250", 28, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 3, TextColor3 = rgb(255, 236, 90), S = { TextSize = 21 }, T = { TextSize = 21 } }),
		icon("ThrowIcon", "LuckyThrow", { Size = o2(36, 36), LayoutOrder = 4, S = { Size = o2(28, 28) }, T = { Size = o2(28, 28) } }),
		text("Throws", "x1", 28, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 5, TextColor3 = rgb(255, 236, 90), S = { TextSize = 21 }, T = { TextSize = 21 } }),
	})

	new("Frame", "TrainingRangeBar", { Size = UDim2.new(1, 0, 0, 112), S = { Size = UDim2.new(1, 0, 0, 74) }, T = { Size = UDim2.new(1, 0, 0, 84) }, LayoutOrder = 2, Visible = false, Parent = top }, {
		text("RangeText", 'RANGE: <font color="#FF6262">0</font>', 46, { AnchorPoint = K.UP, Position = s2(0.5, 0), Size = s2(1, 0.45), S = { Size = UDim2.new(0, 155, 0.45, 0) }, RichText = true, Fit = true }),
		text("NextText", 'NEXT: <font color="#7AF060">FOREST</font>', 27, { Position = s2(0, 0.45), Size = s2(1, 0.27), RichText = true, Fit = true }),
		K.bar("Progress", "0 / 500", rgb(255, 120, 110), rgb(226, 46, 56), { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -2), Size = UDim2.new(0, 375, 0.26, 0), S = { Size = UDim2.new(0, 236, 0.26, 0) }, T = { Size = UDim2.new(0, 300, 0.26, 0) } }, 20),
	})
	new("Frame", "ShinobiFrenzyBar", { Size = o2(300, 20), S = { Size = o2(220, 18) }, T = { Size = o2(260, 19) }, LayoutOrder = 3, Visible = false, Parent = top }, {
		K.bar("Progress", "FRENZY 0%", rgb(255, 196, 60), rgb(255, 84, 24), { Size = s2(1, 1) }, 16),
		icon("Icon", "Frenzy", { AnchorPoint = K.MID, Position = s2(0, 0.4), Size = o2(32, 32) }),
	})

	-- left and right buttons
	new("Frame", "LeftStack", { Position = UDim2.new(0, 8, 0.5, -235), Size = o2(112, 350), S = { Position = o2(8, 64), Size = o2(250, 80) }, T = { Position = UDim2.new(0, 8, 0.38, -26), Size = o2(260, 82) }, Parent = root }, {
		square("ShopBtn", "Shop", "Shop", "Dark", { o2(56, 56), o2(39, 39), o2(41, 41) }),
		square("IndexBtn", "Index", "Index", "Dark", { o2(56, 175), o2(124, 39), o2(130, 41) }),
	})
	starterButton(root.LeftStack)
	new("Frame", "RightStack", { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -8, 0.5, -235), Size = o2(112, 220), S = { Position = UDim2.new(1, -8, 0, 64), Size = o2(78, 150) }, T = { Position = UDim2.new(1, -8, 0.38, -26), Size = o2(82, 160) }, Parent = root }, {
		square("MyAnimalsBtn", nil, "MyAnimals", "Cyan", { o2(56, 56), o2(39, 39), o2(41, 41) }),
	})

	-- Lucky Throw: purple bar, price pill over its lower edge, small Details button. Phones move it up into the top bar row.
	local lucky = new("Frame", "LuckyThrowWidget", {
		AnchorPoint = v2(1, 0), Position = UDim2.new(1, -8, 0, 18), Size = o2(204, 120), Parent = root, Attr = { Dock = "Right" },
		S = { Position = UDim2.new(1, -8, 0, 4), Size = o2(148, 112) }, T = { Position = UDim2.new(1, -8, 0, 160), Size = o2(148, 112) },
	})
	local buy = slab("BuyButton", K.Icons.Roles.Purple, { x = 1, y = 6, size = o2(186, 44), phone = o2(144, 32) }, { Size = UDim2.new(1, 0, 0, 62), S = { Position = o2(0, 9), Size = UDim2.new(1, 0, 0, 56) }, T = { Size = UDim2.new(1, 0, 0, 56) }, Parent = lucky })
	text("Label", "LUCKY THROW", 21, { Position = o2(40, 0), Size = UDim2.new(1, -52, 1, 0), S = { Position = o2(33, 0), Size = UDim2.new(1, -37, 1, 0) }, T = { Position = o2(33, 0), Size = UDim2.new(1, -37, 1, 0) }, Fit = true, Parent = buy.Face })
	pricePill(13, { AnchorPoint = K.UP, Position = UDim2.new(0.56, 0, 0, 42), Size = o2(86, 28), S = { Position = UDim2.new(0.58, 0, 0, 33), Size = o2(68, 24) }, T = { Position = UDim2.new(0.58, 0, 0, 33), Size = o2(68, 24) }, ZIndex = 2, Parent = buy })
	-- The first single throws are cheaper (LuckyDeal): a rainbow price and how much is off, on the bar's top corner.
	rainbow(buy.Price.Coin, false, 0.5)
	rainbow(buy.Price.Label, false, 0.5)
	K.tag("Off", "80% OFF", rgb(226, 46, 56), { AnchorPoint = K.MID, Position = UDim2.new(1, -42, 0, 3), Size = o2(0, 23), S = { Position = UDim2.new(1, -42, 0, 4), Size = o2(0, 20) }, T = { Position = UDim2.new(1, -42, 0, 4), Size = o2(0, 20) }, Rotation = 5, Visible = false, ZIndex = 4, Parent = buy }, 16)
	local clover = new("Frame", "Clover", { AnchorPoint = K.MID, Position = o2(32, 26), Size = o2(62, 62), S = { Position = o2(20, 31), Size = o2(42, 42) }, T = { Position = o2(20, 22), Size = o2(42, 42) }, Parent = lucky }, {
		K.burst(1, 0.45, 12), icon("Icon", "LuckyThrow", { Size = s2(1, 1) }),
	})
	clover.Burst.Size = s2(1.55, 1.55)
	K.tag("Count", "x3", rgb(226, 46, 56), { AnchorPoint = K.MID, Position = s2(0.2, 0.95), Size = o2(0, 22), Visible = false, Parent = clover }, 15)
	local details = slab("DetailsButton", K.Icons.Roles.Blue, { x = 0.5, y = 0, size = o2(88, 26), phone = o2(68, 21) }, { AnchorPoint = K.UP, Position = UDim2.new(0.56, 0, 0, 69), Size = o2(110, 56), S = { Position = UDim2.new(0.58, 0, 0, 65), Size = o2(96, 56) }, T = { Position = UDim2.new(0.58, 0, 0, 56), Size = o2(96, 56) }, Parent = lucky })
	text("Label", "DETAILS", 18, { Fit = true, Parent = details.Face })

	-- Counters: plain text. On touch they sit just right of the resting thumbstick; sideways
	-- above the line of the hotbar, which reaches that far with every slot filled.
	local low = new("Frame", "BottomLeft", { AnchorPoint = v2(0, 1), Position = UDim2.new(0, 12, 1, -10), Size = o2(420, 168), S = { Position = UDim2.new(0, 8, 1, -98), Size = o2(230, 156) }, T = { Position = UDim2.new(0, 8, 1, -310), Size = o2(230, 156) }, Parent = root }, { K.list("Y", 4, "Left", "Bottom") })
	local range = counter("RangeCounter", "Range", "0", K.RED, 1, "TextButton", 56)
	range.Text = ""
	icon("Gear", "Settings", { Size = o2(34, 44), LayoutOrder = 4, S = { Size = o2(22, 30) }, T = { Size = o2(22, 31) }, Parent = range })
	range.Parent = low

	-- The boosts that run out by themselves, one picture each, only while they run (HUDController.Boosts). The name shows on
	-- hover or a tap. On phones the row hangs into the empty top of the Range button.
	local boosts = new("Frame", "Boosts", { Size = o2(400, 46), LayoutOrder = 0, ZIndex = 2, Visible = false, S = { Size = o2(230, 4) }, T = { Size = o2(230, 4) }, Parent = low }, { K.list("X", 14, "Left", "Top") })
	for i, item in { { "Luck", "LuckPotion", "Luck Boost" }, { "Party", "ServerLuck", "Server Luck" }, { "Range", "RangePotion", "Range Boost" }, { "Cash", "Cash", "Money Boost" } } do
		new("TextButton", item[1], { Text = "", LayoutOrder = i, Size = o2(0, 46), AutomaticSize = Enum.AutomaticSize.X, Visible = false, S = { Size = o2(0, 28) }, T = { Size = o2(0, 28) }, Parent = boosts }, {
			K.list("X", 4, "Left", "Center"),
			icon("Icon", item[2], { Size = o2(48, 48), LayoutOrder = 1, S = { Size = o2(30, 30) }, T = { Size = o2(30, 30) } }),
			text("Mult", "x2", 34, { Size = o2(0, 46), AutomaticSize = Enum.AutomaticSize.X, TextColor3 = K.GOLD, LayoutOrder = 2, S = { Size = o2(0, 28), TextSize = 21 }, T = { Size = o2(0, 28), TextSize = 21 } }),
			text("Time", "15:00", 28, { Size = o2(0, 46), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 3, S = { Size = o2(0, 28), TextSize = 18 }, T = { Size = o2(0, 28), TextSize = 18 } }),
			text("Title", item[3], 24, { Size = o2(0, 46), AutomaticSize = Enum.AutomaticSize.X, TextColor3 = K.GOLD, LayoutOrder = 4, Visible = false, S = { Size = o2(0, 28), TextSize = 17 }, T = { Size = o2(0, 28), TextSize = 17 } }),
		})
	end
	counter("CashCounter", "Cash", "$0", K.MONEY, 2, "Frame", 52).Parent = low
	for k, h in { S = 34, T = 35 } do
		low.CashCounter:SetAttribute("W_Size", UDim2.new(1, 0, 0, 52))
		low.CashCounter:SetAttribute(k .. "_Size", UDim2.new(1, 0, 0, h))
		low.CashCounter:AddTag("Responsive")
	end

	-- The boost for friends in the server; a tap opens Roblox's invite window. Above the hotbar's line on phones.
	new("Frame", "FriendBoost", { Size = o2(440, 48), LayoutOrder = 3, S = { Size = o2(230, 56) }, T = { Size = o2(230, 56) }, Parent = low }, {
		K.list("X", 6, "Left", "Center"),
		icon("Icon", "Friends", { Size = o2(46, 46), LayoutOrder = 1, S = { Size = o2(32, 32) }, T = { Size = o2(32, 32) } }),
		text("Title", "Friend Boost", 30, { Size = o2(0, 46), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 2, S = { Text = "Friends", Size = o2(0, 32), TextSize = 18 }, T = { Text = "Friends", Size = o2(0, 32), TextSize = 18 } }),
		text("Value", "+0%", 32, { Size = o2(0, 46), AutomaticSize = Enum.AutomaticSize.X, TextColor3 = K.MONEY, LayoutOrder = 3, S = { Size = o2(0, 32), TextSize = 20 }, T = { Size = o2(0, 32), TextSize = 20 } }),
		-- The only part that can be pressed; larger than it looks, for thumbs.
		new("TextButton", "Plus", { Text = "", Size = o2(48, 48), LayoutOrder = 4, S = { Size = o2(56, 56) }, T = { Size = o2(56, 56) } }, {
			new("Frame", "Face", { AnchorPoint = v2(0, 0.5), Position = s2(0, 0.5), Size = o2(38, 38), BackgroundColor3 = rgb(76, 200, 60), S = { Size = o2(34, 34) }, T = { Size = o2(34, 34) } }, {
				K.corner(9), K.border(3), -- two bars: the font's own + sits off centre
				new("Frame", "Across", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.58, 0.18), BackgroundColor3 = K.WHITE }, { K.round() }),
				new("Frame", "Down", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.18, 0.58), BackgroundColor3 = K.WHITE }, { K.round() }),
			}),
		}),
	})

	-- Opened by the gear beside Range (UIReferences/26).
	local widget = new("Frame", "RangeMinMaxWidget", {
		AnchorPoint = v2(0, 1), Position = UDim2.new(0, 122, 1, -186), Size = o2(350, 196), BackgroundColor3 = K.PANEL, Active = true, Visible = false, ZIndex = 5, Parent = root,
		S = { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -96) }, T = { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -156) },
	}, {
		K.corner(16), K.border(4), K.shine(0.06),
		icon("Icon", "Range", { Position = o2(12, 13), Size = o2(40, 40) }),
		text("Title", 'RANGE <font color="#FF6262">0</font>/0', 23, { Position = o2(58, 8), Size = UDim2.new(1, -126, 0, 50), RichText = true, Fit = true, TextXAlignment = K.LEFT }),
		text("MinLabel", "MIN", 17, { Position = o2(12, 64), Size = o2(42, 56) }),
		text("MaxLabel", "MAX", 17, { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -10, 0, 64), Size = o2(44, 56) }),
		text("Reaches", "Reaches: FARM", 20, { Position = o2(14, 130), Size = UDim2.new(1, -140, 0, 56), Fit = true, TextXAlignment = K.LEFT }),
		new("TextButton", "Slider", { Position = o2(76, 64), Size = UDim2.new(1, -154, 0, 56), Text = "" }, {
			new("Frame", "Track", { AnchorPoint = v2(0, 0.5), Position = s2(0, 0.5), Size = UDim2.new(1, 0, 0, 16), BackgroundColor3 = K.WELL }, {
				K.round(), K.border(3),
				new("Frame", "Fill", { Size = s2(1, 1), BackgroundColor3 = K.WHITE }, { K.round(), K.grad(rgb(255, 120, 110), rgb(226, 46, 56)) }),
			}),
			new("Frame", "Thumb", { AnchorPoint = K.MID, Position = s2(1, 0.5), Size = o2(32, 32), BackgroundColor3 = K.WHITE }, { K.round(), K.border(3) }),
		}),
	})
	K.button("CloseButton", "X", "Red", { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -6, 0, 6), Size = o2(56, 56), Parent = widget }, { size = 26, plain = true })
	K.button("MaxButton", "MAX", "Dark", { AnchorPoint = v2(1, 1), Position = UDim2.new(1, -10, 1, -8), Size = o2(110, 58), Parent = widget }, { size = 22 })

	-- Only while holding an animal (UIReferences/25).
	new("Frame", "AutoPlaceBar", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -8), Size = o2(240, 92), S = { Size = o2(190, 84), Position = UDim2.new(0.5, 0, 1, -4) }, T = { Size = o2(210, 86), Position = UDim2.new(0.5, 0, 1, -124) }, Visible = false, Parent = root }, {
		text("Hint", "Tap to place your animal", 21, { AnchorPoint = K.UP, Position = s2(0.5, 0), Size = UDim2.new(1.5, 0, 0, 26), TextColor3 = rgb(255, 178, 178), Fit = true }),
		K.button("AutoPlaceButton", "AUTO PLACE", "Green", { AnchorPoint = v2(0.5, 1), Position = s2(0.5, 1), Size = UDim2.new(1, 0, 0, 60), S = { Size = UDim2.new(1, 0, 0, 56) } }, { size = 29 }),
	})

	corner(root)

	new("Frame", "CurrencyPop", { AnchorPoint = K.MID, Size = o2(220, 44), Visible = false, Parent = K.templates(gui) }, {
		K.list("X", 6, "Center", "Center"),
		icon("Icon", "Cash", { Size = o2(36, 36), LayoutOrder = 1 }),
		text("Label", "+$250", 30, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, TextColor3 = K.MONEY, LayoutOrder = 2 }),
	})
	gui.Parent = game.StarterGui

	-- Two icons beside Roblox's own. The top bar has a fixed px height, so nothing here scales.
	local bar = K.gui("TopbarGui", 10, "TopbarSafeInsets", true)
	local row = new("Frame", "Row", { Size = s2(1, 1), Parent = bar }, { K.list("X", 0, "Left", "Center"), K.pad(2, 0) })
	for i, b in { { "GiftBtn", "Gift", 32 }, { "SettingsBtn", "Settings", 28 } } do
		local button = new("TextButton", b[1], { Size = o2(44, 44), Text = "", LayoutOrder = i, Parent = row }, {
			new("Frame", "Face", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = o2(40, 40), BackgroundColor3 = rgb(18, 18, 21), BackgroundTransparency = 0.25 }, {
				K.round(), icon("Icon", b[2], { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = o2(b[3], b[3]) }),
			}),
		})
		if i == 1 then
			new("Frame", "Badge", { AnchorPoint = K.MID, Position = o2(37, 8), Size = o2(19, 19), BackgroundColor3 = rgb(232, 48, 58), Visible = false, ZIndex = 3, Parent = button }, {
				K.round(), K.border(2, K.WHITE), text("Label", "!", 14, { Outline = 0 }),
			})
		end
	end
	bar.Parent = game.StarterGui
end
