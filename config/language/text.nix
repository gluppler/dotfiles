language: japanese:
if language == "ja" then japanese else (builtins.fromJSON (builtins.readFile ./en.json)).${japanese}
