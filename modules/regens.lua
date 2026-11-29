-- REGENS: documented Sider 7 overlay API only. No executable patches.
-- Edit content/regens/pairs.txt to change the catalogue.
local m = {}
local root, config, pairs_list = nil, {}, {}
local selected, detail = 1, false
local intro_started, intro_done = nil, false
local pad_state = {}
local poster_paths, intro_paths = {}, {}
local fallback

local function trim(s) return (s:gsub("^%s+", ""):gsub("%s+$", "")) end
local function exists(path)
    local f = io.open(path, "rb")
    if f then f:close(); return true end
    return false
end
local function read_config()
    local f = io.open(root .. "pairs.txt", "r")
    if not f then
        log("regens: missing content/regens/pairs.txt")
        config.intro_seconds, config.image_width = 0, 0.4
        return
    end
    for line in f:lines() do
        line = trim(line:gsub("\r$", ""))
        if line ~= "" and line:sub(1, 1) ~= "#" then
            local key, value = line:match("^([%w_]+)%s*=%s*(.-)%s*$")
            if key == "pair" then
                local fields = {}
                for item in (value .. "|"):gmatch("(.-)|") do fields[#fields + 1] = trim(item) end
                -- Restrict the filename to a simple PNG to avoid accidental traversal.
                if #fields == 6 and fields[1] ~= "" and fields[2] ~= "" and fields[3]:match("^[%w_-]+%.png$") then
                    pairs_list[#pairs_list + 1] = fields
                else
                    log("regens: ignored invalid pair: " .. line)
                end
            elseif key == "intro_seconds" or key == "image_width" then
                config[key] = tonumber(value)
            end
        end
    end
    f:close()
    config.intro_seconds = math.floor(math.max(0, math.min(30, config.intro_seconds or 7)))
    config.image_width = math.max(0.1, math.min(0.8, config.image_width or 0.4))
end
local function move(delta)
    if #pairs_list == 0 then return end
    selected = ((selected - 1 + delta) % #pairs_list) + 1
    detail = false
end
local function action(name)
    if not intro_done then intro_done = true; return end
    if name == "left" then move(-1)
    elseif name == "right" then move(1)
    elseif name == "open" and #pairs_list > 0 then detail = true
    elseif name == "back" then detail = false end
end
function m.key_down(ctx, key)
    if not intro_done then intro_done = true; return end
    if key == 0x25 or key == 0x26 then action("left")
    elseif key == 0x27 or key == 0x28 then action("right")
    elseif key == 0x0d then action("open")
    elseif key == 0x08 or key == 0x1b then action("back") end
end
function m.gamepad_input(ctx, inputs)
    -- Inputs are changes, not a full snapshot. Trigger only new presses/deflections.
    local key_action = { A = "open", B = "back", LB = "left", RB = "right" }
    local order = { "A", "B", "LB", "RB", "DPAD", "LSx", "LSy" }
    local chosen, skip = nil, false
    for _, name in ipairs(order) do
        local v = inputs[name]
        if v ~= nil then
            local old = pad_state[name] or 0
            pad_state[name] = v
            if v ~= 0 and v ~= old then
                skip = true
                if not chosen then
                    if key_action[name] and v == 1 then chosen = key_action[name]
                    elseif name == "DPAD" then
                        if v == 4 or v == 5 then chosen = "left"
                        elseif v == 8 or v == 10 then chosen = "right"
                        elseif v == 1 then chosen = "left"
                        elseif v == 2 then chosen = "right" end
                    elseif name == "LSx" then chosen = v < 0 and "left" or "right"
                    elseif name == "LSy" then chosen = v > 0 and "left" or "right" end
                end
            end
        end
    end
    -- Any other newly pressed button or moved stick also skips the intro.
    for name, v in pairs(inputs) do
        if pad_state[name] == nil then
            pad_state[name] = v
            if v ~= 0 then skip = true end
        elseif name ~= "A" and name ~= "B" and name ~= "LB" and name ~= "RB" and name ~= "DPAD" and name ~= "LSx" and name ~= "LSy" then
            local old = pad_state[name]; pad_state[name] = v
            if v ~= 0 and v ~= old then skip = true end
        end
    end
    if not intro_done and skip then intro_done = true; return end
    if chosen then action(chosen) end
end
function m.overlay_on(ctx)
    local opts = { image_width = config.image_width or 0.4, image_aspect_ratio = 16 / 9 }
    -- Per-module colors are supported in Sider 7.4; older versions ignore them.
    opts.text_color = "E8D09AFF"
    opts.background_color = "10100EF0"
    opts.image_alpha = 1.0
    opts.location = "top"
    if not intro_done then
        if not intro_started then intro_started = os.time() end
        local elapsed = math.max(0, os.time() - intro_started)
        if elapsed < config.intro_seconds then
            local frame = math.min(7, math.floor(elapsed * 7 / config.intro_seconds) + 1)
            return "FL27  /  REGENS\n\nTHE GAME REMEMBERS\n\nPress any key or button to skip.", intro_paths[frame] or fallback, opts
        end
        intro_done = true
    end
    if #pairs_list == 0 then
        return "FL27 / REGENS\n\nNo valid pairs found. Check content/regens/pairs.txt and sider.log.", fallback, opts
    end
    local p = pairs_list[selected]
    local prev = pairs_list[((selected - 2) % #pairs_list) + 1]
    local next_pair = pairs_list[(selected % #pairs_list) + 1]
    local text
    if detail then
        text = string.format("FL27 / REGENS     %02d / %02d\n\n%s\n     INSPIRED BY\n%s\n\n%s\n\nSTYLE COMPARISON (EDITORIAL)\n%s\n%s\n\n[Backspace / B] Back    [arrows / D-pad] Browse", selected, #pairs_list, p[1], p[2], p[4], p[5], p[6])
    else
        text = string.format("FL27 / REGENS     %02d / %02d\n\nTHE GAME REMEMBERS\n\n<  %s\n\n>  %s\n    INSPIRED BY %s\n\n   %s  >\n\n[Left / Right] Browse    [Enter / A] Details\n[Space] Close overlay", selected, #pairs_list, prev[1], p[1], p[2], next_pair[1])
    end
    return text, poster_paths[selected] or fallback, opts
end
function m.init(ctx)
    root = ctx.sider_dir .. "content\\regens\\"
    read_config()
    local default = root .. "cards\\placeholder.png"
    if exists(default) then fallback = default else log("regens: placeholder.png missing; text-only fallback") end
    for i, pair in ipairs(pairs_list) do
        local path = root .. "cards\\" .. pair[3]
        if exists(path) then poster_paths[i] = path else log("regens: missing card " .. path) end
    end
    for i = 1, 7 do
        local path = root .. "intro\\" .. string.format("%03d.png", i)
        if exists(path) then intro_paths[i] = path else log("regens: missing intro frame " .. path) end
    end
    if config.intro_seconds == 0 then intro_done = true end
    ctx.register("overlay_on", m.overlay_on)
    ctx.register("key_down", m.key_down)
    ctx.register("gamepad_input", m.gamepad_input)
    log("regens: ready; " .. #pairs_list .. " pairs")
end
return m
