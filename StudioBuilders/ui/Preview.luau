--!nocheck
-- Edit Mode checks: Preview.Show(guiName, device, fn) switches the simulated device, adds a stand-in for Roblox's top bar
-- (Edit mode has none), lays the gui out and measures it. Preview.Reset() undoes everything.
local StarterGui = game:GetService("StarterGui")
local Devices = game:GetService("StudioDeviceSimulatorService")
local Layout = require(game:GetService("StarterPlayer").StarterPlayerScripts.Controllers.HUDController.Layout:Clone())

local BAR = 58 -- Roblox's top bar height
local LEFT = 178 -- where the free part starts with Roblox's menu, chat and voice buttons
local P = {}

local SIZES = {
	pc = { "SA2 PC 1920x1080", nil },
	land = { "SA2 Phone 667x375", Enum.ScreenOrientation.LandscapeLeft },
	port = { "SA2 Phone 844x390", Enum.ScreenOrientation.Portrait },
}

function P.Clear()
	for _, g in StarterGui:GetChildren() do
		if g.Name == "_Topbar" or g:GetAttribute("_Preview") then
			g:Destroy()
		end
	end
end

local function topbar()
	local g = Instance.new("ScreenGui")
	g.Name = "_Topbar"
	g.ScreenInsets = Enum.ScreenInsets.None
	g.DisplayOrder = 1000
	for _, r in { { 10, 44 }, { 58, 112 } } do
		local f = Instance.new("Frame")
		f.Position, f.Size = UDim2.fromOffset(r[1], 7), UDim2.fromOffset(r[2], 44)
		f.BackgroundColor3, f.BackgroundTransparency = Color3.new(0, 0, 0), 0.4
		local c = Instance.new("UICorner")
		c.CornerRadius = UDim.new(1, 0)
		c.Parent = f
		f.Parent = g
	end
	g.Parent = StarterGui
end

-- Shows only `names`, laid out for `size` ("pc" | "land" | "port").
-- fn fills in samples before the layout pass; after opens things a layout pass closes.
function P.Show(names, size, fn, after)
	P.Clear()
	local d = SIZES[size]
	if Devices:GetDeviceAsync() ~= d[1] then
		print("ui-test: switching")
		Devices:SetDeviceAsync(d[1])
		task.wait(0.25)
	end
	if d[2] and Devices:GetOrientationAsync() ~= d[2] then
		Devices:SetOrientationAsync(d[2])
		task.wait(0.25)
	end
	Devices:SetScalingModeAsync(if size == "port" then Enum.DeviceSimulatorScalingMode.ActualResolution else Enum.DeviceSimulatorScalingMode.FitToWindow)
	topbar()
	for _, g in StarterGui:GetChildren() do
		if g:IsA("ScreenGui") and g.Name ~= "_Topbar" then
			g.Enabled = false
		end
	end
	local view = StarterGui._Topbar.AbsoluteSize
	local live = {}
	for _, name in names do
		local g = StarterGui[name]:Clone()
		g:SetAttribute("_Preview", true)
		g.Enabled = true
		g.Parent = StarterGui
		table.insert(live, g)
	end
	task.wait(0.15) -- a new gui reports its size after it renders
	view = StarterGui._Topbar.AbsoluteSize
	for _, g in live do
		local full = g.ScreenInsets == Enum.ScreenInsets.None
		if g.ScreenInsets == Enum.ScreenInsets.TopbarSafeInsets then -- Edit mode has no top bar, so stand in for its free part
			g.ScreenInsets = Enum.ScreenInsets.None
			local pad = Instance.new("UIPadding")
			pad.PaddingLeft, pad.PaddingBottom = UDim.new(0, LEFT), UDim.new(0, view.Y - BAR)
			pad.Parent = g
			full = true
		elseif not full then
			local pad = Instance.new("UIPadding")
			pad.PaddingTop = UDim.new(0, BAR - (view.Y - workspace.CurrentCamera.ViewportSize.Y))
			pad.Parent = g
		end
		if fn then
			fn(g)
		end
		if g.Name ~= "PlaytimeAlert" then
			Layout.Apply(g, if full then view else Vector2.new(view.X, view.Y - BAR), { Height = if full then 0 else BAR, Left = LEFT, Right = view.X })
		end
		if after then
			after(g)
		end
	end
	task.wait(0.3)
	return P.Measure(live, view)
