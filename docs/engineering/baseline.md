# Initial size baseline

Measured from Git tree `ace6b7e890817f2d3120fea1a023821ea5aac1bd` on
2026-12-03. `git ls-tree -rlz HEAD` supplied raw blob lengths. This
baseline covers the committed candidate inputs and excludes untracked
reference-library work in the local checkout.

| Metric | Result |
| --- | --- |
| Authored daily-driver configuration | 0 bytes, 0 files |
| Authored daily-driver and coordination implementation | 0 bytes, 0 functional modules |
| Largest module, duplicate implementation, first-party dependency closure | None in baseline scope |
| Tracked offline library total | 83,261,343 bytes across 9,498 paths |
| Lock and reference metadata within library total | 100,928 bytes across 4 paths (`sources.lock`, `books.lock`, `catalogue.txt`, `electronics-src/asmvm.lock`) |
| Generated deployment configurations, executables and runtime dependencies | Unmeasured. No daily-driver build inputs at this revision. |
| NixOS and Home Manager closures, Nix store growth | Unmeasured. No flake or local Nix. |
| Deployed desktop asset bytes and T14 runtime budgets | Unmeasured. No desktop deployment or hardware acceptance run. |

The standalone library's committed source, content and built pages are in the
measured library total. Measure deployed assets by category when a profile
exists. The empty functional manifest records this baseline and must gain
ownership entries as soon as production configuration or engineering
coordination code is added.
