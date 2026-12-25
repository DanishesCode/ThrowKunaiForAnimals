--!nocheck
-- StarterGui.ModalsGui: every small window, one frame each, all hidden until HUDController opens one.
local K = require(script.Parent.Kit)
local new, text, icon = K.new, K.text, K.icon
local o2, s2, v2, rgb = UDim2.fromOffset, UDim2.fromScale, Vector2.new, Color3.fromRGB

local function badge(props)
	props.BackgroundColor3, props.Visible, props.ZIndex = rgb(232, 48, 58), false, 3
	props.AnchorPoint, props.Size = K.MID, o2(26, 26)
	return new("Frame", "Badge", props, { K.round(), K.border(2, K.WHITE), text("Label", "!", 17, { Outline = 0 }) })
end

-- The menu behind the gift icon: one row per feature.
local function giftMenu(gui)
	local _, body = K.window(gui, "GiftMenu", "Rewards", { theme = "Gold", w = 440, h = 370, icon = "Gift", short = v2(740, 234), tall = v2(440, 370) })
	local list = new("Frame", "List", { Position = o2(12, 12), Size = UDim2.new(1, -24, 1, -24), Parent = body }, {
		K.grid(UDim2.new(1, 0, 0, 62), 8, { S = { CellSize = UDim2.new(0.5, -4, 0, 62) } }),
	})
	for i, r in {
		{ "OfflineRow", "Offline Earnings", "Cash", "" }, -- shown by SA-7 while there is cash to claim
		{ "PlaytimeRow", "Playtime Gifts", "Gift", "" },
		{ "DailyRow", "Daily Streak", "Calendar", "" },
		{ "QuestsRow", "Quests", "Quests", "" },
		{ "RebirthRow", "Rebirth", "Rebirth", "" }, -- hidden while RetentionConfig.RebirthOn is false
		{ "AfkDojoRow", "AFK Dojo", "AfkDojo", "" },
	} do
		local row = K.button(r[1], "", "Dark", { Size = o2(416, 62), LayoutOrder = i, Parent = list }, { corner = 13 })
		icon("Icon", r[3], { AnchorPoint = v2(0, 0.5), Position = UDim2.new(0, 10, 0.5, 0), Size = o2(44, 44), Parent = row.Face })
		text("Label", r[2], 25, { Position = o2(64, 0), Size = UDim2.new(0.7, -64, 1, 0), TextXAlignment = K.LEFT, Fit = true, Parent = row.Face })
		text("Note", r[4], 19, { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -14, 0, 0), Size = UDim2.new(0.3, -18, 1, 0), TextXAlignment = K.RIGHT, TextColor3 = K.MONEY, Fit = true, Parent = row.Face })
		badge({ Position = UDim2.new(1, -5, 0, 5), Parent = row })
	end
	list.OfflineRow.Visible = false -- HUDController grows the window by one row when it shows
end

-- Button with a label and a Robux price behind it: Face.Row.Label, Face.Row.Price.
local function priced(name, label, price, role, props, size)
	local b = K.button(name, "", role, props)
	new("Frame", "Row", { Size = s2(1, 1), Parent = b.Face }, {
		K.list("X", 7, "Center", "Center"),
		text("Label", label, size, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 1 }),
		icon("Coin", "Robux", { Size = o2(size, size), LayoutOrder = 2 }),
		text("Price", tostring(price), size, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 3 }),
	})
	return b
end

local function offline(gui)
	local _, body = K.window(gui, "OfflineVaultModal", "Offline Earnings", { theme = "Green", w = 540, h = 366, icon = "Cash", tall = v2(468, 366) })
	text("Lead", "Your animals kept earning while you were away!", 20, { Position = o2(16, 12), Size = UDim2.new(1, -32, 0, 28), Fit = true, Parent = body })
	new("Frame", "AmountRow", { Position = o2(16, 46), Size = UDim2.new(1, -32, 0, 104), Parent = body }, {
		K.list("X", 12, "Center", "Center"),
		icon("Icon", "Cash", { Size = o2(84, 84), LayoutOrder = 1 }),
		text("Amount", "$0", 60, { Size = o2(0, 84), AutomaticSize = Enum.AutomaticSize.X, TextColor3 = K.MONEY, LayoutOrder = 2 }),
	})
	text("Away", "Away for 0:00", 18, { Position = o2(16, 156), Size = UDim2.new(1, -32, 0, 26), Fit = true, TextColor3 = K.MUTED, Parent = body })
	K.button("ClaimButton", "CLAIM", "Green", { AnchorPoint = v2(0, 1), Position = UDim2.new(0, 14, 1, -14), Size = UDim2.new(0.5, -20, 0, 74), Parent = body }, { size = 32 })
	priced("DoubleButton", "2x CLAIM", 29, "Gold", { AnchorPoint = v2(1, 1), Position = UDim2.new(1, -14, 1, -14), Size = UDim2.new(0.5, -20, 0, 74), Parent = body }, 24)