end

local function shown(o)
	while o and not o:IsA("ScreenGui") do
		if o:IsA("Folder") or (o:IsA("GuiObject") and not o.Visible) then
			return false
		end
		o = o.Parent
	end
	return o ~= nil
end

-- Drawn size checks: text under 12 px, taps under 44 px, text that does not fit, controls off screen or overlapping.
function P.Measure(live, view)
	local out, buttons = {}, {}
	local function note(kind, o, extra)
		table.insert(out, `{kind}: {o:GetFullName():gsub("StarterGui%.", "")} {extra}`)
	end
	for _, gui in live do
		for _, o in gui:GetDescendants() do
			if not o:IsA("GuiObject") or not shown(o) then
				continue
			end
			local p, s = o.AbsolutePosition - StarterGui._Topbar.AbsolutePosition, o.AbsoluteSize
			local scroll = o:FindFirstAncestorOfClass("ScrollingFrame")
			if o:IsA("TextLabel") and o.Text ~= "" and o.Name ~= "Glyph" and o.Name ~= "Studs" then
				local scale, a = 1, o
				while a and not a:IsA("ScreenGui") do
					local u = a:FindFirstChildOfClass("UIScale")
					if u then
						scale *= u.Scale
					end
					a = a.Parent
				end
				if not o.TextScaled and o.TextSize * scale < 11.9 then
					note("SMALL", o, string.format("%.1f px", o.TextSize * scale))
				end
				if o.TextScaled then
					local one = game:GetService("TextService"):GetTextSize(o.ContentText, 12, Enum.Font.FredokaOne, Vector2.new(1e4, 1e4))
					if o.TextBounds.X < 0.8 * one.X * o.TextBounds.Y / one.Y then
						note("WRAPPED", o, `"{o.ContentText}"`)
					end
				end
				if not o.TextFits then
					note("CLIPPED", o, `"{o.Text}" in {math.round(s.X)}x{math.round(s.Y)}`)
				end
			end
			if o:IsA("GuiButton") or o:IsA("TextBox") then
				if math.min(s.X, s.Y) < 43.5 then
					note("TAP", o, `{math.round(s.X)}x{math.round(s.Y)}`)
				end
				if not scroll then
					if p.X < -1 or p.Y < -1 or p.X + s.X > view.X + 1 or p.Y + s.Y > view.Y + 1 then
						note("OFFSCREEN", o, `{p} {s}`)
					end
					table.insert(buttons, { o, p, s, gui })
				end
			end
		end
	end
	for i, a in buttons do
		for j = i + 1, #buttons do
			local b = buttons[j]
			local gapX = math.max(a[2].X, b[2].X) - math.min(a[2].X + a[3].X, b[2].X + b[3].X)
			local gapY = math.max(a[2].Y, b[2].Y) - math.min(a[2].Y + a[3].Y, b[2].Y + b[3].Y)
			if gapX < -1 and gapY < -1 and not a[1]:IsAncestorOf(b[1]) and not b[1]:IsAncestorOf(a[1]) and a[4] == b[4] then
				note("OVERLAP", a[1], "with " .. b[1].Name)
			end
		end
	end
	return if #out == 0 then "clean" else table.concat(out, "\n")
end

-- Clones a template into a list for a capture.
function P.Fill(template, parent, order, fn)
	local c = template:Clone()
	c.LayoutOrder = order
	c.Visible = true
	if fn then
		fn(c)
	end
	c.Parent = parent
	return c
