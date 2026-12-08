{
  programs.librewolf = {
    enable = true;
    policies.SearchEngines = {
      Default = "DuckDuckGo";
    };
    settings = {
      "privacy.resistFingerprinting" = true;
      "privacy.clearOnShutdown.offlineApps" = false;
      "privacy.clearOnShutdown_v2.cookiesAndStorage" = false;
    };
  };
}
