--!nocheck
-- StarterGui.RobuxShopGui, AnimalIndexGui, PlaytimeAlert + Glow, AfkDojoGui + Backdrop, AdminMetricsGui
local K = require(script.Parent.Kit)
local new, text, icon = K.new, K.text, K.icon
local o2, s2, v2, rgb = UDim2.fromOffset, UDim2.fromScale, Vector2.new, Color3.fromRGB
local Rarity = K.Icons.Rarity
local M = {}

local GREEN = { rgb(126, 232, 92), rgb(44, 168, 52) }
local RAINBOW = ColorSequence.new({
	ColorSequenceKeypoint.new(0, rgb(255, 120, 120)), ColorSequenceKeypoint.new(0.25, rgb(255, 214, 82)), ColorSequenceKeypoint.new(0.5, rgb(122, 240, 96)),
	ColorSequenceKeypoint.new(0.75, rgb(110, 200, 255)), ColorSequenceKeypoint.new(1, rgb(220, 140, 255)),
})
local BADGES = { ["Good Value"] = rgb(42, 142, 238), ["Great Value"] = rgb(244, 140, 30), ["Most Value"] = K.WHITE }

---------------------------------------------------------------- Robux shop
-- A titled block of the shop. h = height of its cards; tall = the same upright, where cards wrap to two columns.
local function section(list, name, order, title, iconKey, h, tall)
	local function line(x, flip)
		return new("Frame", "Line", { AnchorPoint = v2(if flip then 1 else 0, 0.5), Position = UDim2.new(x, 0, 0.5, 0), Size = UDim2.new(0.5, -150, 0, 4), BackgroundColor3 = K.WHITE, T = { Size = UDim2.new(0.5, -165, 0, 4) } }, {
			new("UIGradient", "Gradient", { Transparency = NumberSequence.new(if flip then 0.4 else 1, if flip then 1 else 0.4) }),
		})
	end
	return new("Frame", name, { LayoutOrder = order, Size = UDim2.new(1, 0, 0, h + 48), T = { Size = UDim2.new(1, 0, 0, tall + 48) }, Parent = list }, {
		new("Frame", "Heading", { Size = UDim2.new(1, 0, 0, 42) }, {
			line(0, false), line(1, true),
			new("Frame", "Row", { Size = s2(1, 1) }, {
				K.list("X", 8, "Center", "Center"), icon("Icon", iconKey, { Size = o2(34, 34), LayoutOrder = 1 }),
				text("Title", title, 25, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 2 }),
			}),
		}),
		new("Frame", "Cards", { Position = o2(0, 46), Size = UDim2.new(1, 0, 1, -48) }),
	})
end

local function buttons(card, price, odds, at, width)
	local buy = { AnchorPoint = v2(1, 1), Position = at or UDim2.new(1, -8, 1, -8), Size = width or UDim2.new(1, if odds then -84 else -16, 0, 57), Parent = card }
	K.robux("BuyButton", price, buy, 24)
	if odds then
		K.button("OddsButton", "ODDS", "Dark", { AnchorPoint = v2(if width then 1 else 0, 1), Position = if width then UDim2.new(1, -16 - width.X.Offset, 1, -8) else UDim2.new(0, 8, 1, -8), Size = o2(62, 57), Parent = card }, { size = 18, plain = true })
	end
end

-- The words that sell: white to gold.
local function gold(label)
	new("UIGradient", "Gradient", { Rotation = 90, Color = ColorSequence.new(rgb(255, 250, 190), rgb(255, 186, 40)), Parent = label })
	return label
end

-- Upright card: badge or title on top, picture, one line, price.
local function pack(parent, key, order, colors, iconKey, line, price, o)
	local card = K.card(key, colors, { LayoutOrder = order, Attr = { ProductKey = key }, Parent = parent }, { area = 50000 })
	if o.badge then
		local tag = K.tag("Badge", string.upper(o.badge), BADGES[o.badge], { AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 8), Size = o2(0, 28), ZIndex = 3, Parent = card }, 16)
		if o.badge == "Most Value" then
			new("UIGradient", "Gradient", { Color = RAINBOW, Parent = tag })
		end
	elseif o.title then
		text("Title", o.title, 21, { Position = o2(6, 6), Size = UDim2.new(1, -12, 0, 30), ZIndex = 3, Fit = true, Parent = card })
	end
	new("Frame", "Art", { Position = o2(0, 38), Size = UDim2.new(1, 0, 1, -146), Parent = card }, {
		K.burst(330, 0.62, 10), icon("Icon", iconKey, { AnchorPoint = K.MID, Position = s2(0.5, 0.49), Size = s2(1, 1.2), ZIndex = 2 }),
	})
	new("Frame", "Amount", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -68), Size = UDim2.new(1, -12, 0, 38), ZIndex = 3, Parent = card }, { gold(text("Label", line, 28, { Size = s2(1, 1), Fit = true })) })
	buttons(card, price, o.odds)
	return card
end

