--!nocheck
-- Style kit for the Edit Mode UI builders. Never used at runtime.
-- K.new props: any property, plus Attr = { attributes }, S = { overrides on short phones }, T = { overrides upright }.
local Icons = require(game.ReplicatedStorage.Shared.IconRegistry:Clone())
local rgb = Color3.fromRGB
local o2, s2 = UDim2.fromOffset, UDim2.fromScale

local K = { Icons = Icons }
K.INK = rgb(20, 17, 34)
K.WHITE = rgb(255, 255, 255)
K.PANEL = rgb(36, 40, 50)
K.WELL = rgb(24, 26, 34)
K.CARD = rgb(46, 50, 64)
K.MUTED = rgb(186, 194, 214)
K.GOLD = rgb(255, 214, 82)
K.MONEY = rgb(122, 240, 96)
K.RED = rgb(255, 98, 98)
K.FONT = Font.new("rbxasset://fonts/families/FredokaOne.json")
K.Theme = {
	Green = { rgb(134, 244, 96), rgb(56, 208, 40) },
	Blue = { rgb(122, 204, 255), rgb(42, 142, 238) },
	Purple = { rgb(174, 108, 255), rgb(102, 46, 224) },
	Red = { rgb(255, 104, 100), rgb(224, 42, 50) },
	Cyan = { rgb(86, 226, 226), rgb(18, 164, 184) },
	Gold = { rgb(255, 222, 106), rgb(244, 162, 30) },
}

function K.new(class, name, props, children)
	props = props or {}
	local i = Instance.new(class)
	i.Name = name
	if i:IsA("GuiObject") then
		i.BorderSizePixel = 0
		if props.BackgroundColor3 == nil then
			i.BackgroundTransparency = 1
		end
	end
	for k, v in props do
		if k ~= "Attr" and k ~= "S" and k ~= "T" and k ~= "Parent" then
			i[k] = v
		end
	end
	for k, v in props.Attr or {} do
		i:SetAttribute(k, v)
	end
	for _, mode in { "S", "T" } do
		for k, v in props[mode] or {} do
			i:SetAttribute("W_" .. k, i[k])
			i:SetAttribute(mode .. "_" .. k, v)
			i:AddTag("Responsive")
		end
	end
	for _, c in children or {} do
		c.Parent = i
	end
	i.Parent = props.Parent
	return i
end
local new = K.new

function K.corner(px)
	return new("UICorner", "Corner", { CornerRadius = UDim.new(0, px) })
end

function K.round()
	return new("UICorner", "Corner", { CornerRadius = UDim.new(1, 0) })
end

function K.border(thickness, color)
	return new("UIStroke", "Border", {
		Thickness = thickness or 3,
		Color = color or K.INK,
		LineJoinMode = Enum.LineJoinMode.Round,
		ApplyStrokeMode = Enum.ApplyStrokeMode.Border,
	})
end

function K.grad(top, bottom, rotation)
	return new("UIGradient", "Gradient", { Rotation = rotation or 90, Color = ColorSequence.new(top, bottom) })
end

function K.pad(l, t, r, b)
	return new("UIPadding", "Padding", {
		PaddingLeft = UDim.new(0, l),
		PaddingTop = UDim.new(0, t or l),
		PaddingRight = UDim.new(0, r or l),
		PaddingBottom = UDim.new(0, b or t or l),
	})
end

function K.list(dir, gap, h, v, props)
	props = props or {}
	props.FillDirection = if dir == "X" then Enum.FillDirection.Horizontal else Enum.FillDirection.Vertical
	props.Padding = UDim.new(0, gap or 8)
	props.SortOrder = Enum.SortOrder.LayoutOrder
	props.HorizontalAlignment = Enum.HorizontalAlignment[h or "Left"]
	props.VerticalAlignment = Enum.VerticalAlignment[v or "Top"]
	return new("UIListLayout", "List", props)
end

function K.grid(cell, gap, props)
	props = props or {}
	props.CellSize = cell
	props.CellPadding = o2(gap or 8, gap or 8)
	props.SortOrder = Enum.SortOrder.LayoutOrder
	return new("UIGridLayout", "Grid", props)
end

