> [!IMPORTANT]
> **Superseded Authority Notice (2026-12-04):** [docs/CONSTITUTION.md](CONSTITUTION.md) is the sole authoritative engineering constitution for this project. It supersedes conflicting provisions below while preserving valid historical requirements, completed work, and Amendments A1–A15.

# Project charter

This is the owner's project constitution, first recorded on 2026-12-01.
[Amendments](#amendments) record subsequent owner decisions and take precedence
where they address the same requirement.

---

# Reproducible Daily Driver — Project Constitution

Claude, Codex and Gemini share responsibility for designing, implementing, testing and maintaining the daily-driver configuration as equal peer orchestrators.

This daily-driver project is independent of the ARM 64kb operating system project. It adopts the sizecoding philosophy and module limits defined in A13.

## 1. Background

Previous OpenBSD and Linux dotfiles projects were unsuccessful, incomplete, difficult to maintain or did not meet my expectations.

I do not want another visually impressive configuration that becomes difficult to maintain, breaks during updates or depends on undocumented manual setup.

I am moving toward NixOS because I want a lightweight, reliable, reproducible and highly customizable daily driver that can be deployed across different machines.

Treat previous configurations as historical references, not authoritative implementations.

Identify what worked, what failed, what remains useful and what should be removed.

Do not blindly migrate previous dotfiles.

## 2. Primary objectives

Design a complete daily-driver environment that is:

- Reproducible.
- Lightweight.
- Reliable.
- Modular.
- Maintainable.
- Secure.
- Extensively customizable.
- Hardware-independent where possible.
- Suitable for software development and cybersecurity research.
- Suitable for low-level systems programming.
- Easy to install and recover.
- Easy to understand without AI assistance.
- Documented sufficiently for long-term manual maintenance.

Prioritize actual usability and maintainability over impressive configuration complexity.

## 3. Operating system selection

NixOS is the preferred operating system.

Use EGM to compare:

- NixOS with Home Manager.
- Conventional Linux with Nix and standalone Home Manager.
- Conventional Linux with traditional configuration management.
- Other approaches only when they offer a concrete advantage.

Evaluate application compatibility, reproducibility, hardware support, maintenance, reliability, resource usage, package availability, recovery and security.

Do not restart an endless distribution-selection discussion.

Proceed with NixOS unless evidence establishes a material blocker.

Maintain portable user configurations where reasonably possible so that selected tools can also be reproduced on conventional Linux.

## 4. Historical configuration audit

Discover the existing project repository and any previous OpenBSD or Linux configurations explicitly available within the project or provided by me.

Audit:

- Configuration structure.
- Installed packages.
- Shell configuration.
- Editor configuration.
- Terminal configuration.
- Window manager configuration.
- Compositor configuration.
- Themes.
- Fonts.
- Keybindings.
- Scripts.
- System services.
- Hardware assumptions.
- Installation procedures.
- Dependencies.
- Duplicate functionality.
- Hardcoded paths.
- Broken configuration.
- Unfinished implementations.
- Undocumented manual steps.

Classify each discovered component as:

- Retain.
- Simplify.
- Replace.
- Optional.
- Remove.
- Requires clarification.

Do not delete or overwrite historical configurations.

Do not scan unrelated private files or disclose credentials.

Produce an evidence-based migration report.

## 5. Engineering philosophy

Follow UNIX principles:

- Small, understandable components.
- Clear responsibilities.
- Composability.
- Minimal dependencies.
- Explicit configuration.
- Predictable behaviour.
- Separation of mechanism and policy.

Prefer built-in NixOS and Home Manager options over custom scripts.

Prefer straightforward Nix expressions over elaborate abstraction frameworks.

Do not create custom orchestration infrastructure, configuration languages, module generators or package managers unless demonstrably necessary.

Avoid unnecessary flake inputs, overlays and external repositories.

Every additional dependency must have a documented purpose.

Do not confuse lightweight with missing essential functionality.

## 6. Agent orchestration

Use federated multi-Elephant EGM and Herdr with Claude, Codex and Gemini as
equal peer orchestrators. Each peer can claim, design, implement, review or
integrate eligible work. No permanent or acting global lead is permitted.
Task ownership and temporary ownership of an individual integration are
explicit and recorded. No agent may approve its own work.

Use supported Herdr interfaces, installed EGM skills and isolated worktrees.
Check the shared local availability registry before any external dispatch or
native delegation. Follow [model routing](engineering/model-routing.md) for
quota checks, circuit breaking, checkpointing and explicit reactivation.
Unavailability allows the remaining eligible peers to continue independent
tasks through recorded ownership transfers.

Do not install additional agents or providers, or incur additional inference costs.

## 7. EGM workflow

Use the actual upstream EGM skills and protocols.

For existing configurations, use the EGM bootstrap workflow where appropriate.

For new architecture:

1. Brainstorm requirements and alternatives.
2. Produce a concept brief.
3. Draft the architecture specification.
4. Perform independent comprehension and adversarial design reviews.
5. Resolve findings.
6. Establish implementation readiness.
7. Obtain human approval.
8. Implement the approved architecture.
9. Perform independent implementation review.
10. Run actual validation.
11. Remediate failures.
12. Check specification drift.

Use native EGM reviewer personas and standards.

Do not simulate EGM merely by asking another agent whether a design looks good.

Goldfish design reviews must use genuinely fresh, isolated contexts.

A persistent peer session that participated in design discussions cannot serve as a fresh Goldfish.

Use supported fresh-context subagents or fresh review sessions and verify context isolation.

If fresh context cannot be established, report the limitation rather than claim the review passed.

Use proportionate review depth for small changes.

Do not force heavyweight reviews for trivial configuration edits.

## 8. Git and worktree policy

Use Git as the source of truth.

Use Herdr worktrees for isolated implementation and review.

Preserve existing committed and uncommitted changes.

Do not allow concurrent writers in the same checkout.

Record candidate commits for independent review.

Synchronize reviewers to the exact candidate commit.

Do not force synchronization over dirty or divergent worktrees.

Do not create unnecessary worktrees.

Do not delete old configurations, discard changes, push to remotes or merge without approval.

Never activate system configurations on my physical machines without explicit authorization.

## 9. Nix architecture

Prefer a conventional, understandable flake-based NixOS repository.

Use:

- flake.nix.
- flake.lock.
- Nixpkgs.
- Home Manager.
- Native NixOS modules.
- Explicit host configurations.
- Shared system modules.
- Shared home modules.
- Optional profiles.
- Hardware-specific modules.

Prefer an appropriate supported stable NixOS release as the default.

Use unstable packages selectively only when justified.

Pin inputs and maintain compatible Nixpkgs and Home Manager versions.

Do not mix incompatible package generations unnecessarily.

Use external hardware modules only when they solve a documented hardware problem.

Maintain system.stateVersion and home.stateVersion correctly.

Do not automatically increment stateVersion when upgrading Nixpkgs.

Separate personal preferences from hardware and system-specific settings.

Avoid hardcoded usernames, hostnames, paths, network interfaces, disk identifiers, monitor identifiers and GPU assumptions in shared modules.

## 10. Hardware portability

The shared configuration should be portable across supported machines.

A new machine should require only minimal host-specific configuration.

Support an extensible architecture for:

- Intel systems.
- AMD systems.
- NVIDIA-equipped systems.
- Integrated graphics.
- Hybrid graphics.
- Laptops.
- Desktops.
- Headless servers.
- x86_64-linux.
- aarch64-linux where supported.

My known hardware includes:

- ThinkPad T14 Gen 2 Intel.
- HP Omen 15 with NVIDIA GTX 1650.
- Apple Silicon MacBook M2 as a development and orchestration machine.

Treat these as candidate machines, not authorization to modify them.

Discover exact hardware specifications before defining deployable host configurations.

Do not assume the MacBook is a generic ARM Linux target.

Do not assume all GPUs, wireless devices, fingerprint readers, sleep states or firmware interfaces are interchangeable.

Separate:

- Bootloader configuration.
- Filesystems.
- Disk identifiers.
- Hardware drivers.
- GPU configuration.
- Power management.
- Network interface settings.
- Monitor configuration.
- Architecture.
- Hostname.

Provide a documented new-machine onboarding process.

Hardware discovery, disk layout selection and secret provisioning may require explicit human input.

## 11. Base system

Create a minimal but fully functional base system.

Include applicable support for:

- UEFI boot.
- Bootloader generations.
- Kernel and firmware.
- CPU microcode.
- Networking.
- Wi-Fi.
- DNS.
- Bluetooth where required.
- Audio.
- Graphics.
- Fonts.
- Locale.
- Timezone.
- User accounts.
- Authentication.
- Permissions.
- Printing and removable storage when required.
- System logging.
- Power management.
- Suspend and resume.
- Battery management.
- Thermal management.
- Firmware updates.
- Recovery.
- System diagnostics.

Use only required services.

Do not enable every available desktop service by default.

Audit enabled systemd services and their purpose.

Ensure necessary functionality is not accidentally removed in pursuit of lower resource consumption.

## 12. Graphical environment

Evaluate equivalent MangoWC and Niri prototypes for reliability,
maintainability, performance and the required desktop behavior (A13, A14).
Select one daily-driver compositor after independent verdicts and comparable
trials. Preserve extensive customization and a complete graphical session.

Preserve the selected desktop architecture across supported machines while
allowing hardware-specific settings.

Cover:

- Window management.
- Tiling and floating.
- Workspaces.
- Keyboard shortcuts.
- Monitor management.
- Scaling.
- External displays.
- Input devices.
- Clipboard.
- Screenshot tools.
- Screen sharing.
- XDG desktop portals.
- Notifications.
- Status bar.
- Application launcher.
- Wallpaper management.
- Lock screen.
- Idle management.
- Suspend and resume.
- Authentication prompts.
- Audio controls.
- Network controls.
- Bluetooth controls.
- Battery indicators.
- File manager.
- Authentication agent.
- Secret storage.
- XWayland where necessary.

Ensure a coherent graphical environment with consistent fonts, colours, icons, cursors, GTK and Qt appearance.

Avoid redundant launchers, bars, notification daemons and overlapping desktop utilities.

Prefer a small number of reliable components.

## 13. Appearance and customization

Do not arbitrarily select an aesthetic and apply it throughout the project without my approval.

Review the visual aspects of previous configurations.

Produce a coherent visual proposal covering:

- Colour palette.
- Typography.
- Terminal appearance.
- Status bar.
- Launcher.
- Notifications.
- Window borders.
- Gaps.
- Animations.
- Transparency.
- Wallpaper integration.
- Icon themes.
- GTK and Qt themes.

Make the theme centrally configurable.

Avoid duplicating colour values across numerous independent files.

Separate visual preferences from core system functionality.

Visual configuration must be replaceable without redesigning the operating system.

Provide lightweight defaults and optional graphical enhancements.

Ensure disabling animations, blur or other effects does not break the desktop.

Require my approval of the visual direction before finalizing the aesthetic.

## 14. Terminal and shell environment

Audit existing terminal configurations and preserve useful workflows.

Evaluate my existing tools, including:

- Zsh.
- Alacritty.
- tmux.
- Neovim.
- LazyVim.
- Git.
- Fastfetch.
- SSH.

Avoid replacing tools merely because an alternative is fashionable.

Provide consistent:

- Shell initialization.
- Environment variables.
- PATH management.
- Completions.
- Prompt configuration.
- Aliases.
- History.
- Session management.
- Clipboard integration.
- SSH integration.
- Terminal keybindings.

Measure shell startup performance.

Avoid unnecessarily loading large plugin collections.

Do not use incompatible or duplicated shell initialization mechanisms.

## 15. Editor and development environment

Provide a dependable development environment suitable for:

- Systems programming.
- C and C++.
- Rust.
- Go.
- Python.
- ARM Assembly.
- WebAssembly.
- Kernel development.
- Bare-metal development.
- Embedded systems.
- Electronics development.
- KiCad.
- DevOps.
- Distributed systems.
- High-performance computing.
- Web development.
- AI engineering.

Use project-specific Nix development shells for language toolchains and dependencies wherever practical.

Do not install every compiler, SDK and development framework globally.

Provide optional development profiles for relevant workloads.

Pin development dependencies where reproducibility matters.

Avoid duplicating package management between Nix and language-specific global package managers.

Ensure editors, debuggers and language servers work correctly with project environments.

## 16. Cybersecurity and hardware research

Provide optional isolated profiles for:

- Binary analysis.
- Reverse engineering.
- Debugging.
- Penetration testing in authorized environments.
- CTFs.
- Network analysis.
- Firmware analysis.
- Hardware research.
- Mobile security.
- SDR.
- Embedded development.

Evaluate existing tools such as:

- GDB.
- pwndbg.
- Ghidra.
- radare2.
- QEMU.
- Wireshark.
- Cross-compilers.
- Hardware debugging tools.

Do not pollute the daily-driver base system with every security tool.

Prefer project devShells, containers, isolated VMs and optional profiles.

Preserve USB and hardware debugging functionality through narrowly scoped permissions.

Do not weaken the security of the daily-driver host merely to make research tools easier to run.

## 17. Virtualization and containers

Provide optional, documented profiles for:

- KVM.
- QEMU.
- libvirt.
- virt-manager.
- Virtual networking.
- Containers.
- Rootless containers where practical.
- Development environments.
- Security research labs.

Evaluate Docker and Podman based on actual requirements.

Avoid enabling redundant virtualization or container services.

Do not automatically expose network services.

Keep vulnerable research environments isolated from personal data and the daily-driver environment.

## 18. Security and privacy

Use a practical secure-by-default configuration.

Evaluate and document:

- Disk encryption.
- UEFI Secure Boot where supported.
- Firewall.
- SSH configuration.
- Authentication.
- Screen locking.
- User privileges.
- Secrets management.
- Package provenance.
- System updates.
- Kernel security settings.
- Application sandboxing.
- Browser security.
- Network exposure.
- USB permissions.
- Backup encryption.

Do not add aggressive hardening settings without checking whether they break daily workflows, debugging, virtualization or hardware support.

Do not disable security mechanisms simply to silence errors.

Never commit plaintext secrets.

Never place secrets in the Nix store.

Evaluate sops-nix or agenix if declarative secrets management is necessary.

Do not deploy secret infrastructure unnecessarily for configuration that contains no secrets.

## 19. Personal data and persistence

Distinguish reproducible configuration from personal mutable data.

Document handling for:

- Documents.
- Project repositories.
- SSH keys.
- GPG keys.
- Browser profiles.
- Credentials.
- Application data.
- Saved sessions.
- Local databases.
- VPN credentials.
- Private configuration.

Do not claim NixOS generations replace personal data backups.

Provide a clear backup and restore strategy.

Use appropriate exclusions for caches and regenerable files.

Impermanence, immutable root filesystems, complex snapshot systems and advanced storage architectures are optional and require justification.

Do not adopt them merely because they are common in elaborate NixOS configurations.

## 20. Lightweight operation

Establish measurable performance and resource targets.

Measure:

- Idle RAM consumption.
- Idle CPU usage.
- Boot time.
- Login time.
- Shell startup time.
- Application startup time.
- Enabled system services.
- Background processes.
- Nix system closure size.
- Nix store growth.
- Number of flake inputs.
- Number of installed packages.
- Battery consumption where measurable.
- Desktop responsiveness.

Compare the proposed environment against an appropriate baseline on the same hardware or VM.

Do not invent benchmark results.

Do not enforce arbitrary memory targets without measuring the actual hardware and workload.

Identify unnecessary services and dependencies.

Retain functionality required for a complete daily driver.

## 21. Application selection

Select applications based on actual requirements rather than constructing a large package collection.

Cover essential daily-driver categories:

- Web browser.
- File manager.
- Terminal.
- Text editor.
- Document viewing.
- Archive management.
- Media playback.
- Network management.
- Password management.
- Image viewing.
- Communication.
- System monitoring.
- Backup.
- Development.

Avoid installing multiple applications for the same function unless justified.

Keep heavyweight, specialized or infrequently used applications optional.

Document application compatibility issues caused by the NixOS filesystem and packaging model.

Evaluate Flatpak, FHS environments, containers or other supported compatibility solutions only when needed.

Do not install unfree software indiscriminately.

## 22. System maintenance

Provide a simple and reliable maintenance workflow.

Include:

- Updating flake inputs.
- Reviewing dependency changes.
- Evaluating configuration.
- Building generations.
- Testing candidate configurations.
- Activating approved configurations.
- Rolling back.
- Recovering from a broken boot.
- Managing retained generations.
- Garbage collection.
- Store optimization.
- Updating Home Manager.
- Updating optional packages.
- Handling deprecated NixOS options.

Do not enable unattended system activation or aggressive automatic garbage collection without approval.

Retain an appropriate number of known-good generations.

Do not remove recovery options just to save disk space.

## 23. Repository structure

Prefer a small, understandable repository structure.

Suggested layout:

flake.nix
flake.lock
hosts/
modules/system/
modules/home/
profiles/
themes/
assets/
dev/tests/
docs/
CLAUDE.md
AGENTS.md
README.md

Adapt this structure to actual requirements.

Do not create dozens of empty directories or unnecessary abstraction layers.

Use clear module names and explicit imports.

Document where each class of configuration belongs.

A competent Linux user should be able to understand and modify the repository without needing to learn a custom framework.

## 24. Documentation

Persist the project requirements and architecture so they survive conversation resets.

Maintain:

- Project charter.
- Architecture specification.
- Historical configuration audit.
- Architecture decision records.
- Hardware support matrix.
- Package and service rationale.
- Installation guide.
- New-machine onboarding guide.
- Configuration guide.
- Theme customization guide.
- Development environment guide.
- Maintenance guide.
- Rollback and recovery guide.
- Backup and restore guide.
- Test results.
- Known limitations.
- Current progress.

Keep concise AGENTS.md, CLAUDE.md and GEMINI.md onboarding files referencing canonical documents.

Do not duplicate the entire project charter across numerous agent instruction files.

Preserve existing documentation and instructions.

## 25. Validation

Require actual validation rather than assuming valid-looking Nix code works.

Use appropriate checks, including:

- Nix formatting.
- Nix evaluation.
- Flake checks.
- Module evaluation.
- Host-specific configuration evaluation.
- System closure builds.
- Home Manager builds.
- Dependency consistency.
- Configuration conflict detection.
- Secret scanning.
- NixOS integration tests.
- Virtual-machine boot tests.
- Service health.
- User login.
- Graphical session.
- Networking.
- Audio.
- Display behaviour.
- Terminal startup.
- Development environment activation.
- Rollback testing.
- Reproducibility checks.

Distinguish evaluation, successful builds, simulated tests, VM tests and physical hardware tests.

A successful Nix evaluation is not proof that a graphical desktop works.

A successful VM test is not proof that suspend, GPU acceleration or Wi-Fi works on physical hardware.

Record exact commands, exit codes and tested commit SHAs.

If the current development host is macOS, use an appropriate authorized Linux VM or Linux builder for Linux-specific builds and runtime tests.

Do not claim Linux builds were performed when only macOS-side evaluation succeeded.

## 26. Deployment safety

Do not automatically:

- Install NixOS on a physical machine.
- Partition disks.
- Format filesystems.
- Change boot entries.
- Modify the host's existing operating system.
- Activate system configurations.
- Overwrite existing home directories.
- Change SSH access.
- Enable public network services.
- Delete previous generations.
- Deploy to remote machines.

Prepare and validate deployment instructions first.

Physical activation requires explicit authorization.

Prefer building and testing candidate configurations before switching.

Maintain a documented recovery path.

## 27. Acceptance criteria

The project is successful when:

- The repository has a clear and maintainable architecture.
- Historical configurations have been audited.
- The operating system selection is justified.
- Nix dependencies are pinned.
- Shared and hardware-specific configuration are separated.
- Required host configurations evaluate and build.
- A minimal installation successfully boots in a supported VM.
- The selected graphical environment is complete and functional.
- The visual direction has been approved.
- Essential daily-driver functionality has been verified.
- Development and security tools are organized into optional profiles.
- Resource usage has been measured.
- Secrets are handled safely.
- Installation is reproducible.
- New-machine onboarding is documented.
- Maintenance is straightforward.
- Rollback and recovery are tested.
- Independent engineering review by an eligible peer has passed.
- Known hardware-specific limitations are documented.
- Physical hardware acceptance is tracked separately from VM validation.

Do not declare completion based solely on configuration generation.

Do not stop after creating a few Nix files.

## 28. Authoritative references

Use current official documentation and verify options against the pinned package versions.

https://nixos.org/manual/nixos/stable/

https://nix.dev/

https://search.nixos.org/options

https://search.nixos.org/packages

https://nix-community.github.io/home-manager/

https://github.com/NixOS/nixos-hardware

https://wiki.nixos.org/

https://wiki.hypr.land/

https://github.com/hyprwm/Hyprland

https://github.com/google/elephant-goldfish-model

https://herdr.dev/

Use community configurations as inspiration, not authoritative technical specifications.

Do not copy another user's entire configuration architecture.

## 29. Immediate action

Begin with read-only discovery.

Inspect the current repository, available historical configurations, Git worktrees, Herdr agents, installed EGM skills and available development tools.

Persist this constitution into the project documentation.

Create a historical configuration audit.

Identify actual daily-driver requirements and unresolved preferences.

Use EGM to prepare a proposed architecture and migration roadmap.

Route independent architecture and maintainability analysis to an eligible peer.

Resolve conflicting findings.

Produce a concise comparison of operating system approaches.

Recommend a NixOS architecture unless concrete evidence establishes a blocker.

Present the proposed package selections, desktop components, module structure, hardware profiles, testing strategy and maintenance workflow.

Identify decisions requiring my approval, particularly the desktop aesthetic, physical installation targets, storage layout and security policies.

Do not implement an unapproved architecture.

Stop at the initial EGM design approval checkpoint and provide a complete report.

I will provide the implementation goal after approving the design.

---

## Amendments

### A1 — Visual direction and desktop design (2026-12-01)

Owner's words: "i want linux-dotfiles's theme and overall design for this
project."

The visual direction for section 13 is the Kingdom Hearts theme and desktop
design of `../linux-dotfiles` (its `desktop/` folder and `AGENTS.md` design
rules). This answers "which aesthetic". The individual choices this still
leaves open are listed in the architecture proposal. Section 13's other rules
still apply: the theme must be configured in one place, kept separate from
system functionality, and replaceable.

### A2 — Offline documentation content (2026-12-01)

Owner's words: "i just want the offline docs we made from freebsd-dotfiles
inside this project" and "you dont need the nostromo-reader just the entire
offline docs content since it is made as an ineractive and visual
representation of all of the electrical engineering, and hardware hacking and
or other stuff we wrote for it".

The offline documentation content from `../freebsd-dotfiles` is part of this
project. It lives in [`library/`](../library/README.md). The `nostromo-docs`
reader, its man page and its menu integration are not carried over.

### A3 — Purpose of the library, and the earlier projects (2026-12-01)

Owner's words: "i have given up on those dotfiles since they werent what i
wanted but they had pieces of things that i liked and cherish like the offline
docs from freebsd because i wanted an easier way of being able to practice my
engineering and hardware hacking completely offline and i hope the current
offline docs have the quizzes, tests, and exams i requested unless it never
finished."

The library exists so the owner can practise engineering and hardware hacking
with no network. Quizzes, tests and exams are part of what was requested. The
earlier projects are abandoned; only the pieces the owner names are carried
forward.

### A4 — Kingdom Hearts without limits (2026-12-01)

Owner's words: "for the linux-dotfiles i just really liked kingdom hearts and
wanted to design my dotfiles around that theme with no limits".

The whole system is designed around the Kingdom Hearts theme, from boot to
desktop to terminal tools. Section 13 still applies to how it is built: one
central theme, separate from system function, effects that can be switched
off without breaking anything, and no copyrighted assets in Git.

### A5 — Tailscale for VPN (2026-12-01)

Owner's words: "we are also switching to tailscale for the vpn".

Tailscale replaces the WireGuard setup of the earlier projects.

### A6 — A full browser, themed (2026-12-01)

Owner's words: "we will be using an actual search engine for this dotfiles
instead of how we have been doing it for the other dotfiles. search engine
will be just firefox or librewolf and must be customized to fit the kingdom
hearts theme."

The browser is Firefox or LibreWolf, not a minimal browser like the earlier
projects' surf or qutebrowser. Which of the two is an open decision. Either
way it is styled to the Kingdom Hearts theme.

### A7 — Full electrical engineering coverage in the library (2026-12-01)

Owner's words: "im not sure if the offline docs cover the full electrical
engineering content i asked for like the black magic smith chart etc".

The owner expects the guide to cover more than it does, including the Smith
chart and the "black magic" of high-speed and RF design. The gap analysis is
in `docs/proposal/library-coverage.md`.

### A8 — A full setup for the whole distribution (2026-12-01)

Owner's words: "it should be a full setup for the entire distro".

Given in reply to the Goldfish brief's suggestion of a minimal desktop first.
The target is the complete distribution setup described in this charter. Work
may still be staged, but no stage redefines the target as a reduced system.

### A9 — The offline library is the main priority (2026-12-01)

Owner's words: "do we have everything for our offline docs? main priority
should be that", and "since we are using nixos for the new dotfiles, we can
still look into the linux dotfiles but again focus on the offline docs since
they will be used for another bigger project. Make sure we have everything
for the offline docs".

The offline library comes first. It will also be used by a larger project, so
it stays self-contained in `library/`, with its requirements in
`library/REQUIREMENTS.md` and its contents and gaps in `library/INVENTORY.md`.
This replaces the November instruction to update the docs only after all
other work. The owner's original library requests from November 2026 were
found in the freebsd-dotfiles session records and are quoted in
`library/REQUIREMENTS.md`; they supersede the guesswork in
`docs/proposal/library-coverage.md`.

### A10 — Jon's Arm Reference is part of the library (2026-12-01)

Owner's words: "no i want Jon's Arm reference either that or this project is
dead. non-negotiable", after "i also own the MHHC github org page but thats how
it is since i would like to keep it that way as i dont care about copyright
since my philisophy on this is just knowledge should be free".

The Markdown archive of Jon's Arm Reference (version 2026.09) is committed in
`library/arm-reference/` and is part of the library, including for the larger
project. The owner was told before deciding: every page carries Arm's
copyright notice, the archive has no licence, the source site is closing at
Arm's request, and this repository is public, so a takedown notice could
disable it. The archive stays in its own folder with `NOTICE.md`, so it can be
updated or removed on its own. Other material keeps the existing rule: only
what its licence allows is committed.

Later on 2026-12-01 the owner asked: "convert the jon's arm references into
the same .html files like the offline docs" and "so we dont have to point it
back to the source website and can keep the contents offline". The Markdown
archive moved unchanged to `library/arm-src/archive/`; `library/arm-src/build.py`
builds the pages in `library/arm-reference/` without the links back to the
website; `library/arm-src/NOTICE.md` replaces the notice.

### A11 — Library chapters are rewritten from the owner's textbooks in our own words (2026-12-01)

Owner's words, after the textbooks themselves were declined for the repository:
"unless you can use the books to rewrite it into our own contents", then "for
the books contents if rewritten as our own, it must retain the full details of
its contents perfectly. I do not want it to miss out on any single detail".

Chapters are written from the owner's textbooks as original prose, equations,
worked numbers, figures and code. They are complete on substance: every
result, condition and method the source covers for that topic. Nothing is
copied: no text, figures, problems or solutions. Each section cites its sources
by chapter, section and page. The textbooks themselves stay outside the
repository.

### A12 — Turnable 3D figures and code in five languages (2026-12-01)

Owner's words: "add multiple perspectives like 3d if applicable for the
page/reference", then "by 3d i meant like i can drag and move it around to see
the different angles", "and to also see what each equation, law, or algorithm
looks like when interpreted on a 3d plane", then "okay so the 3d
interpretation should only be used if its applicable for that law or equation
or algorithm" and "the ones with lines and curves and proper angles are really
good. the ones with the paper folds are not good". On code: "we still dont
have code examples for all of the electronics guide especially for verilog and
such for the equations" and "we still missed out on the language examples for
all of the pages".

* Library pages may carry one inline script, `viewer.js`, which turns 3D
  figures. The page's security policy allows it by its SHA-256 hash alone; it
  loads nothing and stores nothing. Every page still reads in full without it.
  `build.py --check` fails if a page's policy does not match its script.
* A 3D view is added only where the meaning is a shape in space: rotations,
  frames, arms, helices, paths, cubes, physical cutaways. Surfaces z = f(x, y)
  are not used; those equations stay as 2D graphs.
* Every chapter's equations get worked programs in C, Rust, Go, Python and
  Verilog that print identical output, checked by `build.py --check-code`.


### A13 — Sizecoding, resource budgets and quota circuit breakers (2026-12-03)

This amendment applies to the whole independent daily-driver project. Retain
the complete usable, reproducible and extensively customizable NixOS target,
prior owner decisions and completed work. Continue the offline library and
technical documentation as the priority under A9.

- Every meaningful first-party configuration or implementation module has a hard
  limit of 64 KiB (65,536 bytes) for authored uncompressed source and applicable
  uncompressed deployment outputs and release executables. Account for all
  owned source and generated implementation. Enforce the cap by functional
  module and dependency. Measure aggregate size, closure and growth. Preserve
  functionality and maintainability. [Sizecoding policy](engineering/sizecoding.md)
- Reproduce meaningful Kingdom Hearts interaction mechanics with shared
  Quickshell/QML primitives and equivalent MangoWC and Niri prototypes.
  Evaluate both against the Hyprland baseline and validate proposed budgets
  on the ThinkPad T14 Gen 2 Intel with 24 GB RAM. [Resource policy](engineering/resources.md)
- Keep the federated multi-Elephant EGM and Herdr architecture authoritative.
  Claude, Codex and Gemini are equal peers. The same circuit breaker applies to
  direct work and native subagents, with shared quota deductions, no retry or
  recovery probing, drain mode at 10%, and a final engineering shutdown reserve
  at 5%. Recovery requires explicit reactivation, trusted recovery evidence or
  human authorization for one check. [Model routing](engineering/model-routing.md)
- Review enforcement architecture with a fresh independent EGM Goldfish before
  owner approval and implementation. Require deterministic size and dispatch
  gates, mocked quota tests, and separate evidence for live integration and
  hardware measurements. [Enforcement proposal](proposal/engineering-enforcement.md)


### A14 — Select between MangoWC and Niri (2026-12-03)

The owner ruled out Hyprland for the daily driver because it uses too many
resources and its footprint grows too quickly. Hyprland serves as historical
context. MangoWC and Niri remain the two candidates for equivalent testing.
Niri is a suggestion for the first trial. Independent peer verdicts,
comparable evidence and owner approval are required to select one.


### A15 — Standardize non-electronics reference layouts (2026-12-03)

Use the project’s offline edition of Jon’s Arm Reference as the layout and
design baseline for the other offline references. Keep each reference in
its own directory. The electronics guide keeps its existing layout.
See the [library requirements](../library/REQUIREMENTS.md).