-- Lying card: picture left, name and one sentence, price bottom right.
local function wide(parent, key, order, colors, iconKey, title, line, price, odds, at)
	at = at or { Size = s2(1, 1) }
	at.LayoutOrder, at.Attr, at.Parent = order, { ProductKey = key }, parent
	local card = K.card(key, colors, at, { area = 60000 })
	new("Frame", "Art", { Position = o2(2, 2), Size = UDim2.new(0, 158, 1, -4), Parent = card }, {
		K.burst(300, 0.62, 10), icon("Icon", iconKey, { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(1, 1), Rotation = -6, ZIndex = 2 }),
	})
	gold(text("Title", title, 34, { Position = o2(164, 6), Size = UDim2.new(1, -172, 0, 40), TextXAlignment = K.LEFT, Fit = true, Parent = card }))
	text("Text", line, 24, { Position = o2(164, 46), Size = UDim2.new(1, -172, 0, 54), TextXAlignment = K.LEFT, TextYAlignment = K.TOP, TextWrapped = true, Fit = true, Parent = card })
	buttons(card, price, odds, nil, o2(150, 57))
	return card
end

-- Boost card: a picture too big for the card, a name, and what it does in huge letters.
local function banner(parent, key, order, colors, iconKey, title, line, price)
	local card = K.card(key, colors, { LayoutOrder = order, Size = s2(1, 1), Attr = { ProductKey = key }, Parent = parent }, { area = 60000 })
	new("Frame", "Art", { Position = o2(-10, -14), Size = o2(200, 200), Parent = card }, {
		K.burst(400, 0.58, 12), icon("Icon", iconKey, { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(1, 1), Rotation = -8, ZIndex = 2 }),
	})
	text("Title", title, 30, { Position = o2(180, 8), Size = UDim2.new(1, -190, 0, 36), Fit = true, Parent = card })
	gold(text("Text", line, 48, { Position = o2(180, 44), Size = UDim2.new(1, -190, 0, 56), Fit = true, Parent = card }))
	buttons(card, price, true, nil, o2(150, 57))
end

local function grid(sec, columns, h, tallColumns)
	K.grid(UDim2.new(1 / columns, -10, 0, h), 10, { T = { CellSize = UDim2.new(1 / tallColumns, if tallColumns == 1 then 0 else -8, 0, h) } }).Parent = sec.Cards
	return sec.Cards
end

