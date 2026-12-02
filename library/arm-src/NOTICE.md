# Notice: Arm reference pages

* **What this is:** the source of the library's Arm reference. `archive/` is the Markdown archive of Jon's Arm Reference, the Armv8-A and Armv9-A instruction set and system register reference, version 2026.09: 4,285 pages and 7 figures, kept unchanged. `build.py` turns it into the pages in `../arm-reference/`.
* **Copyright:** every page of the source site states "Copyright © 2010-2026 Arm Limited or its affiliates." The archive carries no licence. Each generated page repeats Arm's copyright line in its footer.
* **Source of this copy:** the 64kb project of the Malaysia Hardware Hacking Community, `arm-reference/` at commit `85783f9be89c5d58b9bd8f0cb10c81e75fd66459`, copied unchanged on 2026-12-01. The site it was made from, arm.jonpalmisc.com, states that it closes on 2026-12-04 at Arm's request.
* **What the build changes:** each page gets the electronics guide's look and a header with the index it belongs to and the previous and next page. The "Source" links back to the website are dropped, so no page links off the machine. Figures are embedded in their pages. Field names in register field tables link to the section that describes them. The text itself is not edited.
* **Why it is here:** the owner's decision, charter amendment A10 and decision 0010 in `docs/decisions.md`.
* **Checks:** `python3 -I build.py --check` rebuilds every page in memory and exits 1 if a committed page differs or a page is left over. The build stops on a broken link or on Markdown it does not understand.
