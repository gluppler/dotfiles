local run = assert(loadfile(arg[1]))

local function check(class, bound, volume, expected, reject)
  local writes, quits, syncs = 0, 0, 0
  local function call(_, method, target, value)
    if method == "get-default-node" then
      assert(target == "Audio/Source")
      return 17
    end
    assert(target == 17)
    if method == "get-volume" then return volume end
    assert(method == "set-volume" and value.mute == expected)
    for key in pairs(value) do assert(key == "mute") end
    writes = writes + 1
    return not reject
  end
  Core = {
    require_api = function(a, b, ready)
      assert(a == "default-nodes" and b == "mixer")
      ready({call = call}, {call = call})
    end,
    sync = function(done) syncs = syncs + 1; done() end,
    quit = function() quits = quits + 1 end
  }
  function Constraint(c) return c end
  function Interest(i) return i end
  function ObjectManager(filters)
    local media = filters[1][1]
    assert(filters[1].type == "node" and media.type == "pw-global")
    assert(media[1] == "media.class" and media[2] == "in-list")
    local inputs = {}
    function inputs:connect(signal, callback)
      assert(signal == "installed")
      self.installed = callback
    end
    function inputs:activate() self:installed() end
    function inputs:lookup(filter)
      local id = filter[1]
      assert(filter.type == "node" and id.type == "gobject" and id[1] == "bound-id" and id[2] == "=")
      for index = 3, #media do
        if media[index] == class and id[3] == bound then return {} end
      end
    end
    return inputs
  end
  run()
  assert(writes == (expected == nil and 0 or 1))
  assert(quits == 1 and syncs == (reject and 0 or writes))
end

check("Audio/Source", 17, {mute = false}, true)
check("Audio/Source/Virtual", 17, {mute = true}, false)
check("Audio/Source", 17, {mute = false}, true, true)
check("Audio/Source", 17, {})
check("Audio/Source", 17, nil)
check("Audio/Source", 19, {mute = false})
for _, class in ipairs({"Audio/Sink", "Audio/Duplex", "Stream/Input/Audio", "Video/Source"}) do
  check(class, 17, {mute = false})
end
