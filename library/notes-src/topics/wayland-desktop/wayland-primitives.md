# Core Wayland Protocols & Portals

::figure wayland-scanout

Hyprland is superseded for active implementation; MangoWM and Niri are the two approved compositor candidates.

- **`xdg-shell`**: standard surface lifecycle for application windows (toplevels and popups).
- **`wlr-layer-shell`**: anchors panels, overlays, notification toasts, and lock/command menus (`keyboard_interactivity`: `none`, `on_demand`, or `exclusive`).
- **`xdg-desktop-portal`**: mediates screen sharing, file pickers, and URI opening across portals (`xdg-desktop-portal-wlr` / `xdg-desktop-portal-gnome` + `xdg-desktop-portal-gtk`).
- **`wl-clipboard`**: `wl-copy` and `wl-paste` for terminal (`foot`, `tmux`) and browser clipboard integration.
- **`seatd`**: lightweight seat management daemon without heavier session-manager overhead.
