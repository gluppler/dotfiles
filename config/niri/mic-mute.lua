Core.require_api("default-nodes", "mixer", function(defaults, mixer)
  local inputs = ObjectManager {
    Interest {
      type = "node",
      Constraint { "media.class", "in-list", "Audio/Source", "Audio/Source/Virtual", type = "pw-global" }
    }
  }
  inputs:connect("installed", function()
    local id = defaults:call("get-default-node", "Audio/Source")
    local node = inputs:lookup {
      type = "node",
      Constraint { "bound-id", "=", id, type = "gobject" }
    }
    local volume = node and mixer:call("get-volume", id)
    if volume and type(volume.mute) == "boolean" and mixer:call("set-volume", id, { mute = not volume.mute }) then
      Core.sync(function() Core.quit() end)
    else
      Core.quit()
    end
  end)
  inputs:activate()
end)