function M.RobuxShop()
	local gui = K.gui("RobuxShopGui", 20)
	K.dim(gui)
	local _, body, header = K.window(gui, "Main", "Shop", { theme = "Purple", w = 1000, h = 620, tall = v2(468, 800), icon = "Shop", reserve = 146 })
	K.button("GiftButton", "GIFT!", "Blue", { AnchorPoint = v2(1, 0.5), Position = UDim2.new(1, -72, 0.5, -2), Size = o2(138, 56), Parent = header }, { size = 24, icon = "Gift", iconSize = 34 })

	local bar = K.chip("GiftBar", { Position = o2(10, 8), Size = UDim2.new(1, -20, 0, 104), Visible = false, Parent = body }, {
		text("Title", "Who is this gift for?", 18, { Position = o2(12, 4), Size = UDim2.new(1, -24, 0, 26), TextXAlignment = K.LEFT, Fit = true }),
	}, 0)
	K.scroll("Players", "X", { Position = o2(6, 30), Size = UDim2.new(1, -12, 1, -34), Parent = bar }, K.list("X", 8), K.pad(4, 2, 4, 2))

	local list = K.scroll("List", "Y", { Position = o2(8, 6), Size = UDim2.new(1, -16, 1, -12), Parent = body }, K.list("Y", 14), K.pad(8, 6, 16, 14))

	-- The Starter Pack shows everything inside. Cash stands in for the Lucky Throws and the luck where random items may not be sold.
	local offer = section(list, "Offers", 1, "Starter Pack", "Gift", 226, 275)
	offer.Visible = false
	local starter = wide(offer.Cards, "StarterPack", 1, { rgb(255, 196, 84), rgb(236, 104, 40) }, "StarterPack", "STARTER PACK", "", 9, true)
	starter.Text:Destroy()
	starter.Art:Destroy()
	new("Frame", "Art", { Position = o2(4, 6), Size = UDim2.new(0, 118, 1, -78), T = { Size = o2(118, 82) }, Parent = starter }, {
		K.burst(190, 0.66, 10), icon("Icon", "StarterPack", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.96, 0.96), ZIndex = 2 }),
	})
	local items = new("Frame", "Items", { Position = o2(128, 44), Size = UDim2.new(1, -138, 0, 110), T = { Position = o2(8, 92), Size = UDim2.new(1, -16, 0, 110) }, Parent = starter }, {
		K.list("X", 8, "Center", "Center"),
	})
	items.List.HorizontalFlex = Enum.UIFlexAlignment.Fill
	for i, item in { { "Throws", "LuckyThrow3", "3 Lucky Throws" }, { "Luck", "LuckPotion", "2x Luck 15 min" }, { "Cash", "CashPack2", "$15K" }, { "Slots", "PlotSlots", "+2 Plot Slots" } } do
		K.chip(item[1], { Size = o2(100, 110), LayoutOrder = i, Visible = item[1] ~= "Cash", Parent = items }, {
			icon("Icon", item[2], { AnchorPoint = K.UP, Position = s2(0.5, 0.04), Size = s2(0.68, 0.68), SizeConstraint = Enum.SizeConstraint.RelativeYY }),
			text("Label", item[3], 18, { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -3), Size = UDim2.new(1, -8, 0, 26), Fit = true }),
		}, 0.35)
	end
	text("TimeLeft", "Ends in 23:59:59", 18, { AnchorPoint = v2(0, 1), Position = UDim2.new(0, 14, 1, -20), Size = UDim2.new(1, -256, 0, 30), T = { Position = o2(128, 72), Size = UDim2.new(1, -138, 0, 28) }, TextXAlignment = K.LEFT, Fit = true, Parent = starter })

	local lucky = grid(section(list, "LuckyThrows", 2, "Lucky Throws", "LuckyThrow", 262, 534), 4, 262, 2)
	pack(lucky, "LuckyThrow1", 1, GREEN, "LuckyThrow1", "+1 Lucky Throw", 13, { title = "Lucky Throw", odds = true })
	pack(lucky, "LuckyThrow3", 2, GREEN, "LuckyThrow3", "+3 Lucky Throws", 36, { badge = "Good Value", odds = true })
	pack(lucky, "LuckyThrow10", 3, GREEN, "LuckyThrow10", "+10 Lucky Throws", 108, { badge = "Great Value", odds = true })
	pack(lucky, "LuckyThrow25", 4, GREEN, "LuckyThrow25", "+25 Lucky Throws", 243, { badge = "Most Value", odds = true })

	local luck = grid(section(list, "Luck", 3, "Luck Boosts", "LuckPotion", 172, 354), 2, 172, 1)
	banner(luck, "Luck2", 1, GREEN, "LuckPotion", "LUCK BOOST", "x2 + 15 MIN", 49)
	banner(luck, "Luck3", 2, { rgb(190, 126, 255), rgb(112, 52, 220) }, "LuckPotion3", "LUCK BOOST", "x3 + 15 MIN", 99)

	-- The egg shows its whole outcome table; the numbers are written from ShopConfig, the table the server rolls.
	local exclusive = section(list, "Exclusive", 4, "Exclusive", "Egg_Shinobi", 336, 654).Cards
	local egg = K.card("ShinobiEgg", { rgb(58, 44, 128), rgb(20, 18, 62) }, { Size = UDim2.new(1, -230, 1, 0), T = { Size = UDim2.new(1, 0, 0, 380) }, Attr = { ProductKey = "ShinobiEgg" }, Parent = exclusive }, { area = 90000 })
	text("Title", "EXCLUSIVE SHINOBI EGG", 26, { Position = o2(12, 6), Size = UDim2.new(1, -24, 0, 34), Fit = true, Parent = egg })
	new("UIGradient", "Gradient", { Color = RAINBOW, Parent = egg.Title })
	text("Text", "Always BETTER than your best animal!", 18, { Position = o2(12, 40), Size = UDim2.new(1, -24, 0, 24), Fit = true, Parent = egg })
	new("Frame", "Art", { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -4, 0, 66), Size = UDim2.new(0, 170, 1, -138), T = { Size = UDim2.new(0, 116, 1, -138) }, Parent = egg }, {
		K.burst(230, 0.55, 12, rgb(168, 140, 255)), icon("Icon", "Egg_Shinobi", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.96, 0.96), ZIndex = 2 }),
	})
	local outcomes = new("Frame", "Outcomes", { Position = o2(10, 70), Size = UDim2.new(1, -190, 1, -144), T = { Size = UDim2.new(1, -134, 1, -144) }, Parent = egg }, { K.grid(UDim2.new(1 / 3, -6, 0.5, -4), 8, { T = { CellSize = UDim2.new(0.5, -4, 1 / 3, -6) } }) })
	for i = 1, 6 do
		K.chip("Outcome" .. i, { LayoutOrder = i, Parent = outcomes }, {
			icon("Icon", "Egg_Shinobi", { AnchorPoint = v2(0, 0.5), Position = s2(0.03, 0.5), Size = s2(0.46, 0.94), T = { AnchorPoint = v2(0.5, 0), Position = s2(0.5, 0.02), Size = s2(1, 0.64) } }),
			text("Mult", "x1.1", 20, { Position = s2(0.49, 0.08), Size = s2(0.49, 0.44), T = { Position = s2(0.02, 0.65), Size = s2(0.48, 0.33) }, Fit = true, TextColor3 = K.MONEY }),
			text("Chance", "40%", 19, { Position = s2(0.49, 0.48), Size = s2(0.49, 0.44), T = { Position = s2(0.5, 0.65), Size = s2(0.48, 0.33) }, Fit = true }),
		}, 0.3)
	end
	buttons(egg, 79, true, UDim2.new(1, -8, 1, -8), o2(170, 57))
	new("Frame", "Holder", { AnchorPoint = v2(1, 0), Position = s2(1, 0), Size = UDim2.new(0, 220, 1, 0), T = { AnchorPoint = v2(0, 1), Position = s2(0, 1), Size = UDim2.new(1, 0, 0, 262) }, Parent = exclusive })
	pack(exclusive.Holder, "Kunai_16_CelestialAngelic", 1, Rarity.Exclusive, "Kunai_16_CelestialAngelic", "Always Gives +2 Sizes", 999, { title = "Celestial Kunai", odds = true }).Size = s2(1, 1)

	local dice = grid(section(list, "Dice", 5, "Dice Upgrades", "Die_Gold", 262, 534), 3, 262, 2)
	pack(dice, "DiceRainbow", 1, { rgb(255, 150, 214), rgb(204, 60, 170) }, "Die_Rainbow", "Rolls 11-20", 69, { title = "Rainbow Dice", odds = true })
	pack(dice, "DiceVoid", 2, { rgb(140, 92, 240), rgb(62, 26, 140) }, "Die_Void", "Rolls 21-30", 299, { title = "Void Dice", odds = true })
	pack(dice, "DiceGlitch", 3, { rgb(92, 232, 236), rgb(22, 120, 168) }, "Die_Glitch", "Rolls 31-40", 499, { title = "Glitch Dice", odds = true })

	local passes = section(list, "Passes", 6, "Passes", "Crown", 354, 536).Cards
	local function pass(y, tallY, x, width)
		return { Position = UDim2.new(x, 0, 0, y), Size = UDim2.new(width, -10, 0, 172), T = { Position = o2(0, tallY), Size = UDim2.new(1, 0, 0, 172) } }
	end
	wide(passes, "x2Money", 1, { rgb(112, 196, 255), rgb(36, 118, 222) }, "MoneyX2", "x2 Money", "Double money from every animal!", 149, false, pass(0, 0, 0, 0.5))
	wide(passes, "x2Range", 2, { rgb(190, 126, 255), rgb(112, 52, 220) }, "RangeX2", "x2 Range", "Double range from every training session!", 149, false, pass(0, 182, 0.5, 0.5))
	wide(passes, "VIP", 3, { rgb(255, 214, 92), rgb(238, 140, 30) }, "VIP", "VIP", "x2 AFK Dojo rewards and 12 hours of offline earnings!", 249, false, pass(182, 364, 0, 1))

	local money = grid(section(list, "Money", 8, "Money", "Cash", 262, 534), 4, 262, 2)
	local range = grid(section(list, "Range", 9, "Range", "Range", 262, 534), 3, 262, 2)
	local RED = { rgb(255, 138, 120), rgb(214, 48, 62) }
	pack(money, "Cash1", 1, GREEN, "CashPack1", "$2.5K", 22, { title = "Cash Stack" })
	pack(money, "Cash2", 2, GREEN, "CashPack2", "$12.5K", 54, { badge = "Good Value" })
	pack(money, "Cash3", 3, GREEN, "CashPack3", "$25K", 72, { badge = "Great Value" })
	pack(money, "Cash4", 4, GREEN, "CashPack4", "$75K", 180, { badge = "Most Value" })
	pack(range, "Range1", 1, RED, "RangePack1", "+9K Range", 36, { title = "Range Pack" })
	pack(range, "Range2", 2, RED, "RangePack2", "+30K Range", 90, { badge = "Good Value" })
	pack(range, "Range3", 3, RED, "RangePack3", "+60K Range", 162, { badge = "Most Value" })

	banner(section(list, "ServerLuck", 7, "Server Luck", "ServerLuck", 172, 172).Cards, "ServerLuck", 1, { rgb(140, 236, 84), rgb(30, 146, 62) }, "ServerLuck", "SERVER LUCK FOR EVERYONE", "x2 + 15 MIN", 99)

	local codes = section(list, "Codes", 10, "Codes", "Codes", 66, 66).Cards
	K.chip("Box", { Size = UDim2.new(1, -170, 0, 60), Parent = codes }, {
		new("TextBox", "Input", { Position = o2(14, 0), Size = UDim2.new(1, -28, 1, 0), FontFace = K.FONT, TextSize = 22, Text = "", PlaceholderText = "Enter a code", PlaceholderColor3 = K.MUTED, TextColor3 = K.WHITE, TextXAlignment = K.LEFT, ClearTextOnFocus = false, ClipsDescendants = true }),
	}, 0)
	K.button("RedeemButton", "REDEEM", "Green", { AnchorPoint = v2(1, 0), Position = s2(1, 0), Size = o2(158, 60), Parent = codes }, { size = 24 })

	K.button("GiftPlayer", "Player", "Grey", { Size = o2(170, 57), Visible = false, Parent = K.templates(gui) }, { size = 18, plain = true })
	gui.Parent = game.StarterGui
	return gui