end

-- Reward card of the daily streak and the playtime gifts. Claimed and Today are overlays to switch on.
local function rewardCard(name, title, key, reward, order, height, special)
	local card = K.card(name, if special then { rgb(255, 214, 92), rgb(236, 142, 30) } else { rgb(104, 164, 255), rgb(56, 90, 220) }, { LayoutOrder = order, Size = o2(118, height) }, { area = 24000 })
	text("Title", title, 19, { Position = o2(4, 5), Size = UDim2.new(1, -8, 0, 24), Fit = true, Parent = card })
	icon("Icon", key, { AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 30), Size = o2(64, 60), Parent = card })
	text("Reward", reward, 16, { Position = o2(4, 92), Size = UDim2.new(1, -8, 0, 62), TextWrapped = true, LineHeight = 0.95, Parent = card })
	return card
end

local function cardGrid(body, name, y, bottom, height)
	return K.scroll(name, "Y", { Position = o2(4, y), Size = UDim2.new(1, -8, 1, -y - bottom), Parent = body },
		K.grid(o2(118, height), 8, { HorizontalAlignment = Enum.HorizontalAlignment.Center, S = { CellSize = o2(104, height) }, T = { CellSize = o2(104, height) } }), K.pad(4, 5, 4, 6))
end

local function streak(gui)
	local _, body = K.window(gui, "DailyStreakModal", "Daily Streak", { theme = "Gold", w = 910, h = 384, icon = "Calendar", short = v2(812, 376), tall = v2(468, 562) })
	text("Lead", "Come back every day!", 20, { Position = o2(16, 10), Size = UDim2.new(1, -32, 0, 26), Fit = true, Parent = body })
	local days = cardGrid(body, "Days", 40, 82, 164)
	for i = 1, 7 do
		local card = rewardCard("Day" .. i, "DAY " .. i, "Gift", "Reward", i, 164, i == 7)
		new("Frame", "Claimed", { Size = s2(1, 1), BackgroundColor3 = K.INK, BackgroundTransparency = 0.4, Visible = false, ZIndex = 3, Parent = card }, {
			K.corner(14), K.tag("Tag", "CLAIMED", rgb(66, 206, 40), { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = o2(0, 28), Rotation = -8 }, 16),
		})
		new("Frame", "Today", { Position = o2(4, 4), Size = UDim2.new(1, -8, 1, -8), Visible = false, ZIndex = 2, Parent = card }, { K.corner(11), K.border(4, K.WHITE) })
		card.Parent = days
	end
	K.button("ClaimButton", "CLAIM", "Green", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -10), Size = o2(280, 66), Parent = body }, { size = 30 })
end

local function playtime(gui)
	local _, body = K.window(gui, "PlaytimeRewardsModal", "Playtime Gifts", { theme = "Purple", w = 910, h = 366, icon = "Gift", short = v2(812, 366), tall = v2(468, 604) })
	text("Lead", "Keep playing to unlock more!", 20, { Position = o2(16, 10), Size = UDim2.new(1, -32, 0, 26), Fit = true, Parent = body })
	local gifts = cardGrid(body, "Gifts", 40, 4, 226)
	for i, name in { "Chest", "Tier1", "Tier2", "Tier3", "Tier4", "Tier5", "Tier6" } do
		local card = rewardCard(name, if i == 1 then "3 MIN" else i .. " MIN", "Gift", "Reward", i, 226, i == 1 or i == 7)
		K.button("ClaimButton", "0:00", "Dark", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -6), Size = UDim2.new(1, -10, 0, 60), Parent = card }, { size = 22, corner = 10, plain = true })
		card.Parent = gifts
	end
end

