--!nocheck
-- StarterGui.KunaiShopGui (with the odds modal every shop shares), SellAnimalsGui, MyAnimalsDrawer
local K = require(script.Parent.Kit)
local new, text, icon = K.new, K.text, K.icon
local o2, s2, v2, rgb = UDim2.fromOffset, UDim2.fromScale, Vector2.new, Color3.fromRGB
local Rarity = K.Icons.Rarity

local M = {}

local function kunaiCard(name, rarity, exclusive)
	local card = K.card(name, Rarity[rarity], { Size = UDim2.new(0, 218, 1, 0), Visible = false }, { area = 90000, corner = 16, border = 4 })
	text("Title", if exclusive then "Celestial Kunai" else "Iron Shinobi", 23, { Position = o2(8, 8), Size = UDim2.new(1, -16, 0, 28), Fit = true, TextColor3 = if exclusive then K.GOLD else K.WHITE, Parent = card })
	text("Rarity", rarity, 18, { Position = o2(8, 35), Size = UDim2.new(1, -16, 0, 22), TextColor3 = if exclusive then Rarity.Exclusive.Text else K.WHITE, Parent = card })
	new("Frame", "Art", { Position = o2(0, 58), Size = UDim2.new(1, 0, 1, -172), Parent = card }, {
		K.burst(300, if exclusive then 0.25 else 0.6, 12, if exclusive then rgb(255, 196, 74) else nil),
		icon("Icon", if exclusive then "Kunai_16_CelestialAngelic" else "Kunai_03_IronShinobi", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.94, 0.94), ZIndex = 2 }),
	})
	K.chip("DiceBar", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -74), Size = UDim2.new(1, -16, 0, 36), Parent = card }, if exclusive
		then { text("Perk", 'Always Gives <font color="#FFD652">+2 Sizes</font>', 18, { Position = o2(6, 0), Size = UDim2.new(1, -12, 1, 0), RichText = true, Fit = true }) }
		else { K.list("X", 3, "Center", "Center") }, 0.35)
	local at = { AnchorPoint = v2(1, 1), Position = UDim2.new(1, -8, 1, -8), Size = UDim2.new(1, -16, 0, 60), Parent = card }
	if exclusive then
		at.Size = UDim2.new(1, -86, 0, 60)
		K.robux("BuyButton", 999, at, 26)
		K.button("OddsButton", "ODDS", "Dark", { AnchorPoint = v2(0, 1), Position = UDim2.new(0, 8, 1, -8), Size = o2(64, 60), Parent = card }, { size = 19, plain = true })
	else
		K.button("BuyButton", "$1,000", "Red", at, { size = 27 })
	end
	return card
end

