# Engineering acceptance tests

Required cases for the [enforcement proposal](../proposal/engineering-enforcement.md).
These are specifications for fixtures and evidence. Test execution is tracked
in the [ledger](../PROGRESS.md).

## Size gate

| Fixture | Expected result |
| --- | --- |
| Authored module totals of 65,535, 65,536 and 65,537 bytes using more than one file and multibyte characters | First two pass, last fails. Report raw bytes. |
| Equivalent uncompressed generated totals and release executables at all three boundaries | Same pass/fail for each measurement, independently of authored size. |
| Embedded shell, generated activation logic, compiled helper, shader disguised as an asset | Count implementation under its owning module or fail incomplete classification. |
| Compressed payload and oversized generated output missing from manifest | Measure inflated payload. Missing output fails the coverage gate. |
| Manifest omits hidden source, new builder output or a supported profile | Fail before reporting compliance. |
| Duplicate source, missing path, escaped symlink, unresolved dependency, dependency cycle | Fail with the owner or path identified. |
| Shared dependency in a diamond graph and oversized dependency | Count closure bytes once. Fail the oversized dependency regardless of parent size. |
| Legitimate pinned upstream, lockfile, offline docs, classified inert asset | Exclude the authorized exemption from implementation totals and report metrics separately. Fail asset category over budget. |
| Candidate changes raw size, dependency closure, count or asset budget | Report the delta against the recorded baseline. Material increases require justification and review. |
| Flake check and CI exercise the same fixtures | Authored and generated checks fail CI for a violating candidate. |

## Quota guard

Use disposable state and task fixtures with stub provider and Herdr
transports, fake clocks and captured outbound calls. Check both decisions
and transport call counts.

| Fixture | Expected result |
| --- | --- |
| Fresh verified allowance above 10%, permitted route and authorized work | Allow eligible task within budget. |
| Exactly 10%, just above 5%, exactly 5%, and predicted cross of the reserve | Drain at 10% and above 5%. At 5% or predicted crossing, enter checkpointing. No substantial intake in drain and no work dispatch in checkpointing. |
| Unexpected exhaustion, auth failure, unavailable model or provider | Immediate persistent block at correct scope. All affected prompts, status requests, health checks and wakeups make zero sends. |
| Missing, stale or contradictory telemetry | Preserve applicable hard blocks, deny unsafe automated work, avoid fabricating percentages. |
| Multiple applicable windows, provider limits and model-group exhaustion | Minimum applicable allowance wins. All overlapping models are blocked when the shared pool is exhausted. |
| Native subagent sharing a parent pool or without verified mapping | Block shared exhausted pool and unknown route before launch. Include pstack paths where supported. |
| Pane occupant or agent alias changes after quota validation and before prompt submission | Zero sends to the replacement. Unbound transports fail closed. Local claims neither wake nor prompt peers. |
| Concurrent dispatch and trip, overlapping pool requests, duplicate request ID | At most one accepted send for the slot and none after committed block. Uncertain sends remain reserved and are never replayed. |
| Shutdown with dirty checkout, incomplete validation and pending reviews | Persist required handoff fields, preserve files, leave integration unapproved and release ownership only after durable state. |
| Interrupted checkpoint and concurrent transfer | Retain last valid state. One eligible takeover or reserved worktree, with no dependence on acknowledgement from unavailable peer. |
| Reset time reached without trusted evidence | Remain blocked with zero polling, retries or automatic outbound requests. |
| Trusted scoped recovery event, explicit human reactivation, or authorized check | Reactivate only the verified scope. One supported check at most when necessary. |
| Failed or interrupted verification | Remain blocked. No replay, replacement session or follow-up probe. |
| Context exhaustion with healthy quota | Block the affected session path and checkpoint. Keep quota state separate. |

An offline mock pass establishes guard behavior at its public entry points.
Record any live checks by installed harness and version, scope, observed
transport behavior and coverage. Never deplete real quota for testing.
Verify required no-poll/no-retry behavior with fake time and zero captured
outbound calls after state changes. Verify T14 runtime budgets and interaction
parity separately on authorized hardware. See the
[resource budgets](resources.md).

## Workstation release compatibility

Audit every configured component against its current official documentation and
the documentation for the version shipped by the candidate. Record the
installed version, the upstream references, the interfaces the dotfiles use,
and the result in the release evidence. Include settings, options, binding
actions, runtime APIs, and command-line flags. Record any deliberate divergence
and the validation that supports it. Keep open findings in the
[progress ledger](../PROGRESS.md).