local function bounties(gui)
	local _, body = K.window(gui, "BountyQuestsModal", "Quests", { theme = "Red", w = 640, h = 546, icon = "Quests", short = v2(812, 376), tall = v2(468, 546) })
	text("Reset", "New quests in 0:00", 18, { Position = o2(16, 8), Size = UDim2.new(1, -32, 0, 24), Fit = true, TextColor3 = K.MUTED, Parent = body })
	local list = K.scroll("List", "Y", { Position = o2(6, 34), Size = UDim2.new(1, -12, 1, -38), Parent = body }, K.grid(UDim2.new(1, -4, 0, 100), 8, { S = { CellSize = UDim2.new(0.5, -6, 0, 122) } }), K.pad(6, 5, 6, 6))
	for i, name in { "Daily1", "Daily2", "Daily3", "Weekly" } do
		local row = K.chip(name, { Size = o2(600, 100), LayoutOrder = i, Parent = list }, {
			text("Title", "Quest", 21, { Position = o2(14, 8), Size = UDim2.new(1, -150, 0, 28), S = { Size = UDim2.new(1, -28, 0, 28) }, TextXAlignment = K.LEFT, Fit = true }),
			icon("RewardIcon", "LuckyThrow", { Position = o2(12, 37), Size = o2(26, 26) }),
			text("Reward", "Reward", 17, { Position = o2(42, 38), Size = UDim2.new(1, -178, 0, 24), TextXAlignment = K.LEFT, TextColor3 = K.GOLD, Fit = true }),
			K.bar("Progress", "0/0", rgb(158, 246, 72), rgb(66, 206, 40), { AnchorPoint = v2(0, 1), Position = UDim2.new(0, 14, 1, -10), Size = UDim2.new(1, -150, 0, 20), S = { Position = UDim2.new(0, 14, 1, -14) } }, 16),
			K.button("ClaimButton", "CLAIM", "Grey", { AnchorPoint = v2(1, 0.5), Position = UDim2.new(1, -10, 0.5, 0), Size = o2(112, 62), S = { AnchorPoint = v2(1, 1), Position = UDim2.new(1, -10, 1, -10) } }, { size = 22 }),
		}, 0)
		row.Corner.CornerRadius = UDim.new(0, 14)
		if name == "Weekly" then
			row.Border.Color = K.GOLD
		end
	end
end

-- Asked when something costs more Cash than the player has.
local function needCash(gui)
	local _, body = K.window(gui, "NeedCashModal", "Not Enough Cash!", { theme = "Green", w = 540, h = 340, icon = "Cash", tall = v2(468, 340) })
	text("Lead", "You still need", 22, { Position = o2(16, 12), Size = UDim2.new(1, -32, 0, 28), Fit = true, Parent = body })
	new("Frame", "AmountRow", { Position = o2(16, 42), Size = UDim2.new(1, -32, 0, 88), Parent = body }, {
		K.list("X", 12, "Center", "Center"),
		icon("Icon", "Cash", { Size = o2(76, 76), LayoutOrder = 1 }),
		text("Amount", "$0", 56, { Size = o2(0, 76), AutomaticSize = Enum.AutomaticSize.X, TextColor3 = K.MONEY, LayoutOrder = 2 }),
	})
	text("Ask", "Do you want to buy more cash?", 22, { Position = o2(16, 134), Size = UDim2.new(1, -32, 0, 28), Fit = true, Parent = body })
	K.button("NoButton", "NO THANKS", "Grey", { AnchorPoint = v2(0, 1), Position = UDim2.new(0, 14, 1, -14), Size = UDim2.new(0.5, -20, 0, 74), Parent = body }, { size = 28 })
	K.button("YesButton", "BUY CASH", "Green", { AnchorPoint = v2(1, 1), Position = UDim2.new(1, -14, 1, -14), Size = UDim2.new(0.5, -20, 0, 74), Parent = body }, { size = 28 })
end

