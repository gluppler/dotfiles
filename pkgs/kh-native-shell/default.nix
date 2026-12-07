{ lib
, stdenv
, pkg-config
, wayland
, wayland-protocols
, wayland-scanner
, wlr-protocols
, libxkbcommon
}:

stdenv.mkDerivation {
  pname = "kh-native-shell";
  version = "0.1.0";
  src = ./.;

  nativeBuildInputs = [
    pkg-config
    wayland-scanner
  ];

  buildInputs = [
    wayland
    wayland-protocols
    wlr-protocols
    libxkbcommon
  ];

  buildPhase = ''
    runHook preBuild
    wayland-scanner client-header "${wayland-protocols}/share/wayland-protocols/stable/xdg-shell/xdg-shell.xml" xdg-shell-client-protocol.h
    wayland-scanner private-code "${wayland-protocols}/share/wayland-protocols/stable/xdg-shell/xdg-shell.xml" xdg-shell-protocol.c
    wayland-scanner client-header "${wlr-protocols}/share/wlr-protocols/unstable/wlr-layer-shell-unstable-v1.xml" wlr-layer-shell-unstable-v1-client-protocol.h
    wayland-scanner private-code "${wlr-protocols}/share/wlr-protocols/unstable/wlr-layer-shell-unstable-v1.xml" wlr-layer-shell-unstable-v1-protocol.c

    CFLAGS="-std=c11 -O2 -Wall -Wextra -Werror -D_POSIX_C_SOURCE=200809L -I."
    LIBS="$(pkg-config --cflags --libs wayland-client xkbcommon) -lm"

    cc $CFLAGS -c kh_core.c -o kh_core.o
    cc $CFLAGS -c kh_render.c -o kh_render.o
    cc $CFLAGS -c xdg-shell-protocol.c -o xdg-shell-protocol.o
    cc $CFLAGS -c wlr-layer-shell-unstable-v1-protocol.c -o wlr-layer-shell-protocol.o

    cc $CFLAGS kh_wayland_main.c kh_core.o kh_render.o xdg-shell-protocol.o wlr-layer-shell-protocol.o -o kh-shell $LIBS
    cc $CFLAGS kh_greeter_main.c kh_core.o kh_render.o xdg-shell-protocol.o wlr-layer-shell-protocol.o -o kh-greeter $LIBS
    cc $CFLAGS kh_ctl.c -o kh-shell-ctl
    runHook postBuild
  '';

  installPhase = ''
    runHook preInstall
    mkdir -p "$out/bin"
    cp kh-shell kh-greeter kh-shell-ctl "$out/bin/"
    runHook postInstall
  '';

  meta = with lib; {
    description = "Ultra-low-RAM compiled C11 Wayland wlr-layer-shell Kingdom Hearts shell and greetd greeter";
    platforms = platforms.linux;
  };
}
