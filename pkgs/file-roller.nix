{ file-roller, nautilus, runCommand }:

let
  extension = runCommand "libnautilus-extension-${nautilus.version}" {
    outputs = [ "out" "dev" ];
  } ''
    mkdir -p "$out/lib" "$dev/lib/pkgconfig" "$dev/nix-support"
    cp -L ${nautilus}/lib/libnautilus-extension.so.4 "$out/lib/"
    ln -s libnautilus-extension.so.4 "$out/lib/libnautilus-extension.so"
    printf '%s\n' "$out" > "$dev/nix-support/propagated-build-inputs"
    substitute ${nautilus.dev}/lib/pkgconfig/libnautilus-extension-4.pc \
      "$dev/lib/pkgconfig/libnautilus-extension-4.pc" \
      --replace-fail "${nautilus}" "$out"
  '';
in
(file-roller.override { nautilus = extension; }).overrideAttrs (old: {
  mesonFlags = (old.mesonFlags or [ ]) ++ [ "-Dnautilus-actions=enabled" ];
  disallowedRequisites = (old.disallowedRequisites or [ ]) ++ [
    nautilus
    nautilus.dev
    extension.dev
  ];
})