-- What every weather event does, opened from the event timer and the forecast board. The rows sort themselves by time.
local function events(gui)
	local _, body = K.window(gui, "EventsModal", "Events", { theme = "Blue", w = 640, h = 536, icon = "Weather_GoldenStorm", short = v2(812, 346), tall = v2(468, 606) })
	local list = K.scroll("List", "Y", { Position = o2(6, 2), Size = UDim2.new(1, -12, 1, -8), Parent = body }, K.grid(UDim2.new(1, -4, 0, 104), 8, { S = { CellSize = UDim2.new(0.5, -6, 0, 122) }, T = { CellSize = UDim2.new(1, -4, 0, 122) } }), K.pad(6, 6, 6, 6))
	for i, id in { "Blizzard", "BloodMoon", "GoldenStorm", "Boss" } do
		local row = K.chip(id, { Size = o2(600, 104), LayoutOrder = i, Parent = list }, {
			icon("Icon", "Weather_" .. id, { AnchorPoint = v2(0, 0.5), Position = UDim2.new(0, 10, 0.5, 0), Size = o2(76, 76) }),
			text("Title", "EVENT", 24, { Position = o2(96, 6), Size = UDim2.new(1, -206, 0, 30), TextXAlignment = K.LEFT, Fit = true }),
			text("When", "IN 0:00", 20, { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -12, 0, 6), Size = o2(94, 30), TextXAlignment = K.RIGHT, TextColor3 = K.MUTED, Fit = true }),
			text("How", "What it does", 17, { Position = o2(96, 36), Size = UDim2.new(1, -108, 0, 36), S = { Size = UDim2.new(1, -108, 0, 50) }, T = { Size = UDim2.new(1, -108, 0, 50) }, TextXAlignment = K.LEFT, TextWrapped = true }),
			text("Goal", "Goal", 17, { AnchorPoint = v2(0, 1), Position = UDim2.new(0, 96, 1, -6), Size = UDim2.new(1, -108, 0, 24), TextXAlignment = K.LEFT, TextColor3 = K.GOLD, Fit = true }),
		}, 0)
		row.Corner.CornerRadius = UDim.new(0, 14)
	end
end

local function forge(gui)
	local _, body = K.window(gui, "MutationForgeModal", "Mutation Forge", { theme = "Blue", w = 800, h = 570, icon = "Shard", short = v2(812, 380), tall = v2(468, 740) })
	K.chip("Shards", { Position = o2(12, 10), Size = o2(150, 58), S = { Position = o2(12, 6) }, Parent = body }, {
		K.list("X", 6, "Center", "Center"), icon("Icon", "Shard", { Size = o2(38, 38), LayoutOrder = 1 }),
		text("Value", "0", 25, { Size = o2(88, 40), TextXAlignment = K.LEFT, TextColor3 = rgb(150, 214, 255), Fit = true, LayoutOrder = 2 }),
	}, 0)
	local tiers = new("Frame", "Tiers", { Position = o2(174, 10), Size = o2(376, 58), S = { Position = o2(174, 6) }, T = { Position = o2(12, 76), Size = UDim2.new(1, -24, 0, 58) }, Parent = body }, { K.list("X", 8) })
	for i, cost in { 100, 250, 600 } do
		K.button("Tier" .. i, tostring(cost), if i == 1 then "Blue" else "Dark", { Size = UDim2.new(1 / 3, -6, 1, 0), LayoutOrder = i, Parent = tiers }, { icon = "Shard", size = 24, plain = true })
	end
	K.button("OddsButton", "ODDS", "Dark", { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -12, 0, 10), Size = o2(108, 58), S = { Position = UDim2.new(1, -12, 0, 6) }, Parent = body }, { size = 22, plain = true })
	K.scroll("List", "Y", { Position = o2(6, 74), Size = UDim2.new(1, -12, 1, -180), S = { Position = o2(6, 68), Size = UDim2.new(1, -12, 1, -164) }, T = { Position = o2(6, 140), Size = UDim2.new(1, -12, 1, -246) }, Parent = body },
		K.grid(UDim2.new(1 / 3, -8, 0, 78), 9, { T = { CellSize = UDim2.new(0.5, -6, 0, 88) } }), K.pad(6, 5, 12, 6))
	text("Empty", "Catch an animal first!", 24, { Position = UDim2.new(0, 16, 0.5, -40), Size = UDim2.new(1, -32, 0, 34), Fit = true, Visible = false, Parent = body })
	text("Result", "Pick an animal to mutate.", 20, { AnchorPoint = v2(0, 1), Position = UDim2.new(0, 16, 1, -80), Size = UDim2.new(1, -32, 0, 24), S = { Position = UDim2.new(0, 16, 1, -72), Size = UDim2.new(1, -32, 0, 22) }, RichText = true, Fit = true, Parent = body })
	K.button("ForgeButton", "FORGE", "Purple", { AnchorPoint = v2(0, 1), Position = UDim2.new(0, 12, 1, -10), Size = UDim2.new(0.5, -17, 0, 66), S = { Position = UDim2.new(0, 12, 1, -8), Size = UDim2.new(0.5, -17, 0, 60) }, Parent = body }, { size = 30 })
	priced("BoostButton", "2x CHANCE", 99, "Gold", { AnchorPoint = v2(1, 1), Position = UDim2.new(1, -12, 1, -10), Size = UDim2.new(0.5, -17, 0, 66), S = { Position = UDim2.new(1, -12, 1, -8), Size = UDim2.new(0.5, -17, 0, 60) }, Parent = body }, 23)
