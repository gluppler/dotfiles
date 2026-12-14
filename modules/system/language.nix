{ config, lib, ... }:

let
  locale = { en = "en_US.UTF-8"; ja = "ja_JP.UTF-8"; };
in
{
  options.workstation.language = lib.mkOption {
    type = lib.types.enum [ "en" "ja" ];
    default = "en";
    description = "Default desktop language for the shell, splash, sign-in, lock screen, Journal, Neovim and system locale. Each user can switch with workstation-language.";
  };

  config.i18n = {
    defaultLocale = locale.${config.workstation.language};
    supportedLocales = [ "en_US.UTF-8/UTF-8" "ja_JP.UTF-8/UTF-8" ];
  };
}
