# Kingdom Hearts Reference Inventory

Inspected from the canonical primary worktree on 2026-12-04.

## Discovery and Git Status

From any linked agent worktree, resolve the primary checkout dynamically:

```sh
primary_worktree=$(git worktree list --porcelain | sed -n '1s/^worktree //p')
asset_reference_dir="$primary_worktree/kingdom-hearts"
```

- **Resolved path:** `<primary_worktree>/kingdom-hearts` (resolved dynamically via `git worktree list --porcelain` line 1)
- **Gitignore rule:** `.gitignore` line 6 (`/kingdom-hearts/`)
- **Tracked paths in Git:** 0 (none; kept local per Constitution Sections 5 and 41)

## Top-Level Contents

| Entry | Kind / Size | Notes |
| --- | --- | --- |
| `Opening_Menu_KH.png` | Static screenshot | Vertical Command Menu, compact focus marker, distinct unavailable states |
| `Opening_Menu_KHFM.png` | Static screenshot | Kingdom Hearts Final Mix opening menu layout |
| `kh-menu-reference.jpg` | Static screenshot | Kingdom Hearts III menu highlight and lower description strip |
| `Kingdom-Hearts-ReCollection.zip` | Archive (402,400,740 bytes) | Owner-supplied Televo Re:Collection archive |
| `Kingdom Hearts ReCollection/` | Unpacked directory (with embedded `.git`) | Contains `Detailed/`, `Minimal/`, `Fonts/`, `Progression/`, `Sound Effects/`, `Wallpapers/`, `Logo.png`, `Preview.png`, `Read Me.txt` |

## Televo Re:Collection Fonts (`Fonts/Font Info.txt`)

Available in `.otf` and `.woff2` (`Fonts/Optimised for Websites/`):

| Font | Intended Use | Author |
| --- | --- | --- |
| `KHMenu` | Start Menu Font | Televo |
| `KHGummi` | Gummiship Font | Televo |
| `KHTitle` | Title Screen Logo Font | Televo |
| `KHData` | Datascape Font | Televo |
| `KHScala` | Scala ad Caelum Font | Televo |
| `KHScalaScript` | Scala ad Caelum Cursive Font | Televo & Breezyfeather |

## Licensing and Asset Budget Rules

- `Kingdom Hearts ReCollection/Read Me.txt` states Re:Collection is a free community archive of art assets and custom fonts created by Televo; credit is appreciated if used publicly.
- Neither the ZIP nor unpacked Re:Collection assets or Square Enix screenshots may be committed to Git.
- Any deployed profile selecting a subset of assets must declare an explicit per-category byte budget in [docs/engineering/functional-modules.json](../engineering/functional-modules.json).
- VM checks and exact-commit reviews must continue to work with `kingdom-hearts/` absent via the asset-free fallback profile.