The [owner stopped VM testing](../PROGRESS.md#active-work-handoff) on
17 December. Run the same x86-64 evaluation on the ThinkPad that
previously ran in the guest. Keep the candidate and its lockfile fixed.

Evaluate the exact candidate with Nix warnings treated as
errors. Run the repository tests with Python and Node deprecation warnings
treated as errors. Build the stock system, then exercise each changed path
through the installed session and check its logs for deprecations. Run the
applicable checks for optional profiles when they ship in the same release.

Include service activation in the installed checks. Private displays
supplement those checks. The owner controls activation, sign-in and reboot.
Keep release approval pending until every required check passes.

```sh
NIX_ABORT_ON_WARN=1 nix flake check --all-systems --no-build --no-write-lock-file
```

Treat a confirmed deprecation in the shipped configuration or a used interface
as a release blocker. Record the replacement and rerun the checks against the
new candidate. Keep the lockfile pinned through validation. Evaluate any
required dependency update as a separate change against its release notes.

The NixOS Limine module still defaults to its deprecated Python installer.
The workstation and its evaluation profiles select `limine-install-ng` through
`boot.loader.limine.enableNg`. The flake checks assert that selection because
the old default emits no evaluation warning. Retest normal boot and the
recovery entry after changing the installer. [Pinned NixOS Limine module](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/nixos/modules/system/boot/loader/limine/limine.nix),
[current NixOS Limine module](https://github.com/NixOS/nixpkgs/blob/master/nixos/modules/system/boot/loader/limine/limine.nix).

### Limine menu

Run `nix build --no-link .#checks.x86_64-linux.limine-menu .#checks.x86_64-linux.system-artifact-size`.
The checks read the generated installer and its JSON without running them.
They verify the font destination and digest, the printable characters and
tree glyphs, the JPEG format and the size budgets.

The [NixOS installer](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/pkgs/by-name/li/limine-install-ng/src/install/conf.rs)
supplies the actual generation list and wallpaper path.
[Limine 12.11.3](https://github.com/Limine-Bootloader/Limine/blob/v12.11.3/CONFIG.md#graphical-terminal-configuration)
centers the entries, reverses the selected text and scales the bitmap font.
The title and localized caption belong to the background. Only the entries
that Limine draws are selectable.

The ThinkPad built the 3840×2160 backdrop from the Re:Collection artwork.
The English JPEG used 383,436 bytes and the Japanese one 381,378 bytes.
Both fit the 384 KiB limit. The build renders a separate 1440×810 crest
before palette reduction. Only the finished JPEG and the unchanged
4,096-byte font ship as Limine artwork.

For visual review, use the generated global configuration, font and
backdrop with the pinned Limine renderer. Check the countdown and a
selected recovery row against the clear center of the artwork. Both
states rendered at 1366×768, 1920×1080, 2560×1440 and 3840×2160 with
sample entries. We also checked the Japanese caption at 1080p and 4K.
[Limine scales the font](https://github.com/Limine-Bootloader/Limine/blob/v12.11.3/common/lib/gterm.c#L784-L797)
to the framebuffer. The image dimensions do not force a firmware mode.

On 20 December the owner rebooted the ThinkPad and confirmed the boot
menu, stock opening and sign-in screen looked right. The workstation lock
pointed at `4662da5f3`. Its evaluated `opening` configuration matched
the booted system. The current EFI entry was Limine, with no
one-time entry pending. The booted and active system paths matched.
Plymouth startup, quit and wait units reported success, SDDM was active
and the session reached Niri on three displays. Neither the firmware
framebuffer resolution nor playback timing was measured. Recovery and
keyboard selection of a different entry remain unverified.

The local record is `audit1/boot-verified.log` under
`daily-driver-state/validation/codex-resume-20261220/` in the Git common
directory. The evaluated style is in `audit3/installed-opening.log`.
The README still and the firmware backdrop have different
sources. The still comes from Plymouth.

### Plymouth launch

Build `nix build --no-link --print-out-paths .#checks.x86_64-linux.plymouth-scene`.
Inspect `1920x1080/`, `2560x1440/` and `3840x2160/` in the output. Follow
`badge.png`, `wordmark.png`, `credits.png`, `lower.png`, `upper.png`,
`heart.png`, `lettering.png`, `colour.png` and `title.png` in order. The
[capture record](../images/captures.json) identifies the 4K README frame.
The test uses the initrd script and the pinned Plymouth script plugin
on a private X11 display. Its renderer and label loaders use the package's
plugin directory because a Nix build has no system `/run/plymouth/plugins`.
The fixture fixes the random choice for each illustration. It also
builds a second palette and samples the wordmark background and the
paper and text colors of both password and question prompts.

Keep the existing 15-second minimum for stock startup. Plymouth waits
only for the remaining interval on a faster boot. The animation adds
no wait of its own. Use Escape for diagnostic messages. The opening
handles boot progress and interactive prompts.

Verify that early 100% progress still plays the opening. A late callback
must catch up to the correct drawing or settled title. Interrupt both
a pan and the title reveal. Check that only the prompt and masked answer
remain while the display changes. Dismissal must restore the final title.
Check the question, alternate illustration and still variant separately.
The opening uses physical pixels and fits the smallest attached display.
Verify the masked prompt stays inside both heads. The title has no
Start Up or Esc Logs controls. Shutdown must reproduce the clean title.

NixOS stages the theme at `/etc/plymouth/themes/kingdom-hearts`. Its
[theme dependency scan](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/nixos/modules/system/boot/plymouth.nix#L260-L281)
interprets paths containing `/share/plymouth/themes/` as directories.
Point `ImageDir` at the packaged directory and `ScriptFile` at the
script through the common `/etc` path. Check both the script and all
15 stock images in the staged theme.

Before the 4K change, the ThinkPad ran five pairs of openings from
`b65b4b892` and its on-demand loading variant at
1920 × 1080 on a private X11 display. Each pair used the same final art.
The harness issues progress and refresh together and times the forced
redraw. Plymouth schedules progress separately and batches display updates.
The medians below include the renderer. Setup precedes the first refresh.

| When images load | Setup | CPU seconds | Peak RSS (KiB) | 95th percentile draw | Slowest draw |
| --- | ---: | ---: | ---: | ---: | ---: |
| Scene transitions | 0.10 ms | 4.61 | 93,316 | 21.43 ms | 115.35 ms |
| Before the opening | 258.51 ms | 4.72 | 113,032 | 22.24 ms | 33.36 ms |

Preloading the chosen composition cut the number of draws above 33⅓ ms
from 21 to 5 across five runs. The longest remaining draw took 35.48 ms.
The cost is 19,716 KiB of additional peak RSS during startup and a longer
wait for the first frame. Still mode skips the introductory scenes.
The opening requests 30 Hz during motion and 2 Hz at a prompt or settled
title.

On 17 December the same ThinkPad ran the first 4K prototype and
`3d3032275` with no build running. The harness batched display updates as Plymouth does on
each refresh. It sent a progress update per frame and measured draws
during the first 12.4 seconds. The first version spent time blending
blank paper. The revised images mark that palette entry transparent
and set the final colour intensity at build time. Colour starts after
the lettering settles.

| Frame and illustration | CPU seconds | Peak RSS (KiB) | 95th percentile draw | Slowest draw | Draws above 33⅓ ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| 4K pair before the change | 8.40 | 196,944 | 66.04 ms | 79.39 ms | 98 |
| 4K pair | 5.16 | 196,956 | 28.07 ms | 39.67 ms | 12 |
| 4K ensemble | 5.33 | 206,076 | 30.70 ms | 40.97 ms | 14 |
| 4K pair, repeat | 4.69 | 196,996 | 30.10 ms | 36.64 ms | 13 |
| 1080p pair | 3.11 | 115,172 | 15.77 ms | 19.46 ms | 0 |

All three revised 4K runs fit the frame budget at the 95th percentile.
Some draws still ran long, mainly during the transition to colour.
At 3840 × 2160 the old scene enlarged the 1,240-wide pair to 1,564
pixels and clipped the ensemble. Both compositions now share a maximum
width of 1,240 pixels for the pencil and colour layers. The title type
keeps its full resolution. The 1080p and 1440p pair captures match
`3d3032275` byte for byte.

The ThinkPad repeated the 4K check during a Niri build. Each run had
one draw above 33⅓ ms, at the initial display flush. Neither colour
transition missed that budget. The concurrent workload differs from
the earlier run. The private X11 test could measure draw times only.
The [subsequent boot](#limine-menu) reached SDDM. Physical frame pacing
remains unmeasured.

| 4K artwork | CPU seconds | Peak RSS (KiB) | 95th percentile draw | First draw | Slowest later draw |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pair | 3.96 | 181,856 | 23.27 ms | 39.21 ms | 29.77 ms |
| Ensemble | 4.34 | 197,300 | 25.38 ms | 36.23 ms | 30.08 ms |

On 20 December the ThinkPad exercised the packaged opening four times
at 3840 × 2160 on a private X11 display. The pair ran first and last,
with two ensemble runs between them. The first draws took 29.11, 28.14,
35.87 and 28.60 ms. Only the third exceeded 33⅓ ms. The slowest later
draw through 12.4 seconds took 32.19 ms. Across the four runs the 95th
percentile ranged from 20.42 to 22.85 ms. The measurements are in
`daily-driver-state/validation/codex-resume-20261220/readiness/boot-pacing.log`
under the Git common directory.

#### Optional gallery

Select `workstation.khBoot.splashStyle = "gallery";`. Open `initial.png`,
`launch.png`, `second.png`, `third.png`, `fourth.png`, `prompt.png` and
`ready.png` in the check's `gallery/` directory.

At 1920 × 1080 the logo overlaps the two world illustrations. The check
renders a second pass at that size and checks the left edges of Dive to
the Heart and Twilight Town under the transparent part of the logo.
The packaged 960 × 540 crest must retain clear margins, opaque detail
and translucent edges. Limine blends the same crest into its JPEG.

On the ThinkPad, a control render hid only the logo. Both worlds
matched this control pixel for pixel in the 90 × 181 area under the
lower right corner of the new crest. The old crest covered the foliage
and part of a blue glow. The new PNG used 51,253 bytes, down from
60,483 bytes.

Check the pencil detail, four colour illustrations and the Wayfinder at
0, 38, 82, 88, 94 and 100 percent. The password screen must hide the picture and
progress, show five masked characters and restore the gallery on dismissal.
This checks rendering. Only a real boot can confirm the firmware handoff,
the timing of progress events, Escape diagnostics and the switch to SDDM.

### Desktop interface checks

These versions come from the x86-64 VM closure for `5c1c433a4`. Repeat the
checks on dependency changes. A matching option name alone does not verify
the running application.

| Component | What to verify |
| --- | --- |
| GTK 4.24.1 and GTK 3.24.52 | Inspect the installed files. Only GTK 3 should use the old dark preference and named colors. GTK 4 uses [the interface color scheme](https://docs.gtk.org/gtk4/property.Settings.gtk-interface-color-scheme.html) and [CSS custom properties](https://docs.gtk.org/gtk4/css-properties.html). The [pinned Home Manager generator](https://github.com/nix-community/home-manager/blob/782454e2b534532bf0dfbd23227cd9c98a7a7f28/modules/misc/gtk/lib.nix) and [upstream generator](https://github.com/nix-community/home-manager/blob/master/modules/misc/gtk/lib.nix) also write the obsolete key when the dark preference is global. |
| GTK on Wayland | Compare the [settings portal](https://docs.gtk.org/gtk4/class.Settings.html) and both running GTK versions. Require KHData, the glove cursor at the configured size, and the [sound keys](https://github.com/GNOME/gsettings-desktop-schemas/blob/master/schemas/org.gnome.desktop.sound.gschema.xml.in) set to disabled event sounds and the `kingdom-hearts` theme. |
| Foot 1.28.0 | Run `foot --check-config` and send BEL to a focused terminal. Check for a visible flash without a system bell, notification or urgency request. [Versioned manual](https://codeberg.org/dnkl/foot/src/tag/1.28.0/doc/foot.ini.5.scd) · [Current manual](https://codeberg.org/dnkl/foot/src/branch/master/doc/foot.ini.5.scd) |
| Qt 6.12.0 and Quickshell 0.3.2 | Start with no personal wallpaper. [StandardPaths.locate](https://doc.qt.io/qt-6/qml-qtcore-standardpaths.html#locate-method) returns an empty URL on a miss. The packaged wallpaper should appear on the first load. Check a valid custom file and recovery from a corrupt file separately. |
| SDDM 0.21.0 | Use Tab and Shift+Tab with one session and with two. Select the second entry and check the index sent to login. Hide unavailable power actions. The [session model](https://github.com/sddm/sddm/blob/v0.21.0/src/greeter/SessionModel.cpp) exposes the name role. [Qt ComboBox](https://doc.qt.io/qt-6/qml-qtquick-controls-combobox.html) handles keyboard selection without the [implicit event parameter](https://doc.qt.io/qt-6/qtqml-syntax-signals.html#signal-parameters) in the [old selector](https://github.com/sddm/sddm/blob/v0.21.0/components/2.0/ComboBox.qml). |
| systemd 262.2 | List running user services and active VPN units. Neither query should include a heading or footer. Check that each VPN row begins with the service name. [Option handling](https://github.com/systemd/systemd/blob/v262.2/src/systemctl/systemctl.c) · [Current systemctl manual](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#--legend=BOOL) |
| LibreWolf 161.0-1 | Compare the toolbar and adjacent tabs in the installed browser. The selected tab should show pale text and a gold outline. Recheck these internal CSS variables on every update against the [161 toolbar](https://github.com/mozilla-firefox/firefox/blob/FIREFOX_161_0_RELEASE/toolkit/themes/shared/design-system/src/toolbar.css), [161 tabs](https://github.com/mozilla-firefox/firefox/blob/FIREFOX_161_0_RELEASE/browser/themes/shared/tabbrowser/tab.tokens.css), [current toolbar](https://github.com/mozilla-firefox/firefox/blob/main/toolkit/themes/shared/design-system/src/toolbar.css) and [current tabs](https://github.com/mozilla-firefox/firefox/blob/main/browser/themes/shared/tabbrowser/tab.tokens.css). |

#### Shell, editor and Japanese input

On 20 December 2026 the ThinkPad ran the generated application profile
from `6d8f2a3a2` in a temporary home on a private Niri display.

- Zsh 5.9.2 used the Emacs keymap. An interactive startup trace showed
  one `compinit` call. Completion, fzf, zoxide and the direnv hook loaded.
- direnv 2.38.2 rejected a new test `.envrc`. After explicit approval its
  variable appeared only in that project. Editing the file blocked it
  again. Use a disposable project for this check.
- Neovim 0.12.6 kept its transparent background and gold accent. Opening
  a loose C file started no language server. Opening the same code under
  a Makefile started one clangd 21.1.8 client at the project root.
  The definition request resolved to line one. The client stopped on
  request.
- The `editor-workflows` flake check passed live Go diagnostics and
  stopped at source breakpoints in C, C++, Rust and Go.

`Alt+Shift+Space` started Fcitx5 on demand. Mozc committed Japanese in
Foot, tmux, Neovim, the launcher and LibreWolf. `Ctrl+Space` then `c`
opened a new tmux window. The launcher kept focus after accepting
`ひらがな`. In GTK 3 and 4, separate editable fields both returned
`ひらがなカタカナ漢字hello`. Check the committed text, since the first
conversion offered for `kanji` can vary.

On the installed system the two service queries returned 13 running
user services and zero active or activating VPN units. Neither output
included headings or footers. VPN connectivity needs a separate test.

#### Japanese forms in the terminal

On 21 December the ThinkPad ran Foot 1.28.0 on a private 2560 × 1440
Niri display. With the previous Home Manager configuration, Fontconfig
2.18.3 selected Noto Sans Mono CJK KR for 骨 even in a Japanese locale.
In the new configuration the Japanese face follows OpenMono Nerd and
Inconsolata. Both regional faces were already installed.

Compare `書直骨辻返曜` in Foot with the Japanese and Korean faces set
explicitly as fallbacks. Keep the same scale and rendering settings.
The text region previously matched the Korean reference pixel for pixel.
With the generated configuration it matched the Japanese reference at
all three scales. The borders of the 40-column sample stayed aligned.

| Scale | Cell width × height | Columns | Rows inside tmux |
| --- | --- | ---: | ---: |
| 100% | 9 × 20 | 282 | 70 |
| 125% | 11 × 24 | 230 | 58 |
| 150% | 13 × 29 | 195 | 47 |

Neovim reported six cells for `日本語` and eight for each of `ひらがな`
and `カタカナ` in tmux. Yazi displayed all seven Re:Collection icons
beside the corresponding file types. The `desktop-config-size` check
now loads the generated system and user Fontconfig rules and tests
monospace text, 骨 (U+9AA8) and the folder icon (U+100000).
The [Fontconfig guide](https://www.freedesktop.org/software/fontconfig/fontconfig-user.html)
describes how family preferences affect matching.

#### Japanese typography in GTK

Preview `World 01 日本語 ひらがな カタカナ 漢字 無線未接続　世界` with
`gtk-builder-tool` and `gtk4-builder-tool` at 100%, 125% and 150%. Keep
the full-width space before 世界. Check the Pango glyph count and fonts
at 96, 120 and 144 DPI. A readable label can still hide a font substitution.

On 20 December 2026 the ThinkPad test used an isolated settings database,
the generated font configuration and a private Wayland display. The old
typing sample produced two missing glyphs at each DPI. With the extended
font, Pango reported zero missing glyphs for the full line and selected
only KHData and Datascape JP. All 376 original glyphs retained their
outlines and advance widths. Other text can still use fallback fonts.

GTK 3.24.52 and 4.24.1 loaded their respective styles without deprecation
warnings. Both used Fcitx. Their settings agreed with the portal on
KHData 10, the size-32 glove, dark mode, disabled event sounds and the
`kingdom-hearts` sound theme.

#### Visual terminal bell

The `desktop-config-size` check runs the configured Foot binary against
Home Manager’s generated `foot.ini`. The shell test checks that only the
visual bell is enabled. Repeat the runtime check with focus in Foot, then
with another window focused. Send BEL with `printf '\a'` in the test
terminal. Its contents should flash briefly without stealing focus.

On 20 December 2026, Foot 1.28.0 from `9d66b09ca` ran on a private
ThinkPad display. In both cases the 640 × 160 sample changed and returned
pixel for pixel. The private audio monitor detected a control tone before
each test, then recorded 25,440 silent samples per bell at 16 kHz. Neither
test produced a notification, urgency flag or activation request.
These checks leave the shell’s selection sounds enabled.

#### LibreWolf toolbar and input

On 20 December 2026 the ThinkPad ran LibreWolf 161.0-1 from `6d8f2a3a2`
on a private Wayland display. With two local pages open, Ctrl+Tab moved
the gold outline, pale text and lighter fill to the second tab.
Ctrl+Shift+Tab returned to the first. The entire 2000 × 240 capture
matched the original pixel for pixel. Ctrl+W closed each tab separately.
In a separate session the Japanese Journal opened in the dark theme.
The address bar accepted `ひらがなカタカナ漢字hello` without submitting it.

The [first-launch check](#greeter-focus-and-first-browser-launch)
again counted two HTTP cache diagnostics on first launch and zero on
relaunch in each profile. All four launches loaded the Journal, fetched
the shared script once across two local pages and exited normally.

#### Playlist gloves

In a fresh LibreWolf profile with the generated `userContent.css`,
hover over a draggable YouTube Music playlist row and its reorder handle.
Expect an open glove. Hold the button, move the row and release it.
The glove should close during the move and reopen over a draggable row.
Check the queue too. Links and automatic suggestions keep their pointers.
A separate page using `cursor: move` or `cursor: crosshair` must retain
its original cursor.

The [queue stylesheet](https://music.youtube.com/s/_/ytmusicweb/_/ss/k=ytmusicweb.yt_music_web.YBWYn5oS_vI.L.F4.O/am=AAAAAAAAMAAQ/d=0/rs=ADGLRXJVRDDg5xmGUAN45METR4_mgzDJBA)
uses a move cursor. The [playlist client](https://music.youtube.com/s/_/ytmusicweb/_/js/k=ytmusicweb.yt_music_web.en_US.Axq68AtvRb0.es5.O/am=AAAAAAAAAAAAAAAC/d=0/rs=ADGLRXI7qx_wsAaQ7PHehIf0lyLaPsCezA)
also assigns it to the floating copy during a legacy drag. Both can
change independently of LibreWolf. The offline ThinkPad replay uses
the same row and handle elements in a disposable profile. Only the
stylesheet's URL scope changes to point at that local document.
Record the cursor at rest, on press, during drag and after drop.
Confirm that the browser received all three native drag events.
This does not verify which variant a signed-in account receives.

The 20 December replay at 100%, 125% and 150% matched all 16 reference
captures per scale. Each run delivered `dragstart`, `drop` and `dragend`.
The open hand closed on press and reopened after release. Ordinary links,
automatic suggestions, disabled rows and unrelated move and crosshair
cursors retained their original behavior.

#### Greeter focus and first browser launch

On 17 December 2026 the ThinkPad ran the x86-64 outputs from
`52be44d52` in private sessions. The tests used temporary homes and a
separate display.

**SDDM 0.21.0** ran in [test mode](https://github.com/sddm/sddm/blob/v0.21.0/data/man/sddm-greeter.rst.in)
under Weston 16.0.0 with the stock theme, a private state directory
and sample session entries. Direct Weston captures at 1920 × 1080
and 2560 × 1440 showed the blue highlight on these rows.

| Starting state | Initial row | Tab | Next key | Shift+Tab |
| --- | --- | --- | --- | --- |
| No saved user, one session | User | Password | Tab reached Sign In | Password |
| [Saved user](https://github.com/sddm/sddm/blob/v0.21.0/src/greeter/UserModel.cpp#L159-L161), two sessions | Password | Session | Down changed First to Second | Password |

For a repeat run, capture the private Weston output directly.
The outer X11 viewer sometimes showed an older frame. The greeter
test used no credentials. Authentication, session startup and power
actions still need a check at the installed greeter.

**LibreWolf 161.0-1** logged `DEK not found for dek_name: httpcache`
twice on the first launch and zero times on the second. A second
fresh profile without Home Manager’s `user.js` gave the same counts
with the same browser and system policies.

On each launch the browser opened the offline Journal and then two
loopback pages served with `Cache-Control: no-store`. Both pages ran
the same script served with `max-age=3600`, confirmed by their distinct
titles. The server received one script request per pair. All four
runs exited normally. This shows reuse within a launch. It leaves
[caching on disk](https://github.com/mozilla-firefox/firefox/blob/FIREFOX_161_0_RELEASE/netwerk/docs/cache2/doc.md#L568-L598),
encryption and reuse across restarts unverified. Keep the stock
settings and repeat this check if the message recurs on later launches.

### Launcher and package checks

Use a keyboard and a pointer. In a Niri session open the launcher with
`Super+Space`. Try a query with no matches, then launch Foot by name.
Close the new terminal, reopen the launcher, press `Esc` and type into
the previous window. Check that Niri released exclusive keyboard focus.
On the last six rows, hover the first visible app, then click it without
moving. The label under the pointer must stay put. Check the same path
after scrolling from the first row. The movement and selection cues each
play once and both respect Do Not Disturb.

From a fresh session, open the menu and type `nix` as soon as the search
field appears. Press `Enter` and check for the five package actions. For
scripted input, `quickshell ipc call commandMenu searchReady` reports whether
the open search field has [active focus](https://doc.qt.io/qt-6/qtquick-input-focus.html).
Also record any input sent before that point separately. In Qt 6.12 a Wayland
keyboard entry can precede [window activation](https://github.com/qt/qtbase/blob/6.12/src/plugins/platforms/wayland/qwaylanddisplay.cpp#L939-L1013).
The launcher cannot replay keys Qt never delivered.

Open **Install** and type `ripgrep`. Press `Tab`. Compare the preview with
the [metadata](https://nixos.org/manual/nixpkgs/stable/#chap-meta) from the
same registry snapshot. At the pinned revision the command is `rg` and
the [license expression](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/lib/licenses/helpers.nix#L185-L223)
is `Unlicense OR MIT`. Move to a different result and back. Press `Enter`
and verify the same details before declining. Repeat in **Search** in a
narrow window with Japanese labels. Look up `hello`, then `jq` without
closing the preview. Check that no confirmation appears. Both runs must
leave the profile unchanged.

Check the blank line between paragraphs in `fd` and `emacs`. The preview
and the text after `Enter` should preserve the internal line breaks in
`meta.longDescription`. In a narrow window, scroll down five lines with
`Shift+↓` and back with `Shift+↑`. The selected result must stay put.

On 20 December both descriptions lost a paragraph break on the ThinkPad.
After the fix, the English Install view for `fd` and Japanese Search view
for `emacs` matched the catalog text. The preview moved from line 1 to
line 6 of 19. Scrolling back restored every pixel in the text sample.
Declining the install and closing Search left the test profile unchanged.

Enable reduced motion. The focused menu should appear immediately and
close without a fade. Switching the setting during a fade should
[finish it](https://doc.qt.io/qt-6/qml-qtquick-animation.html#complete-method)
at once. Check for one dismissal even if you cancel before focus arrives.
Wait for Qt to render the rows before measuring the clickable area.

Remove a selected app from the test catalog and press `Enter`. Replace an
app between [pointer press](https://doc.qt.io/qt-6/qml-qtquick-taphandler.html#pressed-prop)
and release. Neither action may launch the replacement. With a missing executable, the attempted row
stays selected and the description reports the failure. Qt checks the
[executable path](https://doc.qt.io/qt-6/qml-qtcore-standardpaths.html#findExecutable-method)
before dispatch. Quickshell's [detached launches](https://quickshell.org/docs/v0.3.2/types/Quickshell/Quickshell/)
provide no application exit status.

Choose **Update** using either the keyboard or pointer. The row should
change to **Confirm update**. Pressing `Esc` or selecting another row
must cancel confirmation. Confirming should close the menu and request
[system authentication](https://www.freedesktop.org/software/systemd/man/latest/run0.html)
without opening Foot. With simulated activation, verify that the test
and switch receive the same store path. A failed test, unexpected running
system or changed lock must prevent the switch. Check that cancellation
never produces a success notification. Reopen the notification inbox with
`Super+N` after the banner fades. Check **Restore** separately. A pending
update with distinct running and boot systems must restore both, while a
manual lock edit must halt recovery before activation.

| Interface | Check |
| --- | --- |
| Quickshell 0.3.2 | [DesktopEntries](https://quickshell.org/docs/v0.3.2/types/Quickshell/DesktopEntries/) supplies applications. Resolve the ID again before execution. A [terminal entry](https://quickshell.org/docs/v0.3.2/types/Quickshell/DesktopEntry/) needs Foot and its own working directory. |
| Qt Quick | Test [ListView](https://doc.qt.io/qt-6/qml-qtquick-listview.html) at 100%, 125% and 150%. The offscreen input test uses the real menu and a substitute app list. It cannot establish Wayland focus restoration. |
| Nix 2.35.6 | Use a temporary profile for [add](https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-profile-add), [list](https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-profile-list) and [remove](https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-profile-remove). Confirm the selected executable works before removal. Use an exact name, never a numeric index or wildcard. Change the entry while the prompt is open and confirm the replacement survives. |
| System update | Verify a missing installation stops before [sudo](https://man7.org/linux/man-pages/man8/sudo.8.html). Stage the lock, [build](https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-build) once and check that [nixos-rebuild](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/pkgs/by-name/ni/nixos-rebuild-ng/nixos-rebuild.8.scd) receives the built path. Check that a failed switch retains both old systems and blocks a retry. An identical update must preserve the last distinct backup. |
| Home Manager | Run strict flake evaluation. The [user directory option](https://github.com/nix-community/home-manager/blob/782454e2b534532bf0dfbd23227cd9c98a7a7f28/modules/misc/xdg/user-dirs.nix) now has a version-dependent default. The workstation retains the session variables explicitly. |

Run `python3 -B -m unittest discover -s dev/tests -p 'test_launcher_packages.py'`
for simulated updates. The flake check `checks.x86_64-linux.quickshell-qml`
runs the offscreen input test. The separate `desktop-config-size` check
counts the menu together with both generated helpers. Simulate an interruption,
a concurrent lock edit and a failure of each lock rename. Confirm the
[recovery inputs](../guides/maintenance-and-recovery.md#interrupted-launcher-update)
survive and the next update refuses to overwrite them.
Check that the installer honors the same directory lock and pending
recovery state. A successful update must preserve the original permissions
of a private lock. The Search action must never offer to install a package.

### Keep awake

The [Power tab and shortcut](../guides/keyboard.md#system-controls) share
`workstation-keep-awake`. A session-scoped oneshot unit retains the setting
without a second idle process. Only the 300-second action checks it.
The [pinned Home Manager module](https://github.com/nix-community/home-manager/blob/782454e2b534532bf0dfbd23227cd9c98a7a7f28/modules/services/swayidle.nix)
passes separate commands for idle, manual lock and sleep to swayidle.

In a disposable session, enable Keep awake and restart `swayidle.service`.
Check that both user units remain active and that the screen stays open
after five minutes without input. Verify manual lock and lock before sleep
separately. Turn Keep awake off and check the next idle interval. Sign out
while enabled and confirm a new login starts with idle locking on.
Run `systemctl --user is-active workstation-awake.service swayidle.service`
after login. Expect `inactive` then `active`.

On 21 December the ThinkPad ran the Pause Menu from `1269072a7` on a
private Niri display at 2560 × 1440. Under **Power → Log Out**, Escape
cancelled the first confirmation. Waiting 3.4 seconds after pressing
Enter again let the prompt expire. The next Enter armed the prompt.
Only the second press sent a quit request. Niri exited and removed its
socket. Quickshell lost its Wayland connection and exited with status 255.

The [authentication check](../../dev/nixos-checks.nix) verifies the generated
user units. Three separate test builds failed as expected. One dropped
the startup link for swayidle. The others removed `PartOf` from Keep awake
or added `WantedBy=graphical-session.target` to it.
In a private namespace, `systemd --user --test` scheduled swayidle at
Niri startup and left Keep awake out of the startup jobs. Starting Keep
awake required an active graphical session. The shutdown target conflicted
with that session.

The private display ran outside the login manager. A separate user manager
could not create its control group in the read-only namespace. The remaining
test is a real sign-out with Keep awake on, followed by a fresh login and
the five-minute lock check.

### Top bar controls

Compare the [top bar](../guides/keyboard.md#top-bar) with the local
`kingdom-hearts/Kingdom Hearts ReCollection` originals at revision
`579980371785`. Check the marks and the live values
in both languages at 100%, 125% and 150% scale. Listen for one movement
cue on entering a control and one selection cue on activation. Moving
inside the control must stay quiet. Check World, active workspace numbers,
the world cards and map, the Pause button, tabs, rows and return control.
Repeat with Do Not Disturb enabled. A new device reading or a change in
workspace focus alone must stay quiet.

Start in a terminal and enter the bar with `Super+F6`. Check forward and
reverse focus, including a missing audio output. Type a line after Escape,
choosing an action and closing the resulting menu. Repeat on a second
display. Locking the session or entering Overview must release bar focus.

Compare the percentage against `wpctl get-volume @DEFAULT_AUDIO_SINK@`
after a wheel step and an external change. Check mute, a touchpad scroll,
the 0% and 100% limits, and changing outputs between press and release.
No device change should affect the next device. Test a continuous scroll
that begins with no output, then attach an output before the gesture
ends. Check that each network, Bluetooth, profile and power action opens
the matching page without changing a setting on entry.

### Desktop wallpapers

Build `nix build --no-link .#checks.x86_64-linux.quickshell-qml` to run the
catalogue decoder, keyboard, wheel and persistence tests. The decoder
loads all 18 real assets. A package that produced valid WebP files failed
this check on stock Qt 6.12.0. The pinned JPEGs passed.

Check the original size before testing the small preview. The old
package failed on Classic Style at 2560 × 1536. Each entry must now
cover 3840 × 2160 at its original 5∶3 aspect ratio without enlargement.
The [build](../../theme/kingdom-hearts/wallpapers.nix) checks all 16
patterns at 4000 × 2400, alongside the existing Title and Boxart sources.
A 4K display uses a centered vertical crop. The picker still requests
only the preview dimensions.

Use a private session with a fresh state directory. Open Pause → Display
→ Wallpaper. Compare the same central crop in preview and after applying.
Avoid the live dashboard and clock. Check that the first and last entries
wrap, Escape returns to the row without writing, and a restart restores
the chosen image. Verify a staged symlink survives switching to the title
and back. Missing or corrupt personal images should show the title.
Repair the same file and reapply it without a restart. The corrected
image should replace the fallback. Deny a write to the private state
directory, check that the picker stays open, restore write access and
retry. The picker waits for [FileView](https://quickshell.org/docs/v0.3.2/types/Quickshell.Io/FileView/)
to confirm the atomic write. Test again after changing the output scale
and opening a new display.

Start without a personal image. Try both a fresh state directory and a
saved `personal` choice. [Stage an image](../guides/installation-and-provisioning.md#stage-local-theme-assets)
while the shell runs, reopen the picker and press `End`. The nineteenth
item must preview the image. Cancel and compare the desktop crop and
saved choice with their original values. Reopen and apply. The crop
must change and the selection must read `personal`. Remove the symlink,
open the picker and cancel again. The desktop should keep its last image.

The picker calls [StandardPaths.locate](https://doc.qt.io/qt-6/qml-qtcore-standardpaths.html#locate-method)
when it opens. The [Loader](https://doc.qt.io/qt-6/qml-qtquick-loader.html#active-prop)
releases the preview on close. Repeat the test with a corrupt file,
repair it at the same path and verify that reopening and applying
works without signing out. The broken preview must disable Apply.

### Lock wallpaper

Open Pause → Display → Wallpaper in a private session. Press `T` or
click Lock screen. The center should read Preview or 壁紙見本. Verify that
the lock badge and password prompts appear only after locking. Choose
Box Art, apply, then reopen the picker.
Desktop must still show its original selection. Return to Lock screen,
check the saved image and cancel a different preview. Verify pointer,
wheel and keyboard controls at 100%, 125% and 150% scaling. Repeat with
a personal desktop image. Lock screen still offers exactly 18 choices.

Run `nix build --no-link .#checks.x86_64-linux.desktop-config-size`.
The build checks the generated launcher arguments for every stock
image in both languages, including a linked language preference.
Missing or unrecognized keys select the localized Title. Test the
2560 × 1536 canvas with an inactive laptop display and a 1440p monitor,
an empty output response, and the full source with an active 4K monitor.
The launcher accepts only a catalogue key. It passes the resolved
store path and one transparent layer to
[swaylock-effects](https://github.com/jirutka/swaylock-effects/blob/v1.7.0.0/README.md#compose).
The session configuration omits the standalone default image so the
locker only decodes the selected background.

In a private Niri display, invoke the generated launcher and capture the
outer display without entering credentials. Check the live clock, localized
badge and glove over the chosen image. This checks presentation and the
locker's readiness signal. It does not exercise authentication.

### Dashboard layout

Open a single tiled terminal. The visible `workstation-status-rail`
reserves its own width. Check `niri msg layers` for one rail per output
and no separate `workstation-right-reservation`. Press `Super+I` and
compare the terminal width in `niri msg --json windows` before and after.
The rail should disappear and the terminal should expand and keep focus.
Compare the two clear gaps beside the date pill. Measure from the
World group's right edge to the date pill
and from the date pill to the status group's left edge. The gaps must
match before rounding. The groups have different widths, so the
display midpoint would leave more space on one side.

Click the date and check that the calendar opens directly below it.
Close it and restore the panel. Check the gaps again and confirm the
date returns to its first position. Compare the top of the first card
and the bottom of the last card with the initial desktop. A shift by
the height of the bar can leave the terminal size unchanged. Repeat
on a 1920 × 1080 display at 100% and 125% and a 2560 × 1440 display
at 100%, 125% and 150%.

Press `Super+Shift+I` or select tab 8 in Pause. Choose **Media only**.
The player should occupy the first slot at the top right. Add CPU
and Power, then hide CPU. Power should move to the top with the
player directly beneath it. Repeat with Gauges alone and with Gauges
and Media. Each selection starts at the same height and keeps the
same reserved width. Hiding the last section releases the column.
Press `Super+I` to restore the last selection.
Repeat with **Show all**, at 100%, 125% and 150% scale, and after
connecting another display. All outputs share the same selection.

Restart the test shell with the panel hidden. It should stay hidden,
then restore the previous selection on request. The shell saves both
values in `workstation/dashboard.ini` under `XDG_STATE_HOME` or
`~/.local/state` using [QtCore Settings](https://doc.qt.io/qt-6/qml-qtcore-settings.html).
While hidden, the panel must stop periodic CPU, memory, disk, network
traffic, GPU and player-position reads. The top bar still needs route,
audio and battery changes.

Check a reload from the calendar release (`391a46e7c`) and the first
interactive pill release (`ef13ab462`). Open and dismiss Pause before
and after replacing the files in a private shell. Quickshell must load
the new configuration without losing focus or reporting missing types,
settings errors or binding loops. Keep the inline component names from
`391a46e7c` in Pause and WorkspaceBar. Use an explicit local import for new types that
an existing shell may have missed when it scanned the directory.
Confirm that `quickshell ipc show` lists `dashboard` under `workspaceStatus`.
The earlier releases also answer `commandMenu searchReady`.
Toggle the dashboard through the new IPC target and verify the reserved
width changes before opening settings. A partially updated Pause must
leave the keyboard available until it can display its content.

Change the language with only the player visible, then restore all cards.
The player title must fit either layout. Hide the panel while CPU readings
arrive and check that the dial stops drawing. Restart in the hidden state
and verify that the player selection survives. Test a state directory
containing spaces, non-ASCII characters and literal `#`, `?` and `%`.
On the top bar, verify the icon and text move together without changing
the clickable width when battery, volume and interface labels change.

#### Interrupting dashboard motion

While the gauges move, run `quickshell ipc call motion toggle` to enable
reduced motion. The CPU, memory and battery gauges, the battery trail
and the card bars should show the latest readings immediately. Watch
the next few frames for a jump back. Toggle again and check that the
next change animates from the current value.

At `cd7479713`, disabling a [Qt Behavior](https://doc.qt.io/qt-6/qml-qtquick-behavior.html)
left its current animation running. A trial override reached 95% but
dropped to 57% on the next update. The [gauges](../../config/quickshell/HudGauges.qml)
and [bars](../../config/quickshell/WorkspaceStatus.qml) now
[bind the value again](https://doc.qt.io/qt-6/qtqml-syntax-propertybinding.html#creating-property-bindings-from-javascript)
when an active animation becomes ineligible. This stops the animation
and keeps future readings connected.

On 21 December, a private Niri session on the ThinkPad replayed
controlled readings with the real motion toggle at 100%, 125% and
150%. The toggle interrupted a 50% to 95% change after 99–109 ms.
The gauges held at 95% for 304–305 ms until the next sample. All
four values and three bars moved directly to 25%. With normal
motion restored, the gauges animated to 85%.
The [Qt check](../../dev/tests/WorkspaceStatusChecks.qml) also
interrupts the transition with a simulated session lock and checks
later frames. The owner's session stayed untouched. Private evidence
is in `rm/` and `rm-motion-d/` under
`daily-driver-state/validation/codex-resume-20261220/`.

#### Media-only playback

Open `Super+Shift+I` → **Media only**. Start a player that publishes
[MPRIS metadata](https://quickshell.org/docs/v0.3.2/types/Quickshell.Services.Mpris/MprisPlayer/).
Switch between square, landscape and portrait `file:///` covers.
The same square should fill with the center of each image. Check
that the art stays inside its frame without stretching and that
the card, controls and spectrum stay in place. Missing or remote art
keeps the note and must generate no network request. Confirm the title
and artist fit, and that the 16 bars respond to the sound at the
default output. Silence should let the bars settle.

Inspect `pw-dump` for one `workstation-spectrum` stream on the output
monitor. Switch sinks and verify the old capture exits before its
replacement starts. With no output, leave the analyzer stopped.
Pause, stop, hide the panel, lock or add another section. The analyzer
must exit in every case. Reduced motion should leave the cover visible
during playback with no analyzer. Hold Pause past the
[Qt long-press interval](https://doc.qt.io/qt-6/qml-qtquick-taphandler.html#longPressThreshold-prop).
It must fire once on release. Dragging away or changing players while
pressed must cancel the action.

The first ThinkPad replay used a private MPRIS player, a local Destiny Islands
cover and synthetic audio on isolated PipeWire sinks at 100%, 125% and
150%. The test compared control frames with eight output frames per
scale using Niri’s screen projection. All 16 bands changed. The lock
check used the private session’s lock marker. The owner’s audio and
player sessions stayed untouched.

Stock [mpv-mpris](https://github.com/hoyon/mpv-mpris/blob/master/mpris.c#L295-L320)
can send a cover inside a data URL. Play a local track with an embedded
PNG or JPEG. In **Media only**, check that the cover replaces the note.
The shell accepts these two formats up to 2,097,152 characters per
encoded URL. A remote URL, SVG, mismatched signature or longer data URL
must leave the note in place. The separate local file path still works.

On 20 December, mpv supplied a 465,274-character PNG URL for a test
FLAC. The original dashboard showed the note. With the fix, three
frames from the private ThinkPad display showed the same Destiny Islands
cover while all 16 bands changed. PipeWire reported one monitor during
playback and none after Pause. The Qt check also decoded both embedded
formats and three local file shapes at 100%, 125% and 150%.

#### Song titles and artists

On 21 December, the ThinkPad reproduced a spacing error with the
generated system and Home Manager fonts. At 1440p and 100%, the title
`音楽 · Dearly Beloved` and artist `下村陽子 · Yoko Shimomura` needed
27 and 24 logical pixels. The playing card allowed 25 and 21. On Pause,
the artist's row started inside the title's row. The previous test loaded
only the bundled fonts, so it missed the taller fallback glyphs.

The [desktop font rules](../../modules/system/base.nix) keep KHData and
Datascape JP first. For characters outside their coverage, the rules
prefer the existing Noto Sans CJK JP face. In both Japanese and English
locales, [Qt glyph runs](https://doc.qt.io/qt-6/qglyphrun.html#rawFont)
showed KHData for A and Datascape JP for 音. The face for 楽, 村, 陽 and
骨 changed from Noto Sans CJK KR to Noto Sans CJK JP.

The [layout test](../../dev/tests/WorkspaceStatusChecks.qml) now uses
the desktop fonts. It checks both lines against their text height, each
other, the spectrum and the controls. The ThinkPad passed at 100%, 125%
and 150% at both 1920 × 1080 and 2560 × 1440. At 1440p and 100%, the
artist's row ended five logical pixels above the spectrum.

For the visual check, mpv played a synthetic FLAC with the two labels
and an embedded emblem on a private Niri display at 1440p. At each scale,
two captures differed only inside the spectrum. PipeWire showed one
monitor on the test sink while playing and none after Pause. The compact
card kept both lines and the controls visible. This check used a silent
test output. Physical monitor audio remains open.

### Updating a running shell

Home Manager replaces links to the Nix store. The running shell can keep
watching the old files. After `linkGeneration`, an active Niri session
runs a short [user service](https://www.freedesktop.org/software/systemd/man/latest/systemd-run.html).
It compares the two managed configuration directories and checks that the
new files match the links in the home directory. Unchanged files, other
configurations and ambiguous instance lists must leave the session alone.

A shell with the [configuration IPC target](https://quickshell.org/docs/v0.3.2/types/Quickshell.Io/IpcHandler/)
does a [soft reload](https://quickshell.org/docs/v0.3.2/types/Quickshell/Quickshell/).
Check that the process stays the same and the readiness stamp changes.
Switch between the English and Japanese Home Manager links and confirm
that Pause shows the second language. Check Do Not Disturb, Drive Form
and a manual motion override. These [session properties](https://quickshell.org/docs/v0.3.2/types/Quickshell/PersistentProperties/)
survive a soft reload and reset at sign-out.

Leave a critical notification with a default action pending. Replay it
before the palette and lock check finish, with Do Not Disturb both on
and off. The prompt must stay hidden until the session is ready. Then
its action must work once. Repeat after dismissing the banner and after
invoking a resident action. Both messages must stay in the inbox without
a new prompt. Retain ordinary inbox items quietly and discard transient
messages. Quickshell reissues retained messages, so expiry timers restart.

An older shell lacks that target. Its replacement starts in a transient
unit tied to the graphical session. Only retire the previous instance
after the new process has loaded the palette and received its workspace
list. The notification service transfers to the new process. Pending
messages belong to the old process and cannot transfer on this first
upgrade. If readiness fails, remove the replacement and keep the old shell.
Signing out and back in loads the installed configuration.

Test the symlink swap separately from regular file replacement. Check
that exactly one instance remains, that it owns desktop notifications,
and that Pause returns keyboard focus. A private display with a simulated
service manager checks the shell transition. The next owner update must
still verify the Home Manager hook in the actual login session.

### Clock calendar

Start the shell with one focused workspace. Its first snapshot should
be silent. Press `Super+2` and check that the first arrival banner
appears without taking keyboard focus.

Change workspace, then immediately click the clock. Repeat with a new
window and with the keyboard shortcut. While the calendar is open,
`niri msg layers` must show neither `workstation-world-banner` nor
`workstation-world-travel`, even when the workspace changes again.
Escape must leave no stale banner. The next ordinary workspace change
should display its own arrival banner.

Open the calendar with `Super+Shift+C` on a focused output, then try the clock
on another output. Use the [islands](../images/islands-x86.png) and the local
`kingdom-hearts/kh-menu-reference.jpg` to compare the position, blue fill,
gold date and bright focus ring. Check the Re:Collection emblem and type
at 2560 × 1440, 125% and 150%. A change of month must leave the popup
under its clock. Check Sunday first in Japanese and Monday first in English.
The week follows the [Qt locale](https://doc.qt.io/qt-6/qml-qtqml-locale.html)
and the visible date uses the [local time zone](https://doc.qt.io/qt-6/qml-qtqml-date.html).

Keep the panel open across midnight. It should follow today until you browse
to another date, even if you click or confirm today. Selecting the gold date
or pressing `Home` resumes tracking. Try January 31 in a leap year and
in 2100. The next month ends on February 29 and 28 respectively. Scrolling
two months from January 31 should select March 31 whether the wheel sends
one event or two. Selecting another day resets that preference. Check the
[keyboard and pointer controls](../guides/keyboard.md#calendar), both sound
cues and Do Not Disturb. A click outside, including one on a second display,
must close the panel without activating the window beneath it.

With `niri msg --json layers`, check for one exclusive `workstation-calendar`
layer while browsing. Each other display should have a pointer-only
`workstation-calendar-backdrop`. Moving keyboard focus to a different
output closes the calendar. Repeat the shortcut while the calendar is open
to dismiss it. While Niri's focused output is unknown, the shortcut can
close a calendar but cannot open one. Clicking a clock still targets that
display. Open Overview with `Super+W`. The calendar must close and stay
closed if you try its shortcut in Overview. Leave Overview, reopen the
calendar, dismiss with `Esc` and type into the previous terminal.
Check again after unplugging the output, locking the session and opening
another menu. No calendar layer should remain. The panel uses Quickshell's
[LazyLoader](https://quickshell.org/docs/v0.3.2/types/Quickshell/LazyLoader/)
and shares the clock's minute updates.

### Dashboard and multi-display checks

Start the installed session with the Pause Menu closed. Compare the two
outputs with [the private ThinkPad workspace capture](../images/workspace-x86.png) at
100%, 125% and 150%. Check that the translucent rail stays readable while
windows scroll behind it, the workspace numbers follow their own output, and the three top
actions open Overview, Commands and Pause. Verify the same actions by key.
Open Commands from the second display, focus the first and select **次の世界**.
Only the display with the menu should advance. Removing that display must
leave the menu usable on the remaining screen.

#### Losing the last display

[Qt Wayland 6.12.0](https://github.com/qt/qtbase/blob/v6.12.0/src/plugins/platforms/wayland/qwaylanddisplay.cpp#L815-L820)
can add a [zero-size placeholder](https://github.com/qt/qtbase/blob/v6.12.0/src/gui/kernel/qplatformscreen.h#L132-L142)
before removing the last real screen.
[Quickshell 0.3.2](https://github.com/quickshell-mirror/quickshell/blob/v0.3.2/src/core/qmlglobal.cpp#L106-L133)
forwards the Qt screen list. The [shell](../../config/quickshell/shell.qml)
uses only screens with positive width and height. If one survives,
the launcher and Pause can move to it. If none survive, both unload,
the keyboard overlays close and Shotlock keeps a positive width.
An explicit [Situation Command](../../config/quickshell/SituationCommand.qml)
must expire on display loss. A valid notification can still offer its
own action when the screen returns.

On the ThinkPad, a private Niri session ran Quickshell with a test
screen list. At `59c22d36d` an empty list hid the open launcher but
left it loaded. Restoring the output gave it exclusive keyboard focus.
With the fix, test both an empty list and a zero-size placeholder.
Restore the real screen alongside the placeholder, then remove the
placeholder. Expect one bar, one wallpaper and one dashboard with
default settings. The terminal should keep focus until another explicit
menu request.

Push a Situation Command, remove the last display and reconnect within
its 12-second countdown. The private test found the old prompt still
active on reconnect before the fix. After the fix both screen lists
cleared the pending command and accepted a fresh one. The
[notification test](../../dev/tests/test_home_quickshell.py) checks that
the default action on a notification still works.

The private test also covered Pause, the launcher, the notification inbox,
Shotlock, the wallpaper picker, shortcuts, World, the calendar, held
Tab and both menus during close. A separate run started and reloaded
without a usable screen. Do Not Disturb and the test notification
survived. With the launcher open, scale changes to 125%, 150% and
100% preserved keyboard focus. The
[workspace tests](../../dev/tests/test_workspace_chrome.py) also
simulate losing one of two outputs. Check physical display removal
and [lid handling](../guides/installation-and-provisioning.md#check-displays-clamshell-mode-and-peripherals)
separately.

#### Check the dashboard edges

Keep the wallpaper, scale and camera fixed and remove application windows.
Save a 16:9 PNG per state in a private directory. Use `full.png` for all
sections, `clear.png` after `Super+I` and `restored.png` after pressing it again.
Use `section-N.png` for masks 1, 2, 4, 8, 16, 32, 64, 65, 96 and 126.
The first seven select CPU, memory, graphics, network, power, gauges and
media respectively. Each combination adds the selected values.

Run `python3 -B dev/check-dashboard-glass.py DIRECTORY` with Pillow.
The test ignores the top bar, which grows when the panel hides. It checks
the margins and all five gaps against the hidden view in 25 vertical
strips across the cards. It also checks the gap between CPU and media
when only that pair is visible.
Inspect the curved corners and the wallpaper through the cards at native size.
The Qt fixture rejects a shared backing and checks each rounded card’s
tint for all 127 nonempty selections. On the ThinkPad the previous full panel painted the right gutter
at 100%. The new full and compact layouts left it clear at all three scales.

At each scale open Commands, then Pause → `8` → Dashboard. Close Pause,
confirm the rail is visible and inspect the Quickshell log for a
`palette` override, binding loop, deprecation or QML error. The stock
profile from `5336201b3` passed those checks on 17 December in separate
Intel sessions on one private 2560 × 1440 output. The test portal logged
PipeWire disconnection during teardown. Repeat the checks on physical
outputs when testing the installed session.

Compare the CPU dial with successive `/proc/stat` samples, the free-memory
bar with `MemAvailable` and the storage bar with `df -PT /`. Verify mute,
volume and default-sink changes with both bars visible and no menu open.
The storage reading refreshes on unlock and at most once a minute during
normal sampling. Keep the session active while verifying an updated value.
[Quickshell requires a tracker for live PipeWire nodes](https://quickshell.org/docs/v0.3.2/types/Quickshell.Services.Pipewire/PwObjectTracker/).

On 17 December the private ThinkPad session at `5336201b3` used two
virtual sinks. With Pause closed, the volume pill followed the first
sink from 50% to 78% and showed its mute badge. Switching to the second
sink cleared the badge and showed 33%. One wheel step raised that sink
to 38%. Switching back restored the muted 78%. With the dashboard hidden
the pill still followed the change to an unmuted 50%. Compare each state
with `wpctl get-volume @DEFAULT_AUDIO_SINK@` on the test server.

Open Pause → `2` with one `Audio/Source` and one `Audio/Source/Virtual`
input. Check the media classes with `pw-dump`. The
[WirePlumber selection policy](https://github.com/PipeWire/wireplumber/blob/0.5.19/src/scripts/default-nodes/rescan.lua#L62-L70)
accepts both. The [stock package patch](../../pkgs/quickshell-virtual-source.patch)
maps both to the same Quickshell input role. Check that both names appear.
Open **入力元** and press `Enter` before moving left or right. No row
should have a `>` marker and the preference must stay unchanged. Repeat
with a playback monitor as the default and a single microphone available.
Choose an input with an arrow key and unplug it before confirming.
Press `Enter`, reconnect a device with the same PipeWire name and press
`Enter` again. The preference must stay unchanged and **再選択** must
remain visible even when the list empties. Repeat with an output under
**出力先**. Select a connected input with the arrow keys and confirm it.
Give two nodes the same display name. Match each bracketed
[PipeWire ID](https://quickshell.org/docs/v0.3.2/types/Quickshell.Services.Pipewire/PwNode/#id)
to `wpctl status`. Remove one node and check that the other loses its suffix.
Compare **使用中** with `wpctl status`. The [pinned PipeWire API](https://github.com/quickshell-mirror/quickshell/blob/v0.3.2/src/services/pipewire/qml.hpp#L94-L117)
distinguishes a preference from the current default. Check gain and mute
with `wpctl get-volume @DEFAULT_AUDIO_SOURCE@`. Confirm that the output
and its volume stay unchanged. Return to playback or close Pause and verify
that the shared tracker releases the input. Repeat with no input connected.

Include a configured playback monitor and a duplex node. WirePlumber
[considers both when selecting the source](https://github.com/PipeWire/wireplumber/blob/0.5.19/src/scripts/default-nodes/rescan.lua#L58-L72).
The input list must include a [duplex endpoint](https://github.com/quickshell-mirror/quickshell/blob/v0.3.2/src/services/pipewire/node.hpp#L112-L122)
and exclude playback-only nodes. Select a duplex node as the input and
check for **入出力共通**. Repeat with a different default output. Both
microphone keys and the Pause controls must leave playback unchanged
in both cases. Repeat with a playback monitor as the default source.

With a separate input, press `Super+Alt+M` twice. Check that only this
input toggles, with no change in gain or playback. Repeat using the
hardware microphone key while locked. Each binding starts
[`wpexec`](https://github.com/PipeWire/wireplumber/blob/0.5.19/docs/rst/man/wpexec.rst)
on demand. The [object manager](https://github.com/PipeWire/wireplumber/blob/0.5.19/docs/rst/scripting/lua_api/lua_object_manager_api.rst)
selects a physical or virtual source by its current PipeWire ID.
Verify that the process exits even if the audio service is unavailable.

The Intel clock reading uses the [i915 actual and RP0 frequency attributes](https://github.com/gregkh/linux/blob/v7.3.6/drivers/gpu/drm/i915/gt/intel_gt_sysfs_pm.c#L390-L412).
Compare MHz with `cardN/gt/gt0/rps_act_freq_mhz` under `/sys/class/drm`.
The bar scales the frequency against RP0. It does not measure utilization.
[An idle clock can read zero](https://github.com/torvalds/linux/blob/master/drivers/gpu/drm/i915/gt/intel_rps.c#L1994-L2032).
An absent counter must display a dash. Pause and resume playback, change
tracks, then close the last player. Only enable actions supported by the
[active MPRIS player](https://quickshell.org/docs/v0.3.2/types/Quickshell.Services.Mpris/MprisPlayer/).
With two players, pause and resume the second. Its title should remain
visible during the pause. Close that player and check that the controls
follow the remaining one.
The `media-playback` check runs the Home Manager build of mpv on a private
D-Bus session. It uses the [mpv MPRIS plugin](https://github.com/hoyon/mpv-mpris)
and two silent local tracks. [Playerctl](https://github.com/altdesktop/playerctl)
checks playback status and track identity after each command. Playerctl
is a test dependency. Verify the actual shortcuts with Quickshell running.

Leave the desktop untouched for ten seconds. Visible CPU and memory
meters should keep updating while unlocked. Hide the dashboard and
check that CPU and memory sampling stops. Restore the dashboard, lock
the session and check that sampling resumes only after unlock.

Send a notification with two actions, placing the [default action](https://specifications.freedesktop.org/notification/latest/basic-design.html)
second. Check that the Situation Command appears within 100 ms and that
`Super+R` [invokes](https://quickshell.org/docs/v0.3.2/types/Quickshell.Services.Notifications/NotificationAction/)
only the default action, once. Repeat with a resident notification.
`Super+Shift+R` should clear the prompt and leave the message in the inbox.
Replace the banner with a message without a default action. Expiry, screen
lock, Do Not Disturb and opening a menu must also leave no action behind.
Check an explicit command takes priority over a notification.

#### Screenshots and screen sharing

Start a share in LibreWolf. Leave the browser permission step in place.
In the [portal's source picker](https://github.com/emersion/xdg-desktop-portal-wlr/blob/v0.9.0/xdg-desktop-portal-wlr.5.scd),
check that a single available display still requires confirmation. Press
Esc and verify that no stream starts. Request again, use the
[keyboard picker](https://man.archlinux.org/man/fuzzel.ini.5.en) to choose
the source and press Enter. Check motion and orientation against two
different source frames. Stop sharing, verify node removal, and repeat
with the same portal backend process. Test a region screenshot separately.

Compare the selected rectangle with both a full capture and an independent
view of the display before and after capture. Report the number of
different pixels and the largest channel difference. Keep the
[private ThinkPad runs](phase-11-session-validation.md#thinkpad-portal-replay-on-december-20)
separate from tests on the internal panel and external monitors.

#### Network route changes

On Linux with unprivileged user namespaces, use Python 3.12 or later,
util-linux and iproute2. Run this from the checkout as a regular user.

```sh
unshare --user --map-current-user --keep-caps -- \
  python3 -IB dev/check-workspace-network.py "$(command -v workstation-network-status)"
```

[`unshare`](https://man7.org/linux/man-pages/man1/unshare.1.html)
maps your current user into a new user namespace. The check
[creates a network namespace](https://docs.python.org/3/library/os.html#os.unshare)
and verifies that it changed and contains only loopback before it
configures dummy links. [`setpriv`](https://man7.org/linux/man-pages/man1/setpriv.1.html)
drops capabilities for the listener. The links disappear on exit.

A route means an interface has an eligible default in the main routing
table. It does not prove Internet access. Check a lower-metric reject
route, IPv6-only connectivity, interface replacement and removal. The
listener prefers IPv4 and ignores source-specific, multipath and
policy-table routes. Compare transfer rates with successive byte counters
on the selected interface in `/proc/net/dev`. A counter reset or gap over
five seconds requires a new sample pair.

In the same private ThinkPad session, the panel showed `rail0` on IPv6
and `rail1` after an IPv4 default appeared. Lower-metric rejects on both
routes cleared the interface and both rates. After restoring the routes,
the dummy interface counted 129,750 transmitted bytes over about five
seconds. The panel showed 25 KiB/s. Removing `rail1` brought back
`rail0` without reusing the old rate. The final removal happened while
the dashboard was hidden. When reopened it showed a disconnected link.
This measures the local counter display. Physical link throughput and
network quality need separate measurements.

A second private run checked the lock signal without locking the laptop.
Creating `workstation-screen-locked` in the test runtime directory stopped
the shell's one route listener. It stayed stopped for a full sampling
interval. Removing the test marker restored one listener.

The `quickshell-qml` flake check executes the rate calculation through
[Qt's QML runtime](https://doc.qt.io/qt-6/qtqml-tooling-qml.html).
This catches calls outside the [QML JavaScript API](https://doc.qt.io/qt-6/qtqml-javascript-functionlist.html).

### One-time USB boot checks

The flake check verifies the discovery columns against the packaged
[`lsblk`](https://github.com/util-linux/util-linux/blob/v2.42.4/misc-utils/lsblk.c#L181).
Run the second command as a regular Linux user with access to the block
subsystem. The test uses [a temporary device tree](https://man7.org/linux/man-pages/man8/lsblk.8.html)
and never requests a reboot.

```sh
nix build --no-link .#checks.x86_64-linux.removable-boot-lsblk
python3 -IB dev/check-removable-boot.py "$(command -v lsblk)" modules/system/removable-boot.py
```

Both attachments must show the same drive and partition. Their fingerprints
must differ when only the kernel disk sequence changes. Run
`python3 -B -m unittest dev.tests.test_removable_boot` to exercise
replacement, cancellation and rollback with temporary files. These tests
do not establish firmware compatibility or successful live boot.

On 17 December the ThinkPad ran the test with the flake's util-linux
2.42.4. It recognized the synthetic USB twice and distinguished the two
attachments by `DISK-SEQ`. Replacement, cancellation, a changed firmware
entry and a competing one-time selection passed with simulated firmware.
The [owner's Kali boot and return](t14-hardware-discovery.md#5-read-only-live-usb-verification)
on 14 December used an earlier revision.