end

---------------------------------------------------------------- Index
function M.Index()
	local gui = K.gui("AnimalIndexGui", 20)
	K.dim(gui)
	local _, body = K.window(gui, "Main", "Animal Index", { theme = "Blue", w = 1000, h = 610, tall = v2(468, 800), icon = "Index" })
	local X = Enum.ScrollingDirection.X
	local tabs = K.scroll("Tabs", "Y", {
		Position = o2(8, 8), Size = UDim2.new(0, 200, 1, -70),
		T = { Position = o2(8, 6), Size = UDim2.new(1, -16, 0, 74), ScrollingDirection = X, AutomaticCanvasSize = Enum.AutomaticSize.X }, Parent = body,
	}, K.list("Y", 7, nil, nil, { T = { FillDirection = Enum.FillDirection.Horizontal } }), K.pad(4, 4, 12, 6))
	tabs.ScrollBarThickness = 6
	K.bar("Progress", "0/8 found", rgb(134, 244, 96), rgb(56, 208, 40), { Position = o2(222, 14), Size = UDim2.new(1, -492, 0, 32), T = { Position = o2(14, 88), Size = UDim2.new(1, -28, 0, 30) }, Parent = body }, 18)
	new("Frame", "Grid", { Position = o2(218, 56), Size = UDim2.new(1, -484, 1, -118), T = { Position = o2(10, 126), Size = UDim2.new(1, -20, 1, -404) }, Parent = body }, { K.grid(UDim2.new(0.25, -6, 0.5, -4), 8) })

	local detail = new("Frame", "Detail", { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -10, 0, 12), Size = UDim2.new(0, 246, 1, -74), T = { AnchorPoint = v2(0, 1), Position = UDim2.new(0, 10, 1, -60), Size = UDim2.new(1, -20, 0, 210) }, Parent = body })
	K.chip("Animal", { Size = UDim2.new(1, 0, 1, -146), T = { Size = UDim2.new(1, 0, 0, 92) }, Parent = detail }, {
		new("Frame", "Portrait", {
			AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 12), Size = UDim2.new(1, -24, 1, -106), BackgroundColor3 = K.WHITE, ClipsDescendants = true,
			S = { AnchorPoint = v2(0, 0.5), Position = UDim2.new(0, 8, 0.5, 0), Size = o2(70, 70) }, T = { AnchorPoint = v2(0, 0.5), Position = UDim2.new(0, 8, 0.5, 0), Size = o2(76, 76) },
		}, { K.corner(12), K.border(3), K.grad(Rarity.Common.Top, Rarity.Common.Bottom), icon("Icon", "Animal_Farm_Chick", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.86, 0.86), ZIndex = 2 }) }),
		text("Title", "Chick", 23, { Position = UDim2.new(0, 8, 1, -88), Size = UDim2.new(1, -16, 0, 30), Fit = true, S = { Position = UDim2.new(0, 84, 0.5, -36), Size = UDim2.new(1, -90, 0, 26) }, T = { Position = o2(96, 8), Size = UDim2.new(1, -106, 0, 28) } }),
		text("Rarity", "Common", 18, { Position = UDim2.new(0, 8, 1, -58), Size = UDim2.new(1, -16, 0, 22), Fit = true, S = { Position = UDim2.new(0, 84, 0.5, -9), Size = UDim2.new(1, -90, 0, 20) }, T = { Position = o2(96, 36), Size = UDim2.new(1, -106, 0, 22) } }),
		text("Income", "$3/s", 19, { Position = UDim2.new(0, 8, 1, -34), Size = UDim2.new(1, -16, 0, 24), Fit = true, TextColor3 = K.MONEY, S = { Position = UDim2.new(0, 84, 0.5, 12), Size = UDim2.new(1, -90, 0, 22) }, T = { Position = o2(96, 59), Size = UDim2.new(1, -106, 0, 24) } }),
	}, 0)
	local trail = K.card("Trail", { rgb(255, 214, 92), rgb(232, 138, 34) }, { AnchorPoint = v2(0, 1), Position = s2(0, 1), Size = UDim2.new(1, 0, 0, 138), T = { Size = UDim2.new(1, 0, 0, 110) }, Parent = detail }, { area = 26000 })
	icon("Icon", "Trail_Hay", { Position = o2(8, 10), Size = o2(52, 52), T = { Position = o2(12, 25), Size = o2(60, 60) }, Parent = trail })
	text("Title", "Hay Trail", 21, { Position = o2(66, 8), Size = UDim2.new(1, -74, 0, 28), TextXAlignment = K.LEFT, Fit = true, T = { Position = o2(84, 24), Size = UDim2.new(1, -262, 0, 30) }, Parent = trail })
	text("Bonus", "+2% Money", 18, { Position = o2(66, 37), Size = UDim2.new(1, -74, 0, 24), TextXAlignment = K.LEFT, Fit = true, T = { Position = o2(84, 56), Size = UDim2.new(1, -262, 0, 26) }, Parent = trail })
	K.button("TrailButton", "FIND ALL 8", "Grey", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -8), Size = UDim2.new(1, -16, 0, 57), T = { AnchorPoint = v2(1, 0.5), Position = UDim2.new(1, -10, 0.5, 0), Size = o2(158, 60) }, Parent = trail }, { size = 21 })

	K.chip("Total", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -9), Size = UDim2.new(1, -20, 0, 42), Parent = body }, {
		text("Label", "Unlocked: 0/104", 19, { Position = o2(10, 0), Size = UDim2.new(1, -20, 1, 0), RichText = true, Fit = true }),
	}, 0)

	local t = K.templates(gui)
	local tab = K.button("Tab", "", "Grey", { Size = UDim2.new(1, 0, 0, 58), T = { Size = o2(184, 57) }, Visible = false, Parent = t }, { plain = true })
	icon("Icon", "Biome_Farm", { AnchorPoint = v2(0, 0.5), Position = UDim2.new(0, 6, 0.5, 0), Size = o2(38, 38), Parent = tab.Face })
	text("Title", "Farm", 18, { Position = o2(48, 2), Size = UDim2.new(1, -54, 0.5, 0), TextXAlignment = K.LEFT, Fit = true, Parent = tab.Face })
	text("Percent", "0%", 16, { Position = UDim2.new(0, 48, 0.5, 0), Size = UDim2.new(1, -54, 0.5, -4), TextXAlignment = K.LEFT, Fit = true, Parent = tab.Face })
	local cell = K.card("AnimalCell", Rarity.Common, { Class = "TextButton", Text = "", AutoButtonColor = false, Visible = false, Parent = t }, { area = 12000, corner = 12 })
	icon("Icon", "Animal_Farm_Chick", { AnchorPoint = K.UP, Position = s2(0.5, 0.04), Size = UDim2.new(0.86, 0, 0.94, -28), Parent = cell })
	text("Title", "Chick", 16, { AnchorPoint = v2(0, 1), Position = UDim2.new(0, 4, 1, -3), Size = UDim2.new(1, -8, 0, 34), TextYAlignment = Enum.TextYAlignment.Bottom, Fit = true, Parent = cell }).Limit.MinTextSize = 9 -- names of three words; the panel beside shows them large
	gui.Parent = game.StarterGui
	return gui