-- Outlined Fredoka text. Fit = true shrinks long text (never under 12 drawn px).
function K.text(name, text, size, props)
	props = props or {}
	local fit, outline = props.Fit, props.Outline
	props.Fit, props.Outline = nil, nil
	props.Text = text
	props.TextSize = size
	props.FontFace = K.FONT
	props.TextColor3 = props.TextColor3 or K.WHITE
	props.Size = props.Size or s2(1, 1)
	if props.TextTruncate == nil and not props.TextWrapped and not props.AutomaticSize then
		props.TextTruncate = Enum.TextTruncate.AtEnd
	end
	local t = new("TextLabel", name, props)
	if outline ~= 0 then
		new("UIStroke", "Outline", {
			StrokeSizingMode = Enum.StrokeSizingMode.ScaledSize,
			Thickness = outline or 0.085,
			Color = K.INK,
			LineJoinMode = Enum.LineJoinMode.Round,
			Parent = t,
		})
	end
	if fit then
		t.TextTruncate = Enum.TextTruncate.None
		t.TextScaled = true
		new("UITextSizeConstraint", "Limit", { MinTextSize = 12, MaxTextSize = size, Attr = { Size = size }, Parent = t }):AddTag("FitText")
	end
	return t
end

-- Icon with an emoji stand-in until its id exists.
function K.icon(name, key, props)
	props = props or {}
	if key == "Robux" then -- prices say R$, never the Robux logo
		local size = props.Size and props.Size.Y.Offset or 0
		return K.text(name, "R$", if size > 0 then size else 17, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = props.LayoutOrder or 0, Parent = props.Parent })
	end
	props.ScaleType = Enum.ScaleType.Fit
	props.Size = props.Size or o2(32, 32)
	local i = new("ImageLabel", name, props, {
		new("TextLabel", "Glyph", { Size = s2(1, 1), TextScaled = true, FontFace = K.FONT, TextColor3 = K.WHITE }),
	})
	Icons.Set(i, key)
	return i
end

-- The subtle brick-stud marks of the reference, as one cheap text label.
function K.studs(area, transparency, color)
	return new("TextLabel", "Studs", {
		Size = s2(1, 1),
		Text = string.rep("┘  ", math.clamp(math.ceil(area / 460), 12, 420)),
		TextSize = 17,
		LineHeight = 1.05,
		FontFace = K.FONT,
		TextColor3 = color or K.INK,
		TextTransparency = transparency or 0.84,
		TextWrapped = true,
		TextXAlignment = Enum.TextXAlignment.Left,
		TextYAlignment = Enum.TextYAlignment.Top,
	})
end

-- Two diagonal glass streaks.
function K.shine(strength, rotation)
	local on = 1 - (strength or 0.22)
	local n = NumberSequenceKeypoint.new
	return new("Frame", "Shine", { Size = s2(1, 1), BackgroundColor3 = K.WHITE }, {
		new("UIGradient", "Gradient", {
			Rotation = rotation or 24,
			Transparency = NumberSequence.new({
				n(0, 1), n(0.42, 1), n(0.421, on), n(0.5, on), n(0.501, 1), n(0.525, 1), n(0.526, on), n(0.55, on), n(0.551, 1), n(1, 1),
			}),
		}),
	})
end

-- Sunburst from a ray image that ships with every Roblox client (no upload needed).
function K.burst(size, transparency, count, color)
	count = count or 10
	local f = new("Frame", "Burst", { AnchorPoint = Vector2.new(0.5, 0.5), Position = s2(0.5, 0.5), Size = o2(size, size) })
	for i = 0, count - 1 do
		local a = i * 2 * math.pi / count
		new("ImageLabel", "Ray", {
			Image = "rbxasset://textures/ui/Emotes/Large/SelectedGradient.png",
			ImageColor3 = color or K.WHITE,
			ImageTransparency = transparency or 0.62,
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = s2(0.5 + math.cos(a) * 0.25, 0.5 + math.sin(a) * 0.25),
			Size = s2(0.5, 0.62 / count * 2),
			Rotation = math.deg(a),
			Parent = f,
		})
	end
	return f
end

