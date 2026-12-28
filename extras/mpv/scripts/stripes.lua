-- Control bar for mpv. On the Starchy theme the progress bar runs through the
-- five stripe colours from left to right; on any other Omarchy theme it is that theme's accent colour.
local CUR = (os.getenv("STRIPES_THEME_DIR") or os.getenv("HOME") .. "/.local/state/omarchy/current") .. "/"
local STRIPES = { "304c7a", "6a92cf", "d7a64b", "e06236", "c82337" }
local HIDE_AFTER = 1.5

local ov = mp.create_osd_overlay("ass-events")
local colours, accent = STRIPES, "d7a64b"
local shown, hide_at, drag, mouse, zones = false, 0, false, { x = -1, y = -1 }, {}

local function slurp(p)
  local f = io.open(p, "r"); if not f then return "" end
  local s = f:read("*a"); f:close(); return s
end

local function load_theme()
  accent = slurp(CUR .. "theme/colors.toml"):match('accent%s*=%s*"#(%x%x%x%x%x%x)') or "d7a64b"
  colours = slurp(CUR .. "theme.name"):lower():match("^%s*starchy%s*$") and STRIPES or { accent }
end

local function bgr(c) return c:sub(5, 6) .. c:sub(3, 4) .. c:sub(1, 2) end
local function clock(t)
  t = math.max(0, math.floor(t or 0))
  local h, m, s = math.floor(t / 3600), math.floor(t / 60) % 60, t % 60
  return h > 0 and ("%d:%02d:%02d"):format(h, m, s) or ("%02d:%02d"):format(m, s)
end