end

function P.Reset()
	P.Clear()
	for _, g in StarterGui:GetChildren() do
		if g:IsA("ScreenGui") then
			g.Enabled = g.Name == "MainHUD" or g.Name == "TopbarGui"
		end
	end
	Devices:StopSimulationAsync()
end

-- Sample shop cards for captures.
function P.Kunais(g)
	local Icons = require(game.ReplicatedStorage.Shared.IconRegistry:Clone())
	local t, list = g.Templates, g.Main.Body.Cards
	local rows = {
		{ "Celestial Kunai", "Exclusive", "Kunai_16_CelestialAngelic" }, { "Rusty Kunai", "Common", "Kunai_01_Rusty", "Grey", "EQUIP", { "Normal" } },
		{ "Bamboo Kunai", "Common", "Kunai_02_Bamboo", "Blue", "EQUIPPED", { "Gold" } }, { "Iron Shinobi", "Common", "Kunai_03_IronShinobi", "Green", "$1,000", { "Gold", "Normal" } },
		{ "Forest Leaf", "Uncommon", "Kunai_04_ForestLeaf", "Red", "$50K", { "Gold", "Gold" } }, { "Frost Shard", "Rare", "Kunai_07_FrostShard", "Red", "$9M", { "Gold", "Gold", "Gold", "Normal" } },
		{ "Hex Shadow", "Epic", "Kunai_10_HexShadow", "Red", "$32T", { "Gold", "Gold", "Gold", "Gold", "Gold", "Normal" } }, { "Magma Core", "Legendary", "Kunai_12_MagmaCore", "Red", "$5.5Qa", {} },
		{ "Astral Sovereign", "Cosmic", "Kunai_15_AstralSovereign", "Red", "86.5B RANGE", {} },
	}
	for i, r in rows do
		P.Fill(if i == 1 then t.ExclusiveKunaiCard else t.KunaiCard, list, i, function(c)
			c.Title.Text, c.Rarity.Text = r[1], r[2]
			Icons.Set(c.Art.Icon, r[3])
			if i > 1 then
				local p = Icons.Rarity[r[2]]
				c.Gradient.Color = ColorSequence.new(p.Top, p.Bottom)
				Icons.SetRole(c.BuyButton, r[4])
				c.BuyButton.Face.Label.Text = r[5]
				if r[5] == "EQUIPPED" then c.Border.Color = Color3.new(1, 1, 1) end
				for _, d in r[6] do
					local die = t.Die:Clone()
					die.Visible = true
					Icons.Set(die, "Die_" .. d)
					die.Parent = c.DiceBar
				end
			end
		end)
	end
end

local function sampleRow(c, i)
	local Icons = require(game.ReplicatedStorage.Shared.IconRegistry:Clone())
	local r = ({ { "Golden Rooster", "Rare", "GOLD", "HUGE", "$81.9/s", "Animal_Farm_GoldenRooster" }, { "Cosmic Thunder Dragon", "Cosmic", "CELESTIAL", "TITANIC", "$2.4Qa/s", "Animal_Alien_CosmicThunderDragon" },
		{ "Chick", "Common", "", "NORMAL", "$2/s", "Animal_Farm_Chick" }, { "Forest Stag", "Epic", "SILVER", "BIG", "$940/s", "Animal_Forest_ForestStag" } })[(i - 1) % 4 + 1]
	local p = Icons.Rarity[r[2]]
	c.Title.Text, c.Mutation.Text, c.SizeTag.Text, c.Income.Text = r[1], r[3], r[4], r[5]
	c.Title.TextColor3 = p.Text
	c.Portrait.Gradient.Color = ColorSequence.new(p.Top, p.Bottom)
	Icons.Set(c.Portrait.Icon, r[6])
end

