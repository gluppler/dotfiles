{ niri }:

assert niri.version == "26.04";
niri.overrideAttrs (old: {
  patches = (old.patches or [ ]) ++ [
    ./niri-v26.04-workspace-projection.patch
    ./niri-v26.04-scene-input.patch
    ./niri-v26.04-grab-and-warp-input.patch
    ./niri-v26.04-render-remedies.patch
  ];

  postPatch = (old.postPatch or "") + ''
    smithaySources=("$cargoDepsCopy"/source-git-*/smithay-0.7.0)
    if [[ "''${#smithaySources[@]}" -ne 1 || ! -d "''${smithaySources[0]}" ]]; then
      echo "Expected one vendored Smithay 0.7.0 source directory" >&2
      exit 1
    fi
    patch --directory="''${smithaySources[0]}" --strip=1 --batch --forward --fuzz=0 \
      --input=${./smithay-ff5fa7d-scene-input.patch}
  '';
})