end

local function rebirth(gui)
	local _, body = K.window(gui, "RebirthModal", "Rebirth", { theme = "Purple", w = 620, h = 420, icon = "Rebirth", short = v2(740, 376), tall = v2(468, 440) })
	for i, c in { { "Now", "NOW", { rgb(120, 130, 156), rgb(74, 82, 106) } }, { "Next", "NEXT", { rgb(255, 214, 92), rgb(236, 142, 30) } } } do
		local card = K.card(c[1], c[3], { AnchorPoint = v2(i - 1, 0), Position = UDim2.new(i - 1, if i == 1 then 14 else -14, 0, 14), Size = UDim2.new(0.5, -36, 0, 128), S = { Size = UDim2.new(0.5, -36, 0, 106) }, Parent = body }, { area = 34000 })
		text("Title", c[2], 24, { Position = o2(8, 6), Size = UDim2.new(1, -16, 0, 30), Fit = true, Parent = card })
		text("Bonus", "x1 Cash\nx1 Range", 25, { Position = s2(0.04, 0.32), Size = s2(0.92, 0.62), TextWrapped = true, LineHeight = 1.05, Parent = card })
	end
	text("Arrow", ">", 46, { AnchorPoint = K.MID, Position = UDim2.new(0.5, 0, 0, 76), Size = o2(40, 56), S = { Position = UDim2.new(0.5, 0, 0, 66) }, Parent = body })
	K.bar("Progress", "$0 / $5M", rgb(158, 246, 72), rgb(66, 206, 40), { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -158), Size = UDim2.new(1, -36, 0, 34), S = { Position = UDim2.new(0.5, 0, 1, -140) }, Parent = body }, 21)
	text("Note", "Your Cash and Range start over. Animals, kunais and your Index stay.", 17, { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -94), Size = UDim2.new(1, -32, 0, 48), S = { Position = UDim2.new(0.5, 0, 1, -88), Size = UDim2.new(1, -32, 0, 40) }, TextWrapped = true, TextColor3 = K.MUTED, Parent = body })
	K.button("RebirthButton", "REBIRTH", "Purple", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -14), Size = o2(320, 70), S = { Position = UDim2.new(0.5, 0, 1, -12) }, Parent = body }, { size = 32 })
end

