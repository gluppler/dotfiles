{ niri, fetchpatch2 }:

assert niri.version == "26.04";
niri.overrideAttrs (old: {
  passthru = (old.passthru or { }) // { expandSingleColumn = true; };
  patches = (old.patches or [ ]) ++ [
    ./niri-v26.04-workspace-projection.patch
    ./niri-v26.04-scene-input.patch
    ./niri-v26.04-grab-and-warp-input.patch
    ./niri-v26.04-render-remedies.patch
    (fetchpatch2 {
      name = "niri-shm-stride-and-offset.patch";
      url = "https://github.com/niri-wm/niri/commit/de3b9b4663d8ffb9331ff4d14547ddc2aded5076.patch";
      hash = "sha256-JJidjFJIXn7Ac+xxQk0I1eQzVMrT9BeQdbu9ctll0rQ=";
    })
    (fetchpatch2 {
      name = "niri-ext-image-copy-capture.patch";
      url = "https://github.com/niri-wm/niri/commit/849c576ffc902c9a6f249d9371a1e95fb63cf553.patch";
      excludes = [ "docs/*" ];
      hash = "sha256-Z2ET+2b11eQ84wKfYiQS24MVP+l0YsD20LhyBarFa2Y=";
    })
    ./niri-v26.04-image-copy.patch
    ./niri-v26.04-expand-single.patch
    ../niri-v26.04-local-config-watch.patch
    ./niri-v26.04-calendar-backdrop.patch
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