function P.Animals(g)
	if g.Name == "MyAnimalsDrawer" then
		for i = 1, 4 do P.Fill(g.Templates.AnimalRow, g.Root.Panel.List, i, function(c) sampleRow(c, i) end) end
	elseif g.Name == "SellAnimalsGui" then
		g.Main.Body.Empty.Visible = false
		for i = 1, 7 do P.Fill(g.Templates.SellCard, g.Main.Body.List, i, function(c) sampleRow(c, i) end) end
	end
end

function P.Odds(g)
	if g.Name ~= "KunaiShopGui" then return end
	g.Main.Visible, g.KunaiOddsModal.Visible = false, true
	local list = g.KunaiOddsModal.Body.List
	for i, d in { "Die_Gold", "Die_Normal" } do
		P.Fill(g.Templates.Die, list.DiceBox.Dice, i, function(c) c.Size = UDim2.fromOffset(34, 34) end)
	end
	P.Fill(g.Templates.OddsSection, list, 10)
	for i, r in { { "Normal", "31.255%", "0%" }, { "Big (x1.5)", "38.882%", "0%" }, { "Large (x2.25)", "22.796%", "31.255%" }, { "Huge (x3.4)", "6.234%", "38.882%" }, { "Massive (x5)", "0.8%", "22.796%" } } do
		P.Fill(g.Templates.OddsRow, list, 10 + i, function(c) c.Label.Text, c.Old.Text, c.New.Text = r[1], r[2], r[3] end)
	end
end

-- HUD samples. state: nil = walking around, "goal" = a goal with steps, "train", "place", "weather".
function P.Hud(state)
	return function(g)
		if g.Name == "TopbarGui" then
			g.Row.GiftBtn.Badge.Visible = true
		end
		if g.Name ~= "MainHUD" then return end
		local r = g.Root
		local top = r.TopCenter
		r.BottomLeft.CashCounter.Value.Text = "$245"
		r.BottomLeft.RangeCounter.Value.Text = "5.2K"
		if state == "train" then
			top.GoalBanner.Visible, top.TrainingRangeBar.Visible = false, true
			r.LeftStack.RangeX2Btn.Visible = true
			r.RightStack.AutoThrowBtn.Visible = false
			top.TrainingRangeBar.RangeText.Text = 'RANGE: <font color="#FF6262">5.2K</font>'
			top.TrainingRangeBar.NextText.Text = 'NEXT: <font color="#7AF060">SNOW</font>'
			top.TrainingRangeBar.Progress.Label.Text, top.TrainingRangeBar.Progress.Fill.Size = "5.2K / 15K", UDim2.fromScale(0.35, 1)
		elseif state == "goal" then
			top.GoalBanner.Title.Text = "CATCH 3 FARM ANIMALS 1/3"
			top.GoalBanner.Progress.Visible, top.GoalBanner.Progress.Fill.Size = true, UDim2.fromScale(1 / 3, 1)
		elseif state == "place" then
			r.AutoPlaceBar.Visible = true
		elseif state == "weather" then
			r.WeatherCountdownPill.Visible = true
		end
	end
end

-- Opens one window of ModalsGui, with sample texts from fn.
function P.Modal(name, fn)
	return function(g)
		if g.Name ~= "ModalsGui" then return end
		g.Dim.Visible, g[name].Visible = true, true
		if fn then fn(g[name], g) end
	end
end

-- With the extra Offline row the window grows as HUDController does it.
function P.Gift7(m)
	P.Gift(m)
	m.Body.List.OfflineRow.Visible, m.Body.List.OfflineRow.Face.Note.Text = true, "$48.2K"
	for name, size in { DesignSize = Vector2.new(440, 580), S_DesignSize = Vector2.new(740, 374), T_DesignSize = Vector2.new(440, 580) } do
		m:SetAttribute(name, size)
	end
end

function P.Gift(m)
	local l = m.Body.List
	for row, note in { PlaytimeRow = "2:41", DailyRow = "CLAIM", QuestsRow = "1/4 done", RebirthRow = "x1.5 Cash" } do
		l[row].Face.Note.Text = note
	end
	l.DailyRow.Badge.Visible = true