local function settings(gui)
	local _, body = K.window(gui, "SettingsModal", "Settings", { theme = "Blue", w = 540, h = 496, icon = "Settings", short = v2(812, 366), tall = v2(468, 496) })
	local list = K.scroll("List", "Y", { Position = o2(6, 6), Size = UDim2.new(1, -12, 1, -10), Parent = body }, K.grid(UDim2.new(1, -4, 0, 74), 8, { S = { CellSize = UDim2.new(0.5, -6, 0, 86) } }), K.pad(6, 6, 6, 6))
	for i, r in { { "Music", "Music", "Music" }, { "SFX", "Sounds", "Sound" }, { "UI", "Buttons", "Sound" }, { "ReducedMotion", "Reduced Motion" }, { "HideOthers", "Hide Others' Effects" } } do
		local row = K.chip(r[1], { Size = o2(500, 74), LayoutOrder = i, Parent = list }, {
			text("Label", r[2], 21, { Position = o2(if r[3] then 56 else 16, 0), Size = if r[3] then UDim2.new(0, 84, 1, 0) else UDim2.new(1, -130, 1, 0), TextXAlignment = K.LEFT, Fit = true }),
		}, 0)
		if r[3] then
			icon("Icon", r[3], { AnchorPoint = v2(0, 0.5), Position = UDim2.new(0, 10, 0.5, 0), Size = o2(38, 38), Parent = row })
			new("TextButton", "Slider", { AnchorPoint = v2(0, 0.5), Position = UDim2.new(0, 164, 0.5, 0), Size = UDim2.new(1, -246, 0, 58), Text = "", Parent = row }, {
				new("Frame", "Track", { AnchorPoint = v2(0, 0.5), Position = s2(0, 0.5), Size = UDim2.new(1, 0, 0, 16), BackgroundColor3 = rgb(12, 13, 18) }, {
					K.round(), K.border(3), new("Frame", "Fill", { Size = s2(1, 1), BackgroundColor3 = K.WHITE }, { K.round(), K.grad(rgb(122, 204, 255), rgb(42, 142, 238)) }),
				}),
				new("Frame", "Thumb", { AnchorPoint = K.MID, Position = s2(1, 0.5), Size = o2(32, 32), BackgroundColor3 = K.WHITE }, { K.round(), K.border(3) }),
			})
			text("Value", "100%", 18, { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -8, 0, 0), Size = UDim2.new(0, 54, 1, 0), Fit = true, TextXAlignment = K.RIGHT, Parent = row })
		else
			K.button("Toggle", "OFF", "Grey", { AnchorPoint = v2(1, 0.5), Position = UDim2.new(1, -10, 0.5, 0), Size = o2(100, 58), Parent = row }, { size = 23, plain = true })
		end
	end
end

-- Small banner at the top (UIReferences/02): something to buy, or a gift or quest to claim. It is not a screen: the player
-- keeps playing under it.
local function newDummy(gui)
	local main, body, header = K.window(gui, "NewDummyUnlockedModal", "NEW DUMMY UNLOCKED!", { theme = "Purple", w = 400, h = 128, short = v2(400, 128), tall = v2(400, 128) })
	main:SetAttribute("Banner", true) -- drawn at the HUD's scale instead of filling the screen
	main.AnchorPoint, main.Position = K.UP, UDim2.new(0.5, 0, 0, 6)
	header.Size = UDim2.new(1, 0, 0, 40)
	header.Title.Position, header.Title.Size = o2(14, 0), UDim2.new(1, -76, 1, -4)
	header.Title.Limit.MaxTextSize = 20
	header.Title.Limit:SetAttribute("Size", 20)
	body.Position, body.Size = o2(0, 40), UDim2.new(1, 0, 1, -40)
	local close = header.CloseButton -- as big as a thumb needs, so it stands out over the corner
	close.AnchorPoint, close.Position, close.Size, close.ZIndex = v2(1, 0), UDim2.new(1, 12, 0, -6), o2(56, 52), 2
	close.Parent = main
	new("Frame", "Portrait", { Position = o2(10, 8), Size = o2(64, 64), BackgroundColor3 = K.WHITE, Parent = body }, {
		K.corner(12), K.border(3), K.grad(rgb(122, 204, 255), rgb(42, 142, 238)), icon("Icon", "Dummy_02_StoneGolem", { AnchorPoint = K.MID, Position = s2(0.5, 0.5), Size = s2(0.9, 0.9) }),
	})
	text("NameLabel", "Stone Golem Dummy", 20, { Position = o2(84, 6), Size = o2(192, 34), TextXAlignment = K.LEFT, TextWrapped = true, TextColor3 = rgb(120, 194, 255), Fit = true, Parent = body })
	icon("CashIcon", "Cash", { Position = o2(82, 42), Size = o2(30, 30), Parent = body })
	text("Price", "$250", 22, { Position = o2(116, 42), Size = o2(160, 30), TextXAlignment = K.LEFT, TextColor3 = K.MONEY, Fit = true, Parent = body })
	K.button("BuyButton", "BUY", "Green", { AnchorPoint = v2(1, 0), Position = UDim2.new(1, -12, 0, 16), Size = o2(104, 56), Parent = body }, { size = 26 })
	new("Frame", "Timer", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -5), Size = UDim2.new(1, -24, 0, 6), BackgroundColor3 = K.INK, Parent = body }, {
		K.round(), new("Frame", "Fill", { Size = s2(1, 1), BackgroundColor3 = rgb(255, 160, 50) }, { K.round() }),
	})
end