-- Raised button: the button is the dark lip, Face the coloured front. o = { size, icon, iconSize, corner, plain }
function K.button(name, text, role, props, o)
	o = o or {}
	local c = Icons.Roles[role]
	local r = o.corner or 12
	props.BackgroundColor3 = c[3]
	props.Text = ""
	props.AutoButtonColor = false
	props.Attr = props.Attr or {}
	props.Attr.Role = role
	local b = new("TextButton", name, props, { K.corner(r), K.border(3) })
	local w = if props.Size.X.Scale > 0 then 300 else props.Size.X.Offset
	local h = if props.Size.Y.Scale > 0 then 80 else props.Size.Y.Offset
	local face = new("Frame", "Face", { Size = UDim2.new(1, 0, 1, -5), BackgroundColor3 = K.WHITE, Parent = b }, { K.corner(r), K.grad(c[1], c[2]) })
	if not o.plain then
		K.studs(w * h, 0.86).Parent = face
	end
	local size = o.size or 24
	if o.icon then
		new("Frame", "Row", { Size = s2(1, 1), Parent = face }, {
			K.list("X", 6, "Center", "Center"),
			K.icon("Icon", o.icon, { Size = o2(o.iconSize or size + 6, o.iconSize or size + 6), LayoutOrder = 1 }),
			K.text("Label", text, size, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 2 }),
		})
	elseif text ~= "" then
		K.text("Label", text, size, { Position = o2(6, 0), Size = UDim2.new(1, -12, 1, 0), Fit = true, Parent = face })
	end
	return b
end

-- Green Robux price button.
function K.robux(name, price, props, size)
	local b = K.button(name, tostring(price), "Green", props, { size = size or 24, icon = "Robux", iconSize = (size or 24) + 2 })
	return b
end

function K.gui(name, order, insets, enabled)
	-- The saved screens have parts that were added by hand later (MainHUD's Hotbar), so nothing is replaced unasked.
	assert(not game.StarterGui:FindFirstChild(name), name .. " exists: rename it first and compare")
	return new("ScreenGui", name, {
		DisplayOrder = order,
		ScreenInsets = Enum.ScreenInsets[insets or "CoreUISafeInsets"],
		SafeAreaCompatibility = Enum.SafeAreaCompatibility.None,
		ClipToDeviceSafeArea = false,
		ResetOnSpawn = false,
		ZIndexBehavior = Enum.ZIndexBehavior.Sibling,
		Enabled = enabled == true,
	})
end

-- Full-area root whose UIScale the Layout module drives; children are authored in 1280 x 720 design units.
function K.root(gui, name)
	local f = new("Frame", name or "Root", { Size = s2(1, 1), Attr = { HudRoot = true }, Parent = gui }, { new("UIScale", "DeviceScale") })
	f:AddTag("Responsive")
	return f
end

function K.templates(gui)
	return new("Folder", "Templates", { Parent = gui })
end

function K.dim(gui, transparency)
	return new("Frame", "Dim", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = s2(0.5, 0.5),
		Size = UDim2.new(1, 600, 1, 600),
		BackgroundColor3 = rgb(0, 0, 0),
		BackgroundTransparency = transparency or 0.45,
		Active = true,
		Parent = gui,
	})
end

-- Window with a coloured stud header. o = { theme, w, h, icon, tall = Vector2, short = Vector2 }. Returns main, body, header.
function K.window(parent, name, title, o)
	local t = K.Theme[o.theme]
	local main = new("Frame", name, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = s2(0.5, 0.5),
		Size = o2(o.w, o.h),
		BackgroundColor3 = K.PANEL,
		Active = true,
		SelectionGroup = true,
		SelectionBehaviorUp = Enum.SelectionBehavior.Stop,
		SelectionBehaviorDown = Enum.SelectionBehavior.Stop,
		SelectionBehaviorLeft = Enum.SelectionBehavior.Stop,
		SelectionBehaviorRight = Enum.SelectionBehavior.Stop,
		Attr = { DesignSize = Vector2.new(o.w, o.h), T_DesignSize = o.tall, S_DesignSize = o.short },
		Parent = parent,
	}, { K.corner(18), K.border(4), new("UIScale", "DeviceScale") })
	main:AddTag("Responsive")
	local header = new("Frame", "Header", { Size = UDim2.new(1, 0, 0, 68), BackgroundColor3 = K.WHITE, ClipsDescendants = true, Parent = main }, {
		new("UICorner", "Corner", {
			TopLeftRadius = UDim.new(0, 18), TopRightRadius = UDim.new(0, 18), BottomLeftRadius = UDim.new(0, 0), BottomRightRadius = UDim.new(0, 0),
		}),
		K.grad(t[1], t[2]),
		K.studs(o.w * 90, 0.86),
		K.shine(0.26),
		new("Frame", "Line", { AnchorPoint = Vector2.new(0, 1), Position = s2(0, 1), Size = UDim2.new(1, 0, 0, 4), BackgroundColor3 = K.INK }),
	})
	local x = 22
	if o.icon then
		K.icon("Icon", o.icon, { Position = o2(14, 7), Size = o2(50, 50), Parent = header })
		x = 74
	end
	K.text("Title", title, 32, { Position = o2(x, 0), Size = UDim2.new(1, -x - 74 - (o.reserve or 0), 1, -4), TextXAlignment = Enum.TextXAlignment.Left, Fit = true, Parent = header })
	K.button("CloseButton", "X", "Red", { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -7, 0.5, -2), Size = o2(56, 56), Parent = header }, { size = 30, plain = true })
	local body = new("Frame", "Body", { Position = o2(0, 68), Size = UDim2.new(1, 0, 1, -68), Parent = main })
	return main, body, header
