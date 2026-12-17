{ config, lib, pkgs, khPalette, ... }:

let
  cursorPackage = pkgs.callPackage ./menu-glove-cursor.nix { };
  sound = {
    event-sounds = false;
    theme-name = "kingdom-hearts";
  };
  gtkSound = {
    gtk-enable-event-sounds = sound.event-sounds;
    gtk-sound-theme-name = sound.theme-name;
  };

  gtk3Colors = ''
    @define-color window_bg_color ${khPalette.surface0};
    @define-color window_fg_color ${khPalette.textPrimary};
    @define-color view_bg_color ${khPalette.surface1};
    @define-color view_fg_color ${khPalette.textPrimary};
    @define-color headerbar_bg_color ${khPalette.surface1};
    @define-color headerbar_fg_color ${khPalette.textHighlight};
    @define-color accent_bg_color ${khPalette.accentGold};
    @define-color accent_fg_color ${khPalette.surface0};
    @define-color borders ${khPalette.border};
  '';
  gtk4Colors = ''
    :root {
      --window-bg-color: ${khPalette.surface0};
      --window-fg-color: ${khPalette.textPrimary};
      --view-bg-color: ${khPalette.surface1};
      --view-fg-color: ${khPalette.textPrimary};
      --headerbar-bg-color: ${khPalette.surface1};
      --headerbar-backdrop-color: ${khPalette.surface1};
      --headerbar-fg-color: ${khPalette.textHighlight};
      --accent-bg-color: ${khPalette.accentGold};
      --accent-fg-color: ${khPalette.surface0};
      --border-color: ${khPalette.border};
    }
  '';
  gtkCss = ''
    window, dialog, messagedialog {
      background-color: ${khPalette.surface0};
      color: ${khPalette.textPrimary};
    }
    headerbar, popover, menu {
      background-color: ${khPalette.surface1};
      color: ${khPalette.textPrimary};
      border-color: ${khPalette.border};
    }
    selection, row:selected, menuitem:hover {
      background-color: ${khPalette.surface3};
      color: ${khPalette.textHighlight};
    }
  '';
  qtQss = ''
    QWidget {
      background-color: ${khPalette.surface0};
      color: ${khPalette.textPrimary};
      selection-background-color: ${khPalette.surface3};
      selection-color: ${khPalette.textHighlight};
    }
    QMenuBar, QMenu, QStatusBar, QToolBar {
      background-color: ${khPalette.surface1};
      color: ${khPalette.textPrimary};
      border: 1px solid ${khPalette.border};
    }
    QPushButton, QLineEdit, QComboBox {
      background-color: ${khPalette.surface2};
      color: ${khPalette.textPrimary};
      border: 1px solid ${khPalette.border};
      border-radius: ${toString khPalette.radius}px;
      padding: 4px 8px;
    }
    QPushButton:focus, QLineEdit:focus {
      border-color: ${khPalette.accentGold};
    }
  '';
  lwUserChrome = ''
    :root {
      --lwt-accent-color: ${khPalette.surface0} !important;
      --lwt-text-color: ${khPalette.textPrimary} !important;
      --toolbar-background-color: ${khPalette.surface1} !important;
      --toolbar-text-color: ${khPalette.textPrimary} !important;
      --tab-background-color-selected: ${khPalette.surface2} !important;
      --tab-border-color-selected: ${khPalette.accentGold} !important;
      --tab-text-color-selected: ${khPalette.textHighlight} !important;
    }
    #navigator-toolbox, #urlbar-input, .tab-content {
      font-family: "${khPalette.fontData}", "Datascape JP", sans-serif !important;
    }
    #navigator-toolbox {
      background-color: ${khPalette.surface0} !important;
      border-bottom: 1px solid ${khPalette.border} !important;
    }
  '';
  lwUserContent = ''
    @-moz-document url-prefix("https://music.youtube.com/") {
      ytmusic-playlist-shelf-renderer ytmusic-responsive-list-item-renderer[draggable="true"],
      ytmusic-player-queue-item:not([is-automix], [draggable="false"]) {
        &, & .ytmusic-reorder-handle {
          cursor: grab !important;
        }
        &:is(:active, .yt-drag-active) {
          &, & .ytmusic-reorder-handle {
            cursor: grabbing !important;
          }
        }
      }
      body > :is(ytmusic-responsive-list-item-renderer, ytmusic-player-queue-item):is([style*="cursor: move"], [style*="cursor:move"]) {
        cursor: grabbing !important;
      }
    }
    @-moz-document url("about:home"), url("about:newtab"), url("about:blank") {
      body {
        background-color: ${khPalette.surface0} !important;
        color: ${khPalette.textPrimary} !important;
        font-family: "${khPalette.fontData}", "Datascape JP", sans-serif !important;
      }
      a, button {
        color: ${khPalette.textHighlight} !important;
      }
    }
  '';
in
{
  dconf.settings."org/gnome/desktop/sound" = sound;
  home.activation.reloadSessionBus = lib.hm.dag.entryBetween [ "dconfSettings" ] [ "writeBoundary" ] ''
    if [[ -v DBUS_SESSION_BUS_ADDRESS ]]; then
      run ${pkgs.dbus}/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ReloadConfig > /dev/null || true
    fi
  '';

  gtk = {
    enable = true;
    font = {
      name = khPalette.fontUi;
      size = 10;
    };
    gtk3 = {
      colorScheme = "dark";
      extraConfig = gtkSound;
      extraCss = gtk3Colors + gtkCss;
    };
    gtk4 = {
      extraConfig = gtkSound // {
        gtk-interface-color-scheme = "dark";
      };
      extraCss = gtk4Colors + gtkCss;
    };
  };

  home.packages = [ pkgs.bibata-cursors ];

  home.pointerCursor = {
    enable = true;
    package = cursorPackage;
    name = cursorPackage.themeName;
    inherit (cursorPackage) size;
    gtk.enable = true;
    x11.enable = true;
  };

  qt.enable = true;

  xdg.configFile."kingdom-hearts/qt.qss".text = qtQss;

  programs.librewolf = {
    settings."toolkit.legacyUserProfileCustomizations.stylesheets" = true;
    profiles.default = {
      id = 0;
      isDefault = true;
      userChrome = lwUserChrome;
      userContent = lwUserContent;
    };
  };
}