end

---------------------------------------------------------------- Esc pop-up (names and sizes of the fwjelaa-escape-menu-popup build)
function M.PlaytimeAlert()
	local gui = K.gui("PlaytimeAlert", 70)
	K.dim(gui)
	local main = new("Frame", "Main", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = o2(1000, 480), BackgroundColor3 = K.PANEL, Parent = gui }, { K.corner(18), K.border(4), new("UIScale", "DeviceScale") })
	new("Frame", "Header", { Size = o2(1000, 96), BackgroundColor3 = K.WHITE, ClipsDescendants = true, Parent = main }, {
		new("UICorner", "Corner", { TopLeftRadius = UDim.new(0, 18), TopRightRadius = UDim.new(0, 18), BottomLeftRadius = UDim.new(0, 0), BottomRightRadius = UDim.new(0, 0) }),
		K.grad(K.Theme.Green[1], K.Theme.Green[2]), K.studs(96000, 0.86), K.shine(0.26),
		new("Frame", "Line", { Position = o2(0, 92), Size = o2(1000, 4), BackgroundColor3 = K.INK }),
		icon("Icon", "Calendar", { Position = o2(18, 7), Size = o2(80, 80) }),
		text("Title", "SEE YOU TOMORROW!", 49, { Position = o2(112, 0), Size = o2(770, 92), TextXAlignment = K.LEFT }),
	})
	new("Frame", "Art", { Position = o2(40, 120), Size = o2(250, 250), BackgroundColor3 = K.WELL, Parent = main }, {
		K.corner(28), K.border(4, K.GOLD), K.burst(236, 0.72, 10),
		icon("Icon", "Cash", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.8, 0.8), ZIndex = 2 }),
	})
	new("UIScale", "Bob", { Parent = main.Art.Icon })
	local function line(name, words, size, y, h, color, w)
		text(name, words, size, { Position = o2(320, y), Size = o2(w or 640, h), TextXAlignment = K.LEFT, TextWrapped = true, RichText = true, TextColor3 = color, Parent = main })
	end
	-- Upright phones show this at about a third of its size, so the buttons are drawn extra large.
	line("Headline", "COME BACK TO COLLECT", 52, 104, 60, K.GOLD)
	line("Sub", "Your animals will earn you", 34, 164, 46)
	line("Countdown", "$1M", 60, 208, 64, K.MONEY)
	line("Note", "in 8 hours away. Tomorrow, Day 2 reward: 100 Forge Shards", 23, 272, 74, K.MUTED)
	K.button("ActionButton", "OKAY, I'LL COME BACK TOMORROW", "Green", { Position = o2(320, 344), Size = o2(640, 128), Parent = main }, { size = 36 })
	K.button("CloseButton", "X", "Red", { AnchorPoint = K.MID, Position = UDim2.new(1, -44, 0, 40), Size = o2(128, 128), Parent = main }, { size = 58, plain = true })
	for _, b in { main.ActionButton, main.CloseButton } do
		new("UIScale", "Press", { Parent = b })
		b.Face.Label.TextScaled = false -- its controller keeps every label at a readable size itself
		b.Face.Label.Limit:Destroy()
	end
	gui.Parent = game.StarterGui

	local glow = K.gui("PlaytimeAlertGlow", 69, "None")
	glow.SafeAreaCompatibility = Enum.SafeAreaCompatibility.FullscreenExtension
	local n = NumberSequenceKeypoint.new
	for _, e in { { "Left", s2(0, 0), s2(0.18, 1), 0 }, { "Right", s2(0.82, 0), s2(0.18, 1), 180 }, { "Top", s2(0, 0), s2(1, 0.22), 90 }, { "Bottom", s2(0, 0.78), s2(1, 0.22), 270 } } do
		local f = new("Frame", e[1], { Position = e[2], Size = e[3], BackgroundColor3 = rgb(255, 24, 36), Parent = glow }, {
			new("UIGradient", "Gradient", { Rotation = e[4], Transparency = NumberSequence.new({ n(0, 0.15), n(0.35, 0.78), n(1, 1) }) }),
		})
		f.BackgroundTransparency = 1 -- its controller pulses this
	end
	glow.Parent = game.StarterGui
	return gui