function M.KunaiShop()
	local gui = K.gui("KunaiShopGui", 21)
	K.dim(gui)
	local _, body = K.window(gui, "Main", "Kunai Shop", { theme = "Green", w = 980, h = 560, tall = v2(468, 600) })
	K.scroll("Cards", "X", { Position = o2(10, 8), Size = UDim2.new(1, -20, 1, -14), Parent = body }, K.list("X", 12), K.pad(4, 6, 4, 14))

	local odds, inner = K.window(gui, "KunaiOddsModal", "Celestial Kunai Odds", { theme = "Gold", w = 600, h = 600, tall = v2(468, 700) })
	odds.Visible, odds.ZIndex = false, 5
	local list = K.scroll("List", "Y", { Position = o2(8, 4), Size = UDim2.new(1, -16, 1, -80), Parent = inner }, K.list("Y", 7, "Center"), K.pad(8, 8, 14, 8))
	local auto = Enum.AutomaticSize.Y
	text("Lead", "Every throw is 2 sizes bigger (up to COLOSSAL).", 20, { LayoutOrder = 1, Size = s2(1, 0), AutomaticSize = auto, TextWrapped = true, Parent = list })
	text("Sub", "It uses the dice of the best kunai you own. Mutation chances stay the same.", 16, { LayoutOrder = 2, Size = s2(1, 0), AutomaticSize = auto, TextWrapped = true, TextColor3 = K.MUTED, Parent = list })
	K.chip("DiceBox", { LayoutOrder = 3, Size = UDim2.new(1, 0, 0, 76), Parent = list }, {
		text("Title", "Dice it rolls for you", 18, { Position = o2(12, 6), Size = UDim2.new(1, -24, 0, 22), TextXAlignment = K.LEFT, TextColor3 = K.GOLD }),
		new("Frame", "Dice", { Position = o2(12, 32), Size = UDim2.new(1, -24, 0, 36) }, { K.list("X", 6, "Left", "Center") }),
	})
	new("Frame", "Columns", { LayoutOrder = 4, Size = UDim2.new(1, 0, 0, 24), Parent = list }, {
		text("Old", "Your kunai", 17, { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -124, 0, 0), Size = o2(120, 24), TextXAlignment = K.RIGHT }),
		text("New", "With this", 17, { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -12, 0, 0), Size = o2(110, 24), TextXAlignment = K.RIGHT, TextColor3 = K.GOLD }),
	})
	text("Note", "Chances are the exact ones the server rolls.", 15, { LayoutOrder = 1000, Size = s2(1, 0), AutomaticSize = auto, TextWrapped = true, TextColor3 = K.MUTED, Parent = list })
	K.button("GotItButton", "GOT IT!", "Green", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -8), Size = o2(220, 62), Parent = inner }, { size = 28 })

	local t = K.templates(gui)
	kunaiCard("KunaiCard", "Common", false).Parent = t
	kunaiCard("ExclusiveKunaiCard", "Exclusive", true).Parent = t
	icon("Die", "Die_Normal", { Size = o2(24, 24), Visible = false, Parent = t })
	text("OddsSection", "SIZE", 21, { Size = UDim2.new(1, 0, 0, 28), TextXAlignment = K.LEFT, TextColor3 = K.GOLD, Visible = false, Parent = t })
	K.chip("OddsRow", { Size = UDim2.new(1, 0, 0, 42), Visible = false, Parent = t, Attr = { Panel = "KunaiOddsModal" } }, {
		icon("Icon", "Egg_Shinobi", { AnchorPoint = v2(0, 0.5), Position = UDim2.new(0, 8, 0.5, 0), Size = o2(60, 60), Visible = false }), -- animals of an egg
		text("Label", "Normal", 18, { Position = o2(12, 0), Size = UDim2.new(1, -250, 1, 0), TextXAlignment = K.LEFT, Fit = true }),
		text("Old", "31.255%", 17, { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -124, 0, 0), Size = UDim2.new(0, 112, 1, 0), TextXAlignment = K.RIGHT }),
		text("New", "0%", 17, { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -12, 0, 0), Size = UDim2.new(0, 108, 1, 0), TextXAlignment = K.RIGHT, TextColor3 = K.GOLD }),
	})
	gui.Parent = game.StarterGui
	return gui
end

local function portrait(size)
	return new("Frame", "Portrait", { Size = o2(size, size), BackgroundColor3 = K.WHITE }, {
		K.corner(12), K.border(3), K.grad(Rarity.Rare.Top, Rarity.Rare.Bottom),
		icon("Icon", "Animal_Farm_Chick", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.86, 0.86) }),
	})
end
M.Portrait = portrait