end

function K.scroll(name, dir, props, layout, pad)
	local x = dir == "X"
	props.CanvasSize = UDim2.new()
	props.AutomaticCanvasSize = if x then Enum.AutomaticSize.X else Enum.AutomaticSize.Y
	props.ScrollingDirection = if x then Enum.ScrollingDirection.X else Enum.ScrollingDirection.Y
	props.ScrollBarThickness = 8
	props.ScrollBarImageColor3 = rgb(132, 140, 160)
	props.TopImage, props.MidImage, props.BottomImage = "rbxasset://textures/ui/InGameMenu/WhiteSquare.png", "rbxasset://textures/ui/InGameMenu/WhiteSquare.png", "rbxasset://textures/ui/InGameMenu/WhiteSquare.png"
	props.ElasticBehavior = Enum.ElasticBehavior.WhenScrollable
	return new("ScrollingFrame", name, props, { layout, pad or K.pad(8) })
end

-- Progress track with Fill and Label.
function K.bar(name, text, top, bottom, props, size)
	props.BackgroundColor3 = K.WELL
	return new("Frame", name, props, {
		K.round(),
		K.border(3),
		new("Frame", "Fill", { Size = s2(0, 1), BackgroundColor3 = K.WHITE }, { K.round(), K.grad(top, bottom) }),
		K.text("Label", text, size or 18, { Fit = true }),
	})
end

-- Dark rounded chip.
function K.chip(name, props, children, transparency)
	props.BackgroundColor3 = props.BackgroundColor3 or K.WELL
	props.BackgroundTransparency = transparency or 0.15
	local f = new("Frame", name, props, { K.corner(10), K.border(2.5) })
	for _, c in children or {} do
		c.Parent = f
	end
	return f
end

-- Gradient card. colors = { Top, Bottom }
function K.card(name, colors, props, o)
	o = o or {}
	props.BackgroundColor3 = K.WHITE
	props.ClipsDescendants = props.ClipsDescendants ~= false
	return new(props.Class or "Frame", name, (function()
		props.Class = nil
		return props
	end)(), {
		K.corner(o.corner or 14),
		K.border(o.border or 3),
		K.grad(colors.Top or colors[1], colors.Bottom or colors[2]),
		K.studs(o.area or 60000, 0.88),
		K.shine(0.14, 32),
	})
end

-- Small rounded label whose width follows its text.
function K.tag(name, text, color, props, size)
	props.AutomaticSize = Enum.AutomaticSize.X
	props.BackgroundColor3 = color
	return new("Frame", name, props, {
		K.round(),
		K.border(2.5),
		K.pad(12, 0),
		K.text("Label", text, size or 17, { Size = s2(0, 1), AutomaticSize = Enum.AutomaticSize.X }),
	})
end

K.UP = Vector2.new(0.5, 0)
K.MID = Vector2.new(0.5, 0.5)
K.LEFT = Enum.TextXAlignment.Left
K.RIGHT = Enum.TextXAlignment.Right
K.TOP = Enum.TextYAlignment.Top
return K