end

---------------------------------------------------------------- AFK Dojo
function M.AfkDojo()
	local back = K.gui("AfkDojoBackdrop", 50, "None")
	back.SafeAreaCompatibility = Enum.SafeAreaCompatibility.FullscreenExtension
	new("Frame", "Sky", { Size = s2(1, 1), BackgroundColor3 = K.WHITE, Active = true, Parent = back }, { K.grad(rgb(70, 40, 128), rgb(16, 14, 40)), K.burst(1800, 0.93, 14, rgb(190, 150, 255)) })
	back.Parent = game.StarterGui

	local gui = K.gui("AfkDojoGui", 51)
	local root = K.root(gui)
	new("Frame", "Art", { AnchorPoint = K.MID, Position = s2(0.26, 0.5), Size = o2(320, 320), S = { Size = o2(270, 270) }, T = { Position = UDim2.new(0.5, 0, 0, 132), Size = o2(220, 220) }, Parent = root }, {
		K.burst(420, 0.45, 12, K.GOLD), icon("Icon", "AfkDojo", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.8, 0.8), ZIndex = 2 }),
	})
	-- One column, laid out around the middle of the screen; upright it sits under the art.
	local function at(y, w, h)
		return { AnchorPoint = K.UP, Position = UDim2.new(0.72, 0, 0.5, y), Size = o2(w, h), T = { Position = UDim2.new(0.5, 0, 0.5, y + 60) }, Parent = root }
	end
	local function line(name, words, size, y, h, color)
		local p = at(y, 420, h)
		p.TextColor3, p.Fit = color, true
		return text(name, words, size, p)
	end
	line("Title", "AFK DOJO", 40, -208, 46, K.GOLD)
	line("PayoutLabel", "+$250 every 36 seconds", 21, -160, 28)
	local balance = K.chip("Balance", at(-124, 400, 66), { icon("Icon", "Cash", { AnchorPoint = v2(0, 0.5), Position = UDim2.new(0, 14, 0.5, 0), Size = o2(48, 48) }) }, 0.1)
	text("Value", "$0", 34, { Position = o2(72, 0), Size = UDim2.new(1, -88, 1, 0), TextXAlignment = K.LEFT, TextColor3 = K.MONEY, Fit = true, Parent = balance })
	line("EarnedLabel", "Earned this session: $0", 19, -50, 26, K.MUTED)
	K.bar("NextBar", "Next +$250 in 0:36", rgb(255, 222, 106), rgb(244, 162, 30), at(-16, 400, 36), 18)
	local vip = K.button("VipButton", "VIP: 2x rewards", "Gold", at(34, 400, 68), { size = 22, icon = "VIP", iconSize = 44 })
	icon("Coin", "Robux", { Size = o2(22, 22), LayoutOrder = 3, Parent = vip.Face.Row })
	text("Price", "249", 24, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 4, Parent = vip.Face.Row })
	K.button("BackButton", "BACK TO THE GAME", "Green", at(116, 400, 72), { size = 28 })
	gui.Parent = game.StarterGui
	return gui