function M.Sell()
	local gui = K.gui("SellAnimalsGui", 20)
	K.dim(gui)
	local _, body = K.window(gui, "Main", "Sell Animals", { theme = "Red", w = 680, h = 590, tall = v2(468, 760), icon = "Backpack" })
	local box = K.chip("ValueBox", { Position = o2(12, 12), Size = UDim2.new(1, -24, 0, 96), Parent = body }, {
		text("Title", "BACKPACK VALUE", 18, { Position = o2(16, 10), Size = UDim2.new(0.5, -16, 0, 24), TextXAlignment = K.LEFT, Fit = true }),
		icon("Icon", "Cash", { Position = o2(14, 38), Size = o2(46, 46) }),
		text("Value", "$0", 30, { Position = o2(66, 38), Size = UDim2.new(0.5, -70, 0, 46), TextXAlignment = K.LEFT, TextColor3 = K.MONEY, Fit = true }),
		K.button("SellAllButton", "SELL ALL (0)", "Grey", { AnchorPoint = v2(1, 0.5), Position = UDim2.new(1, -12, 0.5, 0), Size = UDim2.new(0.48, 0, 0, 70) }, { size = 27 }),
	}, 0)
	box.Border.Color, box.Border.Thickness, box.Corner.CornerRadius = K.WHITE, 3, UDim.new(0, 16)
	text("Count", 'BACKPACK <font color="#FFD652">0</font>', 20, { Position = o2(18, 114), Size = UDim2.new(1, -36, 0, 28), RichText = true, TextXAlignment = K.LEFT, Parent = body })
	K.scroll("List", "Y", { Position = o2(8, 144), Size = UDim2.new(1, -16, 1, -152), Parent = body },
		K.grid(UDim2.new(1 / 3, -8, 0, 214), 10, { T = { CellSize = UDim2.new(0.5, -6, 0, 214) } }), K.pad(6, 6, 12, 8))
	new("Frame", "Empty", { Position = o2(16, 150), Size = UDim2.new(1, -32, 0, 90), Parent = body }, {
		text("Title", "Your backpack is empty!", 24, { Size = UDim2.new(1, 0, 0, 34), Fit = true }),
		text("Sub", "Throw your kunai to catch some animals.", 19, { Position = o2(0, 36), Size = UDim2.new(1, 0, 0, 28), Fit = true, TextColor3 = K.MUTED }),
	})

	local t = K.templates(gui)
	local card = K.chip("SellCard", { Size = o2(206, 214), Visible = false, Parent = t }, {
		text("Mutation", "GOLD", 15, { Position = o2(100, 10), Size = UDim2.new(1, -108, 0, 20), TextXAlignment = K.LEFT, TextColor3 = K.GOLD, Fit = true }),
		text("SizeTag", "HUGE", 16, { Position = o2(100, 32), Size = UDim2.new(1, -108, 0, 20), TextXAlignment = K.LEFT, Fit = true }),
		text("Income", "$81.9/s", 18, { Position = o2(100, 56), Size = UDim2.new(1, -108, 0, 24), TextXAlignment = K.LEFT, TextColor3 = K.MONEY, Fit = true }),
		text("Title", "Golden Rooster", 20, { Position = o2(8, 104), Size = UDim2.new(1, -16, 0, 30), Fit = true }),
		K.button("SellButton", "SELL $1.2K", "Red", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -8), Size = UDim2.new(1, -16, 0, 58) }, { size = 23 }),
	}, 0)
	local p = portrait(84)
	p.Position, p.Parent = o2(10, 12), card
	gui.Parent = game.StarterGui
	return gui
end