local out
local function shape(c, path, alpha)
  out[#out + 1] = ("{\\an7\\pos(0,0)\\bord0\\shad0\\1c&H%s&\\1a&H%s&\\p1}%s{\\p0}"):format(bgr(c), alpha or "00", path)
end
local function poly(c, pts, alpha)
  local p = {}
  for i = 1, #pts, 2 do p[#p + 1] = ("%s %.1f %.1f"):format(i == 1 and "m" or "l", pts[i], pts[i + 1]) end
  shape(c, table.concat(p, " "), alpha)
end
local function rect(c, a, b, x, y, alpha) poly(c, { a, b, x, b, x, y, a, y }, alpha) end
local function text(c, an, x, y, size, s, clip)
  s = s:gsub("\\", "\\\239\187\191"):gsub("{", "\\{"):gsub("\n", " ")
  out[#out + 1] = ("{\\an%d\\pos(%.1f,%.1f)\\bord0\\shad0\\q2\\fs%.1f\\1c&H%s&%s}%s"):format(an, x, y, size, bgr(c), clip or "", s)
end

local function render()
  local w, h = mp.get_osd_size()
  if not shown or not w or w < 1 then ov:remove(); return end
  local u = (mp.get_property_number("display-hidpi-scale", 1)) * math.min(1, math.max(.6, h / 400))
  local dur, pos = mp.get_property_number("duration", 0), mp.get_property_number("time-pos", 0)
  local pad, btn = 22 * u, 34 * u
  local by = h - pad - btn                       -- top of the button row
  local bh = 6 * u
  local x0, x1, y0 = pad, w - pad, by - 16 * u - bh
  local frac = drag or (dur > 0 and pos / dur or 0)
  frac = math.min(1, math.max(0, frac)); local px = x0 + (x1 - x0) * frac
  out = {}

  -- Shade behind the controls and the title, so they read over any video.
  for i = 0, 7 do
    rect("070708", 0, y0 - 24 * u + i * 6 * u, w, y0 - 18 * u + i * 6 * u, ("%02X"):format(230 - i * 22))
  end
  rect("070708", 0, y0 + 24 * u, w, h, "38")
  text("f4f5f7", 7, pad, pad * .8, 17 * u, mp.get_property("media-title", ""), ("\\clip(0,0,%d,%d)"):format(w - pad, h))

  -- One bar in equal colour sections: bright up to now, faint for what's left.
  local seg = (x1 - x0) / #colours
  rect("26282e", x0, y0, x1, y0 + bh)
  for i, c in ipairs(colours) do
    local a, b = x0 + (i - 1) * seg, x0 + i * seg
    if #colours > 1 then rect(c, a, y0, b, y0 + bh, "A8") end
    if px > a then rect(c, a, y0, math.min(px, b), y0 + bh) end
  end
  local cy, r, k = y0 + bh / 2, 13 * u, 2.4 * u  -- the four-point star
  poly("f4f5f7", { px, cy - r, px + k, cy - k, px + r, cy, px + k, cy + k, px, cy + r, px - k, cy + k, px - r, cy, px - k, cy - k })

  zones = { bar = { x0, y0 - 9 * u, x1, y0 + bh + 9 * u } }
  local mid = by + btn / 2
  -- Play / pause
  zones.play = { x0, by, x0 + btn, by + btn }
  rect(accent, x0, by, x0 + btn, by + btn)
  local cx = x0 + btn / 2
  if mp.get_property_bool("pause") or mp.get_property_bool("eof-reached") then
    poly("070708", { cx - 5 * u, mid - 8 * u, cx + 8 * u, mid, cx - 5 * u, mid + 8 * u })
  else
    rect("070708", cx - 6 * u, mid - 8 * u, cx - 2 * u, mid + 8 * u); rect("070708", cx + 2 * u, mid - 8 * u, cx + 6 * u, mid + 8 * u)
  end
  -- Mute
  local sx = x0 + btn + 16 * u
  zones.mute = { sx - 6 * u, by, sx + 26 * u, by + btn }
  local mute = mp.get_property_bool("mute"); local vc = mute and "7c7f88" or "e6e7ea"
  poly(vc, { sx, mid - 3 * u, sx + 4 * u, mid - 3 * u, sx + 10 * u, mid - 8 * u, sx + 10 * u, mid + 8 * u, sx + 4 * u, mid + 3 * u, sx, mid + 3 * u })
  if not mute then rect(vc, sx + 13 * u, mid - 4 * u, sx + 15 * u, mid + 4 * u); rect(vc, sx + 17 * u, mid - 7 * u, sx + 19 * u, mid + 7 * u) end
  text("e6e7ea", 4, sx + 34 * u, mid, 14 * u, clock(drag and drag * dur or pos) .. "  /  " .. clock(dur))
  -- Full screen
  local f, a, t = 8 * u, 5 * u, 2 * u; local fx = x1 - f
  zones.full = { x1 - btn, by, x1, by + btn }
  for _, s in ipairs({ { -1, -1 }, { 1, -1 }, { -1, 1 }, { 1, 1 } }) do
    local ex, ey = fx + s[1] * f, mid + s[2] * f
    rect("e6e7ea", ex, ey, ex - s[1] * a, ey - s[2] * t); rect("e6e7ea", ex, ey, ex - s[1] * t, ey - s[2] * a)
  end
  -- Time under the pointer
  local b = zones.bar
  if dur > 0 and mouse.x >= b[1] and mouse.x <= b[3] and mouse.y >= b[2] and mouse.y <= b[4] then
    text("f4f5f7", 2, math.min(x1 - 20 * u, math.max(x0 + 20 * u, mouse.x)), y0 - 14 * u, 13 * u, clock((mouse.x - x0) / (x1 - x0) * dur))
  end

  mp.set_mouse_area(0, y0 - 9 * u, w, h, "stripes")
  ov.res_x, ov.res_y, ov.data = w, h, table.concat(out, "\n"); ov:update()
end

local tick
local function show()
  if not shown then load_theme(); shown = true; mp.enable_key_bindings("stripes"); tick:resume() end
  hide_at = mp.get_time() + HIDE_AFTER; render()
end
tick = mp.add_periodic_timer(1 / 30, function()
  if not drag and not mp.get_property_bool("pause") and mp.get_time() > hide_at then
    shown = false; tick:stop(); mp.disable_key_bindings("stripes")
  end
  render()
end)
tick:stop()

local function bar_frac() local b = zones.bar; return math.min(1, math.max(0, (mouse.x - b[1]) / (b[3] - b[1]))) end
local function seek(exact)
  local d = mp.get_property_number("duration", 0)
  if d > 0 then mp.commandv("seek", drag * d, "absolute", exact and "exact" or "keyframes") end
end
local function hit(z) return z and mouse.x >= z[1] and mouse.x <= z[3] and mouse.y >= z[2] and mouse.y <= z[4] end
local function press()
  mouse = mp.get_property_native("mouse-pos") or mouse
  if hit(zones.bar) then drag = bar_frac(); seek(false)
  elseif hit(zones.play) then mp.commandv("cycle", "pause")
  elseif hit(zones.mute) then mp.commandv("cycle", "mute")
  elseif hit(zones.full) then mp.commandv("cycle", "fullscreen") end
  show()
end
local function release() if drag then seek(true); drag = false; show() end end
mp.set_key_bindings({
  { "mbtn_left", function() press(); release() end, press, release },
  { "mbtn_left_dbl", "ignore" },
}, "stripes", "force")

mp.observe_property("mouse-pos", "native", function(_, m)
  if not m or (m.x == mouse.x and m.y == mouse.y) then return end
  local first = mouse.x == -1; mouse = m
  if drag then drag = bar_frac(); seek(false) end
  if m.hover and not first then show() end
end)
mp.observe_property("pause", "bool", function(_, p) if p ~= nil and mp.get_property("path") then show() end end)
mp.register_event("seek", show)
mp.register_event("file-loaded", show)