-- Short messages and the event banner: plain outlined text, drawn above every screen.
local function messages(gui)
	local root = K.root(gui, "Messages")
	root.ZIndex = 20
	new("Frame", "Toasts", { AnchorPoint = v2(0.5, 1), Position = UDim2.new(0.5, 0, 1, -130), Size = o2(620, 200), S = { Position = UDim2.new(0.5, 0, 1, -96), Size = o2(440, 130) }, T = { Position = UDim2.new(0.5, 0, 1, -230), Size = o2(450, 180) }, Parent = root }, { K.list("Y", 4, "Center", "Bottom") })
	local banner = new("Frame", "AnnounceBanner", { AnchorPoint = K.UP, Position = UDim2.new(0.5, 0, 0, 96), Size = o2(720, 108), S = { Position = UDim2.new(0.5, 0, 0, 58), Size = o2(480, 78) }, T = { Position = UDim2.new(0.5, 0, 0, 170), Size = o2(480, 84) }, BackgroundColor3 = K.INK, Visible = false, Parent = root }, {
		new("UIGradient", "Fade", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.25, 0.35), NumberSequenceKeypoint.new(0.75, 0.35), NumberSequenceKeypoint.new(1, 1) }) }),
		new("UIScale", "Pop"),
		text("Title", "EVENT", 44, { Position = s2(0.17, 0.06), Size = s2(0.8, 0.5), TextColor3 = K.GOLD, Fit = true }),
		text("Text", "", 24, { Position = s2(0.17, 0.58), Size = s2(0.8, 0.34), RichText = true, Fit = true }),
	})
	icon("Icon", "Boost", { AnchorPoint = v2(1, 0.5), Position = s2(0.16, 0.5), Size = s2(0.8, 0.8), SizeConstraint = Enum.SizeConstraint.RelativeYY, Visible = false, Parent = banner })

	local t = K.templates(gui)
	new("Frame", "Toast", { Size = o2(0, 0), AutomaticSize = Enum.AutomaticSize.XY, BackgroundColor3 = K.INK, BackgroundTransparency = 0.2, Visible = false, Parent = t }, {
		K.corner(12), K.pad(14, 5), K.list("X", 7, "Center", "Center"), new("UIScale", "Pop"),
		icon("Icon", "Cash", { Size = o2(34, 34), LayoutOrder = 1, S = { Size = o2(26, 26) }, T = { Size = o2(28, 28) } }),
		text("Label", "Message", 26, { Size = o2(0, 0), AutomaticSize = Enum.AutomaticSize.XY, TextWrapped = true, RichText = true, LayoutOrder = 2, S = { TextSize = 19 }, T = { TextSize = 21 } }),
	})
	new("UISizeConstraint", "Limit", { MaxSize = v2(390, 1000), Parent = t.Toast.Label })

	local card = new("TextButton", "ForgeCard", { Size = o2(250, 78), BackgroundColor3 = K.WELL, Text = "", AutoButtonColor = false, Visible = false, Attr = { Panel = "MutationForgeModal" }, Parent = t }, {
		K.corner(12), K.border(2.5),
		text("Title", "Golden Rooster", 19, { Position = o2(74, 8), Size = UDim2.new(1, -82, 0, 26), T = { Size = UDim2.new(1, -82, 0, 44) }, TextXAlignment = K.LEFT, Fit = true }),
		text("Mutation", "GOLD", 16, { Position = o2(74, 40), T = { Position = o2(74, 56) }, Size = UDim2.new(1, -82, 0, 22), TextXAlignment = K.LEFT, TextColor3 = K.GOLD, Fit = true }),
		new("Frame", "Chosen", { Size = s2(1, 1), Visible = false, ZIndex = 3 }, { K.corner(12), K.border(4, K.GOLD) }),
	})
	local p = require(script.Parent.Shops).Portrait(58)
	p.AnchorPoint, p.Position, p.Parent = v2(0, 0.5), UDim2.new(0, 9, 0.5, 0), card
end

return function()
	local gui = K.gui("ModalsGui", 30)
	K.dim(gui)
	for _, build in { giftMenu, offline, streak, playtime, bounties, needCash, events, forge, rebirth, settings, newDummy } do
		build(gui)
	end
	for _, d in gui:GetChildren() do
		d.Visible = false
	end
	messages(gui)
	gui.Parent = game.StarterGui
	return gui
end