function M.Drawer()
	local gui = K.gui("MyAnimalsDrawer", 18)
	local root = K.root(gui)
	local t = K.Theme.Cyan
	local panel = new("Frame", "Panel", {
		AnchorPoint = v2(1, 0), Position = UDim2.new(1, -8, 0, 8), Size = UDim2.new(0, 384, 1, -16), BackgroundColor3 = K.PANEL, Active = true,
		SelectionGroup = true, SelectionBehaviorRight = Enum.SelectionBehavior.Stop, S = { Position = UDim2.new(1, -8, 0, 2), Size = UDim2.new(0, 384, 1, -8) }, Parent = root,
	}, { K.corner(18), K.border(4) })
	new("Frame", "Header", { Size = UDim2.new(1, 0, 0, 64), S = { Size = UDim2.new(1, 0, 0, 52) }, BackgroundColor3 = K.WHITE, ClipsDescendants = true, Parent = panel }, {
		new("UICorner", "Corner", { TopLeftRadius = UDim.new(0, 18), TopRightRadius = UDim.new(0, 18), BottomLeftRadius = UDim.new(0, 0), BottomRightRadius = UDim.new(0, 0) }),
		K.grad(t[1], t[2]), K.studs(34000, 0.86), K.shine(0.26),
		new("Frame", "Line", { AnchorPoint = v2(0, 1), Position = s2(0, 1), Size = UDim2.new(1, 0, 0, 4), BackgroundColor3 = K.INK }),
		text("Title", "My Animals", 30, { Position = o2(18, 0), Size = UDim2.new(1, -170, 1, -4), TextXAlignment = K.LEFT, Fit = true }),
		text("PlotCount", 'PLOT <font color="#7AF060">4/8</font>', 21, { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -16, 0, 0), Size = UDim2.new(0, 140, 1, -4), RichText = true, TextXAlignment = K.RIGHT, Fit = true }),
	})
	K.scroll("List", "Y", { Position = o2(6, 68), Size = UDim2.new(1, -12, 1, -144), S = { Position = o2(6, 56), Size = UDim2.new(1, -12, 1, -124) }, Parent = panel }, K.list("Y", 9, "Center"), K.pad(5, 6, 12, 8))
	new("Frame", "Empty", { Position = o2(16, 90), Size = UDim2.new(1, -32, 0, 80), Visible = false, Parent = panel }, {
		text("Title", "No animals yet!", 24, { Size = UDim2.new(1, 0, 0, 34), Fit = true }),
		text("Sub", "Step on the launch strip and throw.", 18, { Position = o2(0, 36), Size = UDim2.new(1, 0, 0, 26), Fit = true, TextColor3 = K.MUTED }),
	})
	K.button("EquipBestButton", "EQUIP BEST", "Green", { AnchorPoint = v2(0, 1), Position = UDim2.new(0, 9, 1, -9), Size = UDim2.new(1, -222, 0, 62), S = { Size = UDim2.new(1, -222, 0, 57) }, Parent = panel }, { size = 28 })
	-- the way to the sell stall and the Mutation Forge
	for _, b in { { "SellButton", "SELL", "Red", "Cash", 90, -115 }, { "MutateButton", "MUTATE", "Purple", "Shard", 98, -9 } } do
		local button = K.button(b[1], "", b[3], { AnchorPoint = v2(1, 1), Position = UDim2.new(1, b[6], 1, -9), Size = o2(b[5], 62), S = { Size = o2(b[5], 57) }, Parent = panel }, { size = 20 })
		icon("Icon", b[4], { AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 2), Size = o2(30, 30), Parent = button.Face })
		text("Label", b[2], 20, { AnchorPoint = v2(0, 1), Position = UDim2.new(0, 4, 1, -1), Size = UDim2.new(1, -8, 0, 24), Fit = true, Parent = button.Face })
	end
	K.button("CloseButton", ">", "Red", { AnchorPoint = v2(1, 0.5), Position = UDim2.new(1, -402, 0.5, 30), Size = o2(58, 58), Parent = root }, { size = 32, plain = true })

	local up = K.button("MoneyX2Button", "", "Green", { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -402, 0, 10), Size = o2(118, 126), S = { Size = o2(100, 104), Position = UDim2.new(1, -402, 0, 8) }, T = { Size = o2(84, 104) }, Parent = root }, { corner = 14 })
	icon("Icon", "MoneyX2", { AnchorPoint = K.UP, Position = s2(0.5, 0.03), Size = s2(0.6, 0.46), Parent = up.Face })
	text("Label", "x2 Money", 20, { Position = s2(0.03, 0.48), Size = s2(0.94, 0.22), Fit = true, Parent = up.Face })
	new("Frame", "Price", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -6), Size = UDim2.new(1, -14, 0.23, 0), BackgroundColor3 = K.INK, BackgroundTransparency = 0.2, Parent = up.Face }, {
		K.round(), K.list("X", 4, "Center", "Center"), icon("Coin", "Robux", { Size = o2(17, 17), LayoutOrder = 1 }),
		text("Label", "135", 18, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 2 }),
	})

	local tp = K.templates(gui)
	local row = K.chip("AnimalRow", { Size = UDim2.new(1, 0, 0, 134), Visible = false, Parent = tp }, {
		text("Mutation", "GOLD", 16, { Position = o2(104, 12), Size = UDim2.new(1, -226, 0, 20), TextXAlignment = K.LEFT, TextColor3 = K.GOLD, Fit = true }),
		text("Title", "Golden Rooster", 20, { Position = o2(104, 34), Size = UDim2.new(1, -226, 0, 42), TextXAlignment = K.LEFT, Fit = true }),
		text("SizeTag", "HUGE", 16, { Position = o2(104, 78), Size = UDim2.new(1, -226, 0, 20), TextXAlignment = K.LEFT, Fit = true }),
		text("Income", "$81.9/s", 19, { Position = o2(104, 99), Size = UDim2.new(1, -226, 0, 24), TextXAlignment = K.LEFT, TextColor3 = K.MONEY, Fit = true }),
		K.button("PickUpButton", "PICK UP", "Blue", { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -8, 0, 6), Size = o2(108, 57) }, { size = 21 }),
		K.button("SellButton", "SELL", "Red", { AnchorPoint = v2(1, 1), Position = UDim2.new(1, -8, 1, -6), Size = o2(108, 57) }, { size = 21 }),
	}, 0)
	row.Border.Color, row.Corner.CornerRadius = K.WHITE, UDim.new(0, 14)
	local p = portrait(88)
	p.AnchorPoint, p.Position, p.Parent = v2(0, 0.5), UDim2.new(0, 9, 0.5, 0), row
	text("SectionLabel", 'IN YOUR BACKPACK <font color="#FFD652">3</font>', 19, { Size = UDim2.new(1, -8, 0, 28), RichText = true, TextXAlignment = K.LEFT, Visible = false, Parent = tp })
	gui.Parent = game.StarterGui
	return gui
end

return M