end

---------------------------------------------------------------- Owner metrics (names and text sizes of the fwjelaa-metrics build)
function M.Metrics()
	local gui = K.gui("AdminMetricsGui", 45)
	K.dim(gui)
	local _, body = K.window(gui, "Main", "Metrics", { theme = "Cyan", w = 730, h = 640, tall = v2(484, 800), icon = "Stats" })
	local list = K.scroll("MetricsList", "Y", { Position = o2(6, 6), Size = UDim2.new(1, -12, 1, -12), Parent = body }, K.list("Y", 6), K.pad(12, 8, 14, 14))
	local bar = new("Frame", "RangeBar", { Size = UDim2.new(1, 0, 0, 62), Parent = list }, { K.list("X", 8, nil, "Center") })
	for i, b in { { "TodayButton", "TODAY" }, { "YesterdayButton", "YESTERDAY" }, { "WeekButton", "7 DAYS" }, { "MonthButton", "30 DAYS" } } do
		K.button(b[1], b[2], "Grey", { LayoutOrder = i, Size = UDim2.new(0.25, -6, 0, 57), Parent = bar }, { size = 19, plain = true })
	end
	text("Live", "Loading...", 20, { LayoutOrder = 1, Size = s2(1, 0), AutomaticSize = Enum.AutomaticSize.Y, TextWrapped = true, RichText = true, TextXAlignment = K.LEFT, TextColor3 = K.MUTED, Parent = list })

	local t = K.templates(gui)
	local CENTER = Enum.TextXAlignment.Center
	local BLUE = rgb(215, 222, 245)
	new("Frame", "Section", { Size = UDim2.new(1, 0, 0, 38), Visible = false, Parent = t }, { text("Label", "SECTION", 26, { Position = o2(4, 0), Size = UDim2.new(1, -8, 1, 0), TextXAlignment = K.LEFT, TextColor3 = K.GOLD }) })
	new("Frame", "KpiGrid", { Size = s2(1, 0), AutomaticSize = Enum.AutomaticSize.Y, Visible = false, Parent = t }, { K.grid(UDim2.new(1 / 3, -8, 0, 214), 8, { T = { CellSize = UDim2.new(0.5, -8, 0, 214) } }) })
	local card = K.chip("KpiCard", { Size = o2(212, 214), BackgroundColor3 = K.CARD, Visible = false, Parent = t }, {
		text("Label", "Label", 19, { Position = o2(10, 6), Size = UDim2.new(1, -20, 0, 44), TextWrapped = true, TextXAlignment = K.LEFT, TextYAlignment = K.TOP }),
		text("Value", "0", 40, { Position = o2(10, 50), Size = UDim2.new(1, -20, 0, 42), TextXAlignment = K.LEFT, TextColor3 = K.GOLD }),
		text("Delta", "+0%", 18, { Position = o2(10, 94), Size = UDim2.new(0.5, -10, 0, 22), TextXAlignment = K.LEFT, TextColor3 = K.MONEY }),
		text("Prev", "0", 17, { Position = UDim2.new(0.5, 0, 0, 94), Size = UDim2.new(0.5, -10, 0, 22), TextXAlignment = K.RIGHT, TextColor3 = K.MUTED }),
		text("Note", "", 16, { Position = o2(10, 116), Size = UDim2.new(1, -20, 0, 20), TextXAlignment = K.LEFT, TextColor3 = K.MUTED }),
	}, 0)
	local function tick(name, x)
		return new("Frame", name, { AnchorPoint = K.MID, Position = s2(x, 0.5), Size = UDim2.new(0, 2, 1, 6), BackgroundColor3 = K.WHITE, ZIndex = 2 })
	end
	local function mark(name, x)
		return text(name, name, 17, { AnchorPoint = K.UP, Position = UDim2.new(x, 0, 0, 36), Size = o2(70, 38), TextColor3 = BLUE, TextXAlignment = CENTER, TextWrapped = true })
	end
	new("Frame", "Bench", { Position = o2(10, 136), Size = UDim2.new(1, -20, 0, 76), Visible = false, Parent = card }, {
		text("MarkLabel", "", 17, { AnchorPoint = K.UP, Size = o2(60, 18), TextXAlignment = CENTER }),
		new("Frame", "Track", { Position = o2(0, 20), Size = UDim2.new(1, 0, 0, 12), BackgroundColor3 = K.WELL }, {
			K.round(), K.border(1.5, rgb(110, 120, 170)),
			new("Frame", "Fill", { Size = s2(0.5, 1), BackgroundColor3 = rgb(70, 200, 90) }, { K.round() }),
			tick("Tick50", 0.5), tick("Tick90", 0.9),
			new("Frame", "Knob", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = o2(18, 18), BackgroundColor3 = K.WHITE, ZIndex = 3 }, { K.round(), K.border(2) }),
		}),
		mark("P50", 0.5), mark("P90", 0.9),
	})
	local row = K.chip("CohortRow", { Size = UDim2.new(1, 0, 0, 38), BackgroundColor3 = K.CARD, Visible = false, Parent = t }, {}, 0.3)
	for name, c in { Date = { 0, 0.28, 10, K.LEFT, K.WHITE }, New = { 0.28, 0.18, 0, CENTER, K.GOLD }, D1 = { 0.46, 0.18, 0, CENTER, K.GOLD }, D7 = { 0.64, 0.18, 0, CENTER, K.GOLD }, D30 = { 0.82, 0.18, 0, CENTER, K.GOLD } } do
		text(name, name, 20, { Position = UDim2.new(c[1], c[3], 0, 4), Size = UDim2.new(c[2], -8, 1, -8), TextXAlignment = c[4], TextColor3 = c[5], Parent = row })
	end
	gui.Parent = game.StarterGui
	return gui
end

return M
