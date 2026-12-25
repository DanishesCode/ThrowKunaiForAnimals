--!nocheck
-- StarterGui.SpectateGui (the bar), SpectateMirror (the watched player's screen) and the WATCH tab of AdminMetricsGui.
-- Edit Mode only. Safe to run again: it replaces its own pieces and nothing else.
local K = require(script.Parent.Kit)
local new, text = K.new, K.text
local o2, s2 = UDim2.fromOffset, UDim2.fromScale
local M = {}

function M.Bar()
	local gui = K.gui("SpectateGui", 61)
	local root = K.root(gui, "Root")
	local bar = K.chip("Bar", { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 6), Size = o2(860, 72), Active = true, BackgroundColor3 = K.PANEL, Parent = root, T = { Size = o2(456, 142) } }, {}, 0.05)
	K.button("PrevButton", "<", "Blue", { Position = o2(8, 8), Size = o2(56, 58), Parent = bar }, { size = 30, plain = true })
	K.button("NextButton", ">", "Blue", { Position = o2(68, 8), Size = o2(56, 58), Parent = bar }, { size = 30, plain = true })
	text("PlayerName", "Player", 24, { Position = o2(136, 7), Size = o2(320, 28), TextXAlignment = K.LEFT, TextColor3 = K.GOLD, Parent = bar })
	text("Info", "", 16, { Position = o2(136, 35), Size = o2(320, 34), TextXAlignment = K.LEFT, TextYAlignment = K.TOP, TextWrapped = true, TextTruncate = Enum.TextTruncate.AtEnd, Parent = bar })
	local buttons = new("Frame", "Buttons", { Position = o2(464, 8), Size = o2(388, 58), Parent = bar, T = { Position = o2(8, 76), Size = o2(440, 58) } }, { K.list("X", 8) })
	K.button("ViewButton", "THEIR VIEW", "Blue", { LayoutOrder = 1, Size = UDim2.new(0.4, -6, 0, 58), Parent = buttons }, { size = 20, plain = true })
	K.button("ScreenButton", "UI: ON", "Green", { LayoutOrder = 2, Size = UDim2.new(0.3, -5, 0, 58), Parent = buttons }, { size = 20, plain = true })
	K.button("StopButton", "STOP", "Red", { LayoutOrder = 3, Size = UDim2.new(0.3, -5, 0, 58), Parent = buttons }, { size = 20, plain = true })
	gui.Parent = game.StarterGui

	local mirror = K.gui("SpectateMirror", 60, "None")
	new("Frame", "Screen", { AnchorPoint = Vector2.new(0.5, 0.5), Position = s2(0.5, 0.5), Size = o2(1280, 720), ClipsDescendants = true, Parent = mirror }, { new("UIScale", "Fit") })
	mirror.Parent = game.StarterGui
end

function M.Tab()
	local gui = game.StarterGui.AdminMetricsGui
	local body = gui.Main.Body
	local tabs = body.Tabs
	for _, old in { tabs:FindFirstChild("WatchTab"), body:FindFirstChild("WatchList"), gui.Templates:FindFirstChild("PlayerRow") } do
		old:Destroy()
	end
	K.button("WatchTab", "WATCH", "Grey", { LayoutOrder = 3, Size = UDim2.new(1 / 3, -6, 0, 57), Parent = tabs }, { size = 22, plain = true })
	for i, name in { "TestTab", "MetricsTab" } do
		tabs[name].Size, tabs[name].LayoutOrder = UDim2.new(1 / 3, -6, 0, 57), i
	end
	local list = K.scroll("WatchList", "Y", { Position = o2(6, 74), Size = UDim2.new(1, -12, 1, -80), Visible = false, Parent = body }, K.list("Y", 8), K.pad(12, 8, 14, 14))
	text("Empty", "Nobody else is in this server.", 20, { Size = UDim2.new(1, 0, 0, 44), TextColor3 = K.MUTED, Parent = list })
	local row = K.chip("PlayerRow", { Size = UDim2.new(1, 0, 0, 84), BackgroundColor3 = K.CARD, Visible = false, Parent = gui.Templates }, {
		text("PlayerName", "Player", 24, { Position = o2(14, 6), Size = UDim2.new(1, -168, 0, 28), TextXAlignment = K.LEFT, TextColor3 = K.GOLD }),
		text("Info", "", 16, { Position = o2(14, 35), Size = UDim2.new(1, -168, 0, 44), TextXAlignment = K.LEFT, TextYAlignment = K.TOP, TextWrapped = true, TextTruncate = Enum.TextTruncate.AtEnd }),
	}, 0)
	K.button("WatchButton", "WATCH", "Green", { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -10, 0.5, 0), Size = o2(132, 60), Parent = row }, { size = 22, plain = true })
end

return M
