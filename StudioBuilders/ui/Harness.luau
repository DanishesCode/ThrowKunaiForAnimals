--!nocheck
-- Runs the real controllers in Edit mode against a stand-in player, profile and network. Nothing reaches the server.
--   local H = require(Harness); local run = H.Start({ "HUDController" }); run.HUD.OpenScreen("GiftMenu"); ... H.Stop()
local StarterGui = game:GetService("StarterGui")
local H = {}

local NET = [[
local handlers, Net = {}, { Calls = {}, Answers = {} }
function Net.Event(name)
	return {
		On = function(_, fn) handlers[name] = handlers[name] or {} table.insert(handlers[name], fn) end,
		Fire = function(_, payload) table.insert(Net.Calls, { name, payload }) end,
	}
end
function Net.Function(name)
	return { Invoke = function(_, payload)
		table.insert(Net.Calls, { name, payload })
		local answer = Net.Answers[name]
		return if type(answer) == "function" then answer(payload) else answer or { ok = false, text = name .. " has no answer" }
	end }
end
function Net.Send(name, payload) for _, fn in handlers[name] or {} do task.spawn(fn, payload) end end
return Net
]]
local SILENT = [[return setmetatable({ Log = {} }, { __index = function(t, k) return function(...) table.insert(t.Log, k .. " " .. tostring((...))) end end })]]

local HOOKS = [[local fake = script.Parent
return function(fn) local c c = game:GetService("RunService").PreRender:Connect(function(dt) if fake.Parent then fn(dt) else c:Disconnect() end end) end]]

local function patch(source)
	local fake = 'game:GetService("StarterGui")._FakePlayer'
	for from, to in {
		["Players.LocalPlayer"] = fake,
		["player.Idled"] = "player.AncestryChanged",
		["require(Shared.Config.ShopConfig)"] = `require({fake}.ShopConfig)`, -- Edit mode keeps old copies of required modules
		["require(Shared.IconRegistry)"] = `require({fake}.IconRegistry)`,
		['WaitForChild("Map"'] = if workspace:FindFirstChild("_TestMap") then 'WaitForChild("_TestMap"' else 'WaitForChild("Map"',
		['FindFirstChild("Map")'] = if workspace:FindFirstChild("_TestMap") then 'FindFirstChild("_TestMap")' else 'FindFirstChild("Map")',
		["require(Shared.MapAnchors)"] = `require({fake}.MapAnchors)`,
		["require(Shared.Config.PlotConfig)"] = `require({fake}.PlotConfig)`,
		["require(Shared.Net)"] = `require({fake}.Net)`,
		["require(Shared.ClientProfile)"] = `require({fake}.ClientProfile)`,
		['require(ReplicatedStorage:WaitForChild("Audio").KunaiSFX)'] = `require({fake}.Silent)`,
		["RunService.PreRender:Connect("] = `require({fake}.Hooks)(`,
		['require(ReplicatedStorage:WaitForChild("VFX").IndexTrails)'] = `require({fake}.Silent)`,
		['require(ReplicatedStorage:WaitForChild("VFX").MutationAuras)'] = `require({fake}.Silent)`,
		['StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.PlayerList, false)'] = "",
	} do
		local at = 1
		while true do
			local i, j = source:find(from, at, true)
			if not i then break end
			source = source:sub(1, i - 1) .. to .. source:sub(j + 1)
			at = i + #to
		end
	end
	return source
end

local function module(name, source, parent)
	local s = Instance.new("ModuleScript")
	s.Name, s.Source, s.Parent = name, source, parent
	return s
end

function H.Profile()
	return {
		Cash = 1250, Range = 5200, RangeCap = 0, LuckyThrows = 3, PaidLuckyThrows = 0, Shards = 40, DummyTier = 1, PlotSlots = 8, PlotTier = 0,
		Kunais = { Kunai_01_Rusty = true, Kunai_02_Bamboo = true }, Equipped = "Kunai_02_Bamboo", Trail = "", Index = { Animal_Farm_Chick = 3, Animal_Farm_Pig = 1 },
		Animals = {}, Boosts = {}, Passes = {}, DiceUpgrades = { Rainbow = 0, Void = 0, Glitch = 0, Extra = 0 }, Rebirths = 0, Playtime = { StarterEnds = workspace:GetServerTimeNow() + 80000 },
		Settings = { Music = 0.6, SFX = 1, UI = 1, ReducedMotion = false, HideOthersVFX = false },
	}
end

function H.Stop()
	for _, name in { "_FakePlayer" } do
		local old = StarterGui:FindFirstChild(name)
		if old then old:Destroy() end
	end
	for _, name in { "PlotAnimals", "HubLabels" } do
		local made = workspace:FindFirstChild(name)
		if made then made:Destroy() end
	end
	for _, a in workspace.Terrain:GetChildren() do if a.Name == "ShopPrompt" or a.Name == "PlotPrompt" or a.Name == "RetentionPrompt" then a:Destroy() end end
	for _, g in StarterGui:GetChildren() do
		if g:IsA("ScreenGui") then g.Enabled = g.Name == "MainHUD" or g.Name == "TopbarGui" end
	end
end

function H.Start(names, profile)
	H.Stop()
	local fake = Instance.new("Folder")
	fake.Name = "_FakePlayer"
	for k, v in { PaidRandomRestricted = false, Pass_x2Range = false, InTutorial = false, PlotId = 1 } do fake:SetAttribute(k, v) end
	local gui = Instance.new("Folder")
	gui.Name, gui.Parent = "PlayerGui", fake
	for _, g in StarterGui:GetChildren() do
		if g:IsA("ScreenGui") then
			g:Clone().Parent = gui
			g.Enabled = false
		end
	end
	local Shared = game.ReplicatedStorage.Shared
	module("Net", NET, fake)
	module("Silent", SILENT, fake)
	module("Hooks", HOOKS, fake)
	Shared.Signal:Clone().Parent = fake
	Shared.Config.ShopConfig:Clone().Parent = fake
	Shared.IconRegistry:Clone().Parent = fake
	Shared.ClientProfile:Clone().Parent = fake
	Shared.Config.PlotConfig:Clone().Parent = fake
	module("MapAnchors", patch(Shared.MapAnchors.Source), fake)
	local controllers = game.StarterPlayer.StarterPlayerScripts.Controllers:Clone()
	for _, d in controllers:GetDescendants() do
		if d:IsA("ModuleScript") then d.Source = patch(d.Source) end
	end
	controllers.Parent = fake
	fake.Parent = StarterGui
	local run = { Player = fake, Gui = gui, Net = require(fake.Net), Profile = require(fake.ClientProfile), Sfx = require(fake.Silent), Errors = {} }
	for _, name in names do
		run[name] = require(controllers[name])
		run[name].Init()
	end
	for _, name in names do
		task.spawn(function()
			local ok, err = xpcall(run[name].Start, debug.traceback)
			if not ok then table.insert(run.Errors, name .. ": " .. err) end
		end)
	end
	run.HUD = run.HUDController
	run.Profile._init(profile or H.Profile())
	task.wait(0.2)
	return run
end

return H