end

-- Throw samples: state = "aim" | "luck" | "card" | "iris" | "qte"
function P.Throw(state)
	return function(g)
		local r = g:FindFirstChild("Root")
		if g.Name == "AimingAndRevealGui" then
			r.Aim.Visible, r.Reveal.Visible = state == "aim", state ~= "aim"
			r.Aim.RangeSlider.Track.Thumb.RangeLabel.Text = "5.2K"
			local v = r.Reveal
			if state == "luck" then
				v.LuckTotalBanner.Visible, v.LuckTotalBanner.Value.Text = true, "x135,000"
				v.SkipRevealBtn.Visible, v.BiomeFlythroughToast.Visible, v.SizeStack.Visible = true, true, true
				for i, name in { "BIG", "LARGE", "HUGE", "MASSIVE", "TITANIC" } do
					P.Fill(g.Templates.SizeChip, v.SizeStack, i, function(c) c.Label.Text = name end)
				end
				local p = g.Templates.SizeMutationPopText:Clone()
				p.Visible, p.Parent = true, r
			elseif state == "card" then
				v.FinalRevealCard.Visible, v.FinalRevealCard.NewBadge.Visible, v.ContinueHint.Visible = true, true, true
				v.FinalRevealCard.NameLabel.Text = "COSMIC THUNDER DRAGON"
				v.FinalRevealCard.Line.SizeLabel.Text, v.FinalRevealCard.Line.MutationLabel.Text, v.FinalRevealCard.Line.RarityLabel.Text = "GIGANTIC", "CELESTIAL", "LEGENDARY"
				v.FinalRevealCard.OddsLabel.Text = "1 in 8,400,000"
			end
		elseif g.Name == "AimingAndRevealOverlay" then
			g.Root.Crosshair.Visible = state == "aim"
			g.CircularIrisWipe.Visible = state == "iris"
			g.CircularIrisWipe.Hole.Size = UDim2.fromScale(0.3, 0.3)
		elseif g.Name == "TrainingQTEGui" then
			r.Ring.Visible = true
			for _, name in { "PerfectPop", "RangePop" } do
				local p = g.Templates[name]:Clone()
				p.Visible, p.Parent = true, r
			end
		end
	end
end

local function sampleGifts(list, names, rows)
	local Icons = require(game.ReplicatedStorage.Shared.IconRegistry:Clone())
	for i, name in names do
		local card, r = list[name], rows[i]
		card.Title.Text, card.Reward.Text = r[1], r[2]
		Icons.Set(card.Icon, r[3])
	end
end

