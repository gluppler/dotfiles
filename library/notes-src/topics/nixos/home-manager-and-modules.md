# Home Manager & Size-Capped Modules

Home Manager is integrated into the same NixOS flake via `home-manager.nixosModules.home-manager` (`useGlobalPkgs = true`, `useUserPackages = true`).

## Module Composition Patterns

- Pass shared design tokens (`khPalette`) and flake `inputs` via `specialArgs` and `home-manager.extraSpecialArgs`.
- Use `lib.mkDefault` in shared base modules (`modules/system/base.nix`) so host profiles (`hosts/vm/default.nix`, future ThinkPad T14 profile) can override cleanly without `lib.mkForce`.
- Register every first-party module in `docs/engineering/functional-modules.json` with a dedicated unit test and `<= 65,536` bytes total source size.
