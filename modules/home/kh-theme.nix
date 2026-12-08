{ config, lib, pkgs, khPalette, ... }:

let
  cursorPackage = pkgs.callPackage ../../theme/kingdom-hearts/menu-glove-cursor.nix { };

  gtkCss = ''
    @define-color window_bg_color ${khPalette.surface0};
    @define-color window_fg_color ${khPalette.textPrimary};
    @define-color view_bg_color ${khPalette.surface1};
    @define-color view_fg_color ${khPalette.textPrimary};
    @define-color headerbar_bg_color ${khPalette.surface1};
    @define-color headerbar_fg_color ${khPalette.textHighlight};
    @define-color accent_bg_color ${khPalette.accentGold};
    @define-color accent_fg_color ${khPalette.surface0};
    @define-color borders ${khPalette.border};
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
      --toolbar-bgcolor: ${khPalette.surface1} !important;
      --toolbar-color: ${khPalette.textPrimary} !important;
      --tab-selected-bgcolor: ${khPalette.surface2} !important;
      --tab-selected-textcolor: ${khPalette.textHighlight} !important;
    }
    #navigator-toolbox, #urlbar-input, .tab-content {
      font-family: "${khPalette.fontData}", "M PLUS 1 Code", sans-serif !important;
    }
    #navigator-toolbox {
      background-color: ${khPalette.surface0} !important;
      border-bottom: 1px solid ${khPalette.border} !important;
    }
    .tabbrowser-tab[selected="true"] .tab-background {
      background-color: ${khPalette.surface2} !important;
      border: 1px solid ${khPalette.accentGold} !important;
    }
  '';
  lwUserContent = ''
    @-moz-document url("about:home"), url("about:newtab"), url("about:blank") {
      body {
        background-color: ${khPalette.lightCanvas} !important;
        color: ${khPalette.lightTextActive} !important;
        font-family: "${khPalette.fontData}", "M PLUS 1 Code", sans-serif !important;
      }
      a, button {
        color: ${khPalette.lightTextActive} !important;
      }
    }
  '';
in
{
  gtk = {
    enable = true;
    font = {
      name = khPalette.fontUi;
      size = 10;
    };
    gtk3 = {
      extraConfig = {
        gtk-application-prefer-dark-theme = 1;
        gtk-enable-event-sounds = 0;
        gtk-sound-theme-name = "kingdom-hearts";
      };
      extraCss = gtkCss;
    };
    gtk4 = {
      extraConfig = {
        gtk-application-prefer-dark-theme = 1;
        gtk-enable-event-sounds = 0;
        gtk-sound-theme-name = "kingdom-hearts";
      };
      extraCss = gtkCss;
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