-- Sample texts per modal, from RetentionConfig.
P.Fills = {
	OfflineVaultModal = function(m)
		m.Body.AmountRow.Amount.Text, m.Body.Away.Text = "$48.2K", "Away for 7:32:10 (earns for up to 8 hours)"
	end,
	DailyStreakModal = function(m)
		m.Body.Lead.Text = "Day 3 streak! One missed day a week is forgiven."
		sampleGifts(m.Body.Days, { "Day1", "Day2", "Day3", "Day4", "Day5", "Day6", "Day7" }, {
			{ "DAY 1", "Cash + 1 Lucky Throw", "Cash" }, { "DAY 2", "100 Forge Shards", "Shard" }, { "DAY 3", "Extra Gold Die", "Die_Gold" }, { "DAY 4", "Cash + 2 Lucky Throws", "Cash" },
			{ "DAY 5", "2x Luck + 2x Range", "LuckPotion" }, { "DAY 6", "300 Forge Shards", "Shard" }, { "DAY 7", "Celestial Kitsune", "Animal_Event_CelestialKitsune" },
		})
		m.Body.Days.Day1.Claimed.Visible, m.Body.Days.Day2.Claimed.Visible, m.Body.Days.Day3.Today.Visible = true, true, true
	end,
	PlaytimeRewardsModal = function(m)
		local Icons = require(game.ReplicatedStorage.Shared.IconRegistry:Clone())
		local g = m.Body.Gifts
		sampleGifts(g, { "Chest", "Tier1", "Tier2", "Tier3", "Tier4", "Tier5", "Tier6" }, {
			{ "3 MIN", "Epic Animal + 2 Lucky Throws", "Gift" }, { "5 MIN", "1 Lucky Throw", "LuckyThrow" }, { "10 MIN", "2x Range for 10 min", "RangePotion" }, { "15 MIN", "Cash Burst", "Cash" },
			{ "25 MIN", "100 Forge Shards", "Shard" }, { "40 MIN", "2 Lucky Throws", "LuckyThrow" }, { "60 MIN", "Huge+ Mystery Egg", "Egg_Mystery" },
		})
		g.Chest.ClaimButton.Face.Label.Text = "CLAIMED"
		Icons.SetRole(g.Tier1.ClaimButton, "Green")
		g.Tier1.ClaimButton.Face.Label.Text, g.Tier6.ClaimButton.Face.Label.Text = "CLAIM", "54:12"
	end,
	BountyQuestsModal = function(m)
		local Icons = require(game.ReplicatedStorage.Shared.IconRegistry:Clone())
		m.Body.Reset.Text = "New daily quests in 7:41:09"
		for name, r in { Daily1 = { "Catch 3 Savanna Animals", "1 Lucky Throw", 3, 3 }, Daily2 = { "Land 10 PERFECT Dummy Hits", "50 Forge Shards", 4, 10 }, Daily3 = { "Catch 3 BIG or Larger Animals", "75 Forge Shards", 1, 3 }, Weekly = { "Catch 75 Animals This Week", "3 Lucky Throws + 300 Shards", 41, 75 } } do
			local row = m.Body.List[name]
			row.Title.Text, row.Reward.Text, row.Progress.Label.Text, row.Progress.Fill.Size = r[1], r[2], r[3] .. "/" .. r[4], UDim2.fromScale(r[3] / r[4], 1)
			Icons.Set(row.RewardIcon, if r[2]:find("Lucky") then "LuckyThrow" else "Shard")
		end
		Icons.SetRole(m.Body.List.Daily1.ClaimButton, "Green")
	end,
	MutationForgeModal = function(m, g)
		m.Body.Shards.Value.Text = "1.42K"
		for i = 1, 11 do
			P.Fill(g.Templates.ForgeCard, m.Body.List, i, function(c)
				c.Chosen.Visible = i == 2
				c.Title.Text = ({ "Golden Rooster", "Cosmic Thunder Dragon", "Chick" })[i % 3 + 1]
			end)
		end
		m.Body.Result.Text = '<font color="#FFD652">GOLD!</font> Golden Rooster now earns $245/s'
	end,
	RebirthModal = function(m)
		m.Body.Now.Bonus.Text, m.Body.Next.Bonus.Text = "x1.5 Cash\nx1.5 Range", "x2 Cash\nx2 Range"
		m.Body.Progress.Label.Text, m.Body.Progress.Fill.Size = "$3.2M / $5M", UDim2.fromScale(0.64, 1)
	end,
	SettingsModal = function(m)
		require(game.ReplicatedStorage.Shared.IconRegistry:Clone()).SetRole(m.Body.List.HideOthers.Toggle, "Green")
		m.Body.List.HideOthers.Toggle.Face.Label.Text = "ON"
	end,
	NewDummyUnlockedModal = function(_, g)
		g.Dim.Visible, g.Messages.AnnounceBanner.Visible = false, false
		for i, t in { "Not enough Cash!", "Your backpack is full! Sell or place some animals to make room.", "+$2.5K" } do
			P.Fill(g.Templates.Toast, g.Messages.Toasts, i, function(c) c.Label.Text = t end)
		end
	end,
}

return P
