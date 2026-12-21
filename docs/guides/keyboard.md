# Keyboard shortcuts

`Super` is the Windows or Command key. The in-session Key Map calls it
`Mod`. Press `Super+F1` to open it. Use `Tab` and `Shift+Tab` to switch
topics and `Esc` to return to your previous view.

[Typing](#english-and-japanese-typing) · [Launchers](#launchers) · [Windows](#windows-and-workspaces) ·
[Menus](#command-states-and-notifications) · [Capture](#capture-and-sharing) ·
[Applications](#inside-applications) · [System controls](#system-controls)

## English and Japanese typing

Focus a text field and press `Alt+Shift+Space` to switch between the US
keyboard and Japanese. The switch applies across apps. It leaves the
desktop language, `Super+Space` launcher and `Ctrl+Space` tmux prefix alone.
The first press starts [Fcitx 5](https://fcitx-im.org/wiki/Using_Fcitx_5_on_Wayland)
and [Mozc](https://github.com/google/mozc). Look for the input mode near
the caret. The indicators are `あ` and `en`. Mozc can change the order of
suggestions as you type, so check the highlighted word before committing.

| To type | In Japanese mode |
| --- | --- |
| ひらがな | Type `hiragana` and press `Enter`. |
| カタカナ | Type `katakana`, press `F7`, then `Enter`. |
| 漢字 | Type `kanji`. Press `Space` to convert and again for the list. Select 漢字 with the arrows and press `Enter`. |

Press `Esc` to back out of conversion. Press it again if underlined
text remains. In Neovim, enter Insert mode first. In the launcher, commit
the text before pressing `Enter` to open a result. Press `Alt+Shift+Space`
again for English.

## Launchers

| Keys | Action |
| --- | --- |
| `Super+Space` | Open the Command Menu on the active display. Type part of an app name, category or keyword. Use `↑` and `↓` to select, `Enter` to open and `Esc` to close. |
| Empty search | `Ctrl+J` and `Ctrl+K` move down and up. `Ctrl+1` through `Ctrl+4` open the original four command groups. Type `nix` for Packages. |
| `Super+F6` | Focus the active display’s [top bar](#top-bar). Repeat to leave. |
| `Super+Shift+C` | Open the calendar below the active display’s clock. Click a clock to open it on that display. |
| Inside a group | `j` and `k` select. `Enter`, `→` or `l` runs the selected command. `1` through `4` run a numbered command. `←` or `h` returns to search. |
| `Super+Enter` or `Super+Alt+1` | Open Foot. |
| `Super+Alt+2` / `Super+Alt+3` | Open Yazi / LibreWolf. |
| `Super+J` | Open the offline Journal in LibreWolf. |
| `Super+Alt+4` | Mute or unmute audio. |
| `Super+Alt+Space` | Show or hide the shortcut strip on the focused display. |
| Hold `Tab` in the Command Menu | See the shortcut strip above the menu. Release `Tab` or press `Esc` to hide it without leaving the menu. |
| `Super+Alt+E` / `Super+Alt+T` | Open Neovim or attach to the workstation tmux session. |
| `Super+Alt+K` | Open KeePassXC. |
| `Super+Alt+A` | List audio devices and streams. |
| `Super+Alt+-` / `Super+Alt+=` | Lower or raise output volume by 5%. The media keys also work. |
| `Super+Alt+M` or the microphone mute key | Toggle the selected microphone. Only the hardware key works while locked. |
| `Super+Alt+P` / `Super+Alt+[` / `Super+Alt+]` | Play or pause, go back, or skip ahead. The media keys and dashboard use the same player. |
| `Super+Alt+B` / `Super+Alt+W` | Open the Bluetooth or Wi-Fi console. |
| `Super+Alt+V` | Open the VPN menu. |
| `Super+Alt+L` | Lock this computer, even if an application has requested the keyboard. |
| `Super+Alt+U` | Open the one-time USB boot prompt. Read the [device and restart checks](installation-and-provisioning.md#boot-an-attached-live-usb-from-the-desktop) before confirming. |

Moving the pointer onto a row plays the same cue as moving the selection
with the keyboard. A click runs the same action as `Enter`. Do Not Disturb
silences both cues.

### Top bar

Press `Super+F6`. Use `Tab` or `→` to move forward, `Shift+Tab` or `←` to
go back. Press `Enter` or `Space` to choose, or `Esc` to return to the
previous window. Hovering and clicking use the keyboard movement and
selection sounds. Do Not Disturb silences both.

| Control | Action |
| --- | --- |
| World name and numbers | Open the world selector or switch to a workspace on that display. |
| Date and time | Open the calendar below that clock. |
| Network, Bluetooth and power | Open the matching Pause Menu page. Select a device or action there. |
| Musical note | Scroll or use `↑` and `↓` to change output volume. Each wheel notch or key press moves five percentage points. Click or confirm to mute or restore the current level. |
| Drive Form | Choose a work profile. |
| Map, command and pause | Show the overview, open the app launcher or open the Pause Menu. |

### Calendar

Use the arrow keys to move a day or a week. Use `Page Up` and `Page Down`
or scroll to change months. From January 31, moving forward twice selects
the last day of February and then March 31. Picking another day resets
that preference. `Home` returns to today. The gold date marks
today and the blue fill marks the selection. `Tab` and `Shift+Tab` move
between the grid, Today and both month buttons. `Space` and `Enter`
activate the focused control. Press `Esc`, repeat `Super+Shift+C` or
click outside the calendar to dismiss it. Changing displays or opening
Overview closes it too. An outside click only dismisses the panel, even on a
second display.

### Packages

Press `Super+Space`, type `nix` and press `Enter`. Search, Install and Remove
open in Foot. Update and Restore use the desktop authentication dialog.

In **Search** or **Install**, type a top-level Nixpkgs name such as
`ripgrep`. Press `Tab` to show or hide details for the highlighted result,
and press `Ctrl+R` to fetch the current Nixpkgs catalog on demand.
Use `↑` and `↓` to compare packages and `Shift+↑` or `Shift+↓` to scroll
the details. The preview shows the package name and version, description,
command, license, homepage and longer notes when
[Nixpkgs provides them](https://nixos.org/manual/nixpkgs/stable/#chap-meta).
For example, the command for `ripgrep` is `rg`.

| Action | What happens |
| --- | --- |
| Search | Press `Enter` to read the selected package’s details in the terminal. Search leaves the profile unchanged. |
| Install | Press `Enter` to review the details. Only `y` or `Y` adds the package to your [personal profile](https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-profile-add). |
| Remove | Pick a [profile entry](https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-profile-remove) and confirm with `y`. Programs declared by NixOS or Home Manager stay installed. |
| Update | Select **Update**, then **Confirm update** or press `Esc` to cancel. Press `Super+N` to see progress. The stock policy can remove older generations. |
| Restore | Select **Restore** and **Confirm restore** to undo an interrupted update. This returns both the boot profile and the running system to their saved versions. |

The update action requires the installer’s `/etc/nixos-workstation` flake.
If you use a checkout, update and rebuild from that checkout. The menu
checks for the installer files before requesting a password.

Press `Esc` in the package list or leave a confirmation empty to cancel.
The picker [resolves Nixpkgs once](https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-flake-metadata.html)
at open, displays the active revision in the header, and omits deprecated
aliases from the list. Pressing `Ctrl+R` fetches current Nixpkgs even when
the local registry is pinned to a store path, preserves your query, leaves
`flake.lock` untouched, and keeps the previous catalog usable offline if a
refresh fails. Preview, final details and confirmed install all use that
same revision. If a typed or stale name is not installable or has moved,
the picker shows the reason and offers only verified replacements on the
same catalog without changing your profile until you confirm. The launcher
serializes installs and removals for your account. If the chosen profile
entry changes before confirmation, choose it again. Separate Nix commands
outside the launcher do not take this lock. Personal installs belong to this
account. To reproduce a package on another machine, declare it in the
workstation configuration.

The widget uses [run0](https://www.freedesktop.org/software/systemd/man/latest/run0.html)
for graphical authentication. The terminal alternative, `kh-packages update`,
still asks you to type `update` and authenticate with sudo.
Both [refresh the inputs](https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-flake-update)
in a staged lock. The updater builds once, passes [the built system path](https://github.com/NixOS/nixpkgs/blob/master/pkgs/by-name/ni/nixos-rebuild-ng/nixos-rebuild.8.scd)
to `nixos-rebuild test` and then `nixos-rebuild switch`, and saves the new lock
only after success. Test activation changes the running system. The
last distinct inputs remain in `/etc/nixos-workstation/flake.lock.previous`.
If activation fails, check the running generation before retrying. The
`.update.pending` link blocks further updates until **Restore** succeeds or
you [reconcile the inputs](maintenance-and-recovery.md#interrupted-launcher-update).

## Windows and workspaces

The first tiled window fills the space beside the dashboard. Opening a
second restores the two default half-width columns. Move left and right to
scroll through more columns.

| Keys | Action |
| --- | --- |
| `Super+←` / `Super+→` or `Super+h` / `Super+l` | Focus the column to the left or right. |
| `Super+Shift+←` / `Super+Shift+→` | Move the current column left or right. |
| `Super+Shift+↑` / `Super+Shift+↓` | Move the window up or down within its column. |
| `Super+Shift+[` / `Super+Shift+]` | Move the window into or out of the column on that side. |
| `Super+=` / `Super+Shift+=` | Cycle preset column widths forward or backward. |
| `Super+Ctrl+-` / `Super+Ctrl+=` | Narrow or widen the column. Hold `Shift` as well to shorten or lengthen a window. |
| `Super+F` | Toggle the current column between its width and the available workspace width. |
| `Super+Ctrl+F` | Enter or leave fullscreen on the current monitor, including the space reserved for the bar and dashboard. |
| `Super+C` | Center the current column. |
| `Super+Home` / `Super+End` | Focus the first or last column. |
| `Super+V` | Float the focused window, or return a floating window to the columns. Dialogs open floating. |
| `Super+Shift+V` | Move focus between floating windows and the columns. |
| `Super+Q` | Close the focused window. |
| `Super` + horizontal wheel or `Super+Shift` + vertical wheel | Scroll through columns. |
| `Super` + vertical wheel | Switch workspaces. |
| `Super+↑` / `Super+↓` | Focus a stacked window, or travel to the next workspace at the edge. |
| `Super+Ctrl+↑` / `Super+Ctrl+↓` | Focus the workspace above or below. |
| `Super+Ctrl+Shift+↑` / `Super+Ctrl+Shift+↓` | Move the focused window to the workspace above or below. |
| `Super+1` through `Super+9` | Focus a numbered workspace. |
| `Super+Shift+1` through `Super+Shift+9` | Move the current column to a numbered workspace. |

## Command states and notifications

| Keys | Action |
| --- | --- |
| `Super+Escape` | Open the Pause Menu. Press `1` then `Enter` to browse shortcuts. Press `Esc` or `h` to return to Pause. Reopening the guide starts on its first page. |
| `Super+F1` | Open the Key Map directly. Change topics with `←` / `→` or `Shift+Tab` / `Tab`. Scroll with `↑` / `↓` or `PageUp` / `PageDown`. Press `Esc` to return. |
| `Super+S` | Open Save Point to see the running NixOS revision and the latest configured backup. |
| `Super+D` | Choose a Drive Form. Use `1` for Engineering, `2` for Research, `3` for Focus or `4` for Presentation. |
| `Super+Shift+D` / `Super+Shift+F` | Restore Base / cycle Drive Forms. |
| `Super+N` | Open notifications. Use `↑`/`↓` to select, `Delete` to dismiss the selected notice, and `Escape` to close. |
| `Super+Shift+N` | Toggle Do Not Disturb. Critical notices still show. |
| `Super+R` / `Super+Shift+R` | Run or dismiss the Situation Command. A notification with a default action offers it while the banner is visible. |
| `Super+Shift+W` | Open the world switcher (`世界選択`) to see each active workspace and its windows. Clicking `世界` on the top-left island opens it too. |
| `Super+T` | Lock onto the focused window or release the current target. |
| `Super+Shift+T` | Open Shotlock. Move with `↑` / `↓` or `K` / `J`. Mark at least two windows with `Space`. Press `Enter` to check the destination workspace and display, then `Enter` again to gather the windows. |
| `Super+]` / `Super+[` | Lock onto and focus the next or previous window. |
| `Super+Shift+Esc` | Switch shortcut handling between the local desktop and an app that requested the keys. |
| `Super+I` | Hide the right panel and give its space to windows. The date stays midway between World and the status controls. Press again to restore your layout. |
| `Super+Shift+I` | Open Pause → `8` → Dashboard. Choose Media only for cover art and a live spectrum during playback. Show all restores the compact controls. |
| `Super+Alt+I` | Refresh the workspace status rail. |
| `Super+Alt` + arrows | Focus the next monitor in that direction. From the rightmost of three displays in a row, hold `Super+Alt` and tap `←` twice to reach the leftmost. |
| `Super+Alt+Shift` + arrows | Move the focused window to the monitor in that direction. |
| `Super+Ctrl+Alt` + arrows | Move the whole workspace, with its windows, to the monitor in that direction. Each monitor keeps its own workspaces. |
| `Super+W` | Open the overview. Use the arrow keys to move between columns, windows and workspaces. Press `Enter` or `Esc` to leave with the current selection. |
| Brightness keys | Adjust the built-in display brightness by 5%. |

In Shotlock, `Escape` closes the picker and clears the marks. Before
the second `Enter`, this cancels everything. During a move, it stops
further requests. A request already sent can still finish.

If a move stops with the picker still open, check how many windows moved,
were already there, remain elsewhere or closed. A late move updates
the marks and counts. If the marks change during confirmation, review
them again. Pressing `Space` starts a new selection from the current
marks. Confirming again starts a new attempt. Losing the connection
to the window list clears the selection.

Notification banners appear in the top-right corner of the workspace and
hide after five seconds. A critical notice, such as a low battery, turns
the banner red and stays until you press `Super+Shift+R` or open the
inbox with `Super+N`. Low-priority notices arrive without a sound.

Drive Forms take you to their named workspace. Focus and Presentation
silence interface sounds and routine notification banners. Focus also
reduces motion. Return to Base to restore your own preferences.

A remote desktop app can request shortcut control. Keep `Super+Alt+L`
for the local screen and use `Super+Shift+Esc` to change which desktop
handles the other shortcuts. [Niri keyboard control](https://niri-wm.github.io/niri/Configuration:-Key-Bindings.html#toggle-keyboard-shortcuts-inhibit)

## Capture and sharing

| Keys | Action |
| --- | --- |
| `Print` | Move the selection with `Super+Shift` and the arrow keys. Resize with `Super+Ctrl+-` and `Super+Ctrl+=`, adding `Shift` for height. Move it to another display with `Super+Alt+Shift` and an arrow. Press `p` to include the pointer, `Enter` to save, `Ctrl+c` to copy only, or `Esc` to cancel. |
| `Ctrl+Print` / `Alt+Print` | Capture the current output or focused window. |
| `Super+Print` | Select a region with the pointer and save it. |
| Screen sharing | In the source picker, filter by typing or move with `↑` and `↓`. Press `Enter` to share the selected source or `Esc` to cancel. |

Niri saves screenshots under `~/Pictures/Screenshots/` and copies the
image to the clipboard. The pointer shortcut uses [grim](https://gitlab.freedesktop.org/emersion/grim/-/blob/v1.5.0/main.c#L509-523),
which saves to the first available directory among `GRIM_DEFAULT_DIR`,
the XDG Pictures folder and its working directory.

## Inside applications

| App | Workflow and keys |
| --- | --- |
| Foot | `Ctrl+Shift+c` and `Ctrl+Shift+v` copy and paste. `Shift+PageUp`/`Shift+PageDown` scroll the terminal history. |
| Zsh | `Ctrl+a` and `Ctrl+e` move to the start and end of the line. `Tab` completes commands and paths. `Ctrl+r` searches history, `Ctrl+t` inserts a path, and `Alt+c` jumps to a directory through fzf. Use `z` followed by part of a known directory name to jump with zoxide. |
| Neovim | Opened without a file, Neovim shows a title menu. Move with `j`/`k` or the arrows and press `Enter`, or press `e` for a new file, `r` for recent files, `f` to find a file, `b` to browse, or `q` to quit. |
| Neovim | In Normal mode, press `Space` then `w` to save, `q` to quit the window, `e` to browse, another `Space` to find files, `/` to search text or `,` to select a buffer. Use `Shift+h` / `Shift+l` for the previous or next buffer and `Space b d` to close it. |
| Neovim | Use `Space -` or `Space \|` to split below or right. Focus a split with `Ctrl+h` / `Ctrl+j` / `Ctrl+k` / `Ctrl+l`. Open the quickfix list with `Space x q` and line diagnostics with `Space c d`. |
| Neovim | In a [project shell](development.md), use `gd` for a definition, `gr` for references, `Space c r` to rename, `Space c a` for code actions and `K` for documentation when the language server supports it. |
| Neovim | [Debug a program](development.md#debug-a-local-program) with `Space d b` for a breakpoint, `Space d c` to start or continue, `Space d O` to step over, `Space d u` for panels and `Space d t` to finish. |
| Yazi | `h/j/k/l` browse, `Space` selects, `y` copies, `x` cuts, `p` pastes, and `r` renames. `s` searches recursively by name, `f` filters the current listing, and `F1` opens the key map. |
| Yazi | `Ctrl+t` duplicates the current folder in a new tab, `Ctrl+w` closes the tab or exits when it is the last tab, and `Ctrl+PageUp`/`Ctrl+PageDown` switch tabs. |
| Yazi | `g` then `Space` jumps to a path, `w` shows copy tasks, and `g` then `h` returns home. See [opening and disconnecting a data drive](installation-and-provisioning.md#open-a-data-drive-in-yazi). |
| Zsh and Yazi | Start with `y` in Zsh. Press `q` to return to the shell in the selected directory or `Q` to keep the original directory. The standalone Yazi shortcut has its own terminal. |
| LibreWolf | `Ctrl+l` focuses the address bar, `Alt+←`/`Alt+→` browse history, `Ctrl+t`/`Ctrl+w` open or close a tab, and `Ctrl+Shift+t` reopens it. `Ctrl+Tab`/`Ctrl+Shift+Tab` switch tabs in order. `Alt+1` through `Alt+8` select a tab and `Alt+9` selects the last one. |
| LibreWolf | `Ctrl+f` finds text. Outside an input field, press `'` to find links by name, then `Enter` to follow the highlighted link. Use `Tab`/`Shift+Tab` for controls, `Shift+F10` for the focused item's menu, `F6` to cycle browser regions, and `F7` to toggle caret browsing. |
| tmux | Press `Ctrl+Space` first. Open the bindings list with `?` and close it with `q`. Use `c` for a new window, `n`/`p` to switch windows, and `w`/`s` to choose a window or session. `Alt+h`/`Alt+l` reorder the current window. |
| tmux | After `Ctrl+Space`, use `\|`/`-` to split, `h/j/k/l` to move, `H/J/K/L` to resize, and `z` to zoom a pane. `[` enters copy mode, where `v` selects and `y` copies to the Wayland clipboard. Prefix then `]` pastes the tmux buffer, and prefix then `d` detaches. |
| [Zathura](https://pwmt.org/projects/zathura/documentation/) | Open a PDF with `zathura FILE.pdf`. Scroll with `PageUp` and `PageDown`, search with `/`, jump between matches with `n` and `N`, and quit with `q`. |
| [mpv](https://github.com/mpv-player/mpv/blob/v0.42.0/etc/input.conf#L42-L105) | In `mpv FILE`, press `Space` to pause, `←` or `→` to seek five seconds, `?` to list bindings and `q` to quit. |

For a web search, press [`Ctrl+L`](https://support.mozilla.org/en-US/kb/keyboard-shortcuts-perform-firefox-tasks-quickly)
in LibreWolf, type your query and press `Enter`. The [browser configuration](../../config/librewolf/default.nix)
sets DuckDuckGo as the default search engine.

The Journal opens with its local search field focused. Type to filter the guides,
then use the arrow keys and `Enter`. From a result, press `/` or `Esc` to return to search.
The Journal is built into the Nix store with the desktop, so it updates when you
update and rebuild `/etc/nixos-workstation`. To read the full offline library,
open `library/index.html` from a local checkout with `Ctrl+O` and bookmark it
with `Ctrl+D`; its prebuilt HTML pages update with `git pull` and a page reload,
with no NixOS rebuild.

## System controls

Open Pause with `Super+Esc`. `Tab`/`Shift+Tab` cycle tabs, and `1`–`8` jump
to them. Select a row with `↑`/`↓` or `k`/`j`, use `←`/`→` or `h`/`l`
on adjustable rows, confirm with `Enter`, and return with `Esc`.

| Control | Keyboard path |
| --- | --- |
| Playback | Pause → `2`. On **出力先**, choose the output with left/right and press `Enter`. After a device change, wait for the list to refresh and choose again. Adjust **音量** with left/right. Press `Enter` on **消音** to toggle mute. |
| Microphone | Pause → `2`. Move down to **入力元**, choose the input with left/right and press `Enter`. **使用中** marks the active device. **選択済み** marks a preference that has not taken effect. Adjust **入力音量** with left/right or `H`/`L`. Toggle **入力消音** with `Enter`. `Super+Alt+M` toggles the active microphone from the desktop. |
| Wi-Fi and Ethernet | Pause → `3`. Press `Enter` on **接続状態** for link status from `networkctl` or, on NetworkManager systems, `nmcli`. On **保存済み Wi-Fi**, press `Enter` to load saved networks, choose with left/right and press `Enter` to connect. The list refreshes once and keeps the selection if still visible. **接続完了。無線一覧の読込失敗** means the connection succeeded but the refresh failed. Press `r` to reload the list. `Super+Alt+W` opens `iwctl`. Run `device list`, then `station DEVICE scan`, `station DEVICE get-networks`, `station DEVICE connect NETWORK`, or `station DEVICE disconnect`. If you kept NetworkManager, the saved list comes from NetworkManager and `Super+Alt+W` opens `nmtui` to join a new network. |
| Bluetooth | Pause → `4`. **Bluetooth 電源** toggles adapter power after two `Enter` presses. On **登録機器**, left/right chooses a paired device and `Enter` connects or disconnects it. For new devices, `Super+Alt+B` opens `bluetoothctl`. Use `scan on`, `pair ADDRESS`, then `connect ADDRESS`. |
| VPN | `Super+Alt+V` opens the on-demand Tailscale menu. Press `1` then `Enter` to connect and follow the first-use sign-in prompt, or `2` then `Enter` to disconnect. In Pause → `3`, **VPN 状態** reports service status. Run [`tailscale status`](https://tailscale.com/docs/reference/tailscale-cli#status) to check the connection. |
| Display | Pause → `5` opens display information and reduced-motion control. The monitor shortcuts above work from the desktop. |
| Wallpaper | In Display, choose Wallpaper (壁紙). Arrows, `H`/`J`/`K`/`L` and the scroll wheel browse. `Home` and `End` jump to the first and last images. `T` switches between Desktop and Lock screen. `Tab` and `Shift+Tab` visit all six buttons. `Enter` or `Space` activates the highlighted button. Apply saves only the selected target across all monitors. The lock screen uses the choice on the next lock. `Esc` discards the preview and returns to Display. |
| Save Point | Pause → `6` shows the current system and backup status. |
| Keep awake | Press `Super+Alt+C` or choose **Keep awake** (起動維持) in Pause → `7`. This pauses the five-minute idle lock until you switch it off or sign out. `Super+Alt+L` still locks immediately. Suspending still locks the session. |
| Session | In Pause → `7`, one `Enter` locks or suspends. To log out, reboot or power off, press `Enter` twice within three seconds. `Esc` cancels a pending confirmation. |
| Live USB | Pause → `7` → USB or `Super+Alt+U` opens a terminal confirmation. Check the device. Press `Enter` to cancel. To restart immediately into that device, save your work, then type `y` and press `Enter`. |

When devices share a name, match the number in brackets to `wpctl status`.
Left or right marks a device with `>`. Only that device can be confirmed
with `Enter`. If **再選択** appears after a disconnect, select again even
when the device returns with the same name.

If the output list loses its connection, press `Enter` to retry. Pick the
device again once the list returns. A retry never changes the output.

If **入出力共通** appears, one device node controls recording and playback.
Choose a separate microphone under **入力元**. The microphone controls
leave shared nodes and playback monitors unchanged. In either case,
check **入力消音** before assuming the microphone is muted.

See the [Niri bindings](../../config/niri/default.nix),
[application settings](../../config/) and
[display and dock guide](installation-and-provisioning.md#check-displays-clamshell-mode-and-peripherals).
