{ callPackage, fetchurl, lib, python3, runCommand, khPalette, wallpaper }:

let
  recodedHeart = fetchurl {
    name = "kh-recoded-logo.png";
    url = "https://raw.githubusercontent.com/Televo/kingdom-hearts-recollection/3a712e83ecbb95e871109a52396d3fda8e7cc67a/Detailed/Logos/KH%20ReCoded%20Logo.png";
    hash = "sha256-+8FhSLsSOaGZSl1xR8BjEjsMrgK7ji0W2XUv8xzLjS0=";
  };
  keyblade = fetchurl {
    name = "kh-keyblade.png";
    url = "https://raw.githubusercontent.com/Televo/kingdom-hearts-recollection/3a712e83ecbb95e871109a52396d3fda8e7cc67a/Minimal/Config/Keyblade.png";
    hash = "sha256-Aqltuk+H7uzqM+u6wCwPlZXGMBP+yHakOCNb9DIpqnE=";
  };
  stockFonts = callPackage ../../pkgs/recollection-stock-typography { };
  lockPython = python3.withPackages (p: [ p.pillow ]);
in
lib.genAttrs [ "en" "ja" ] (language: runCommand "kh-lock-backdrop-${language}" { nativeBuildInputs = [ lockPython ]; LOCK_LANGUAGE = language; } ''
  mkdir -p "$out"
  python3 - ${wallpaper} ${recodedHeart} ${keyblade} ${stockFonts} "$out" \
    "${khPalette.surface0}" "${khPalette.surface1}" "${khPalette.border}" \
    "${khPalette.accentGold}" "${khPalette.accentMutedGold}" \
    "${khPalette.textPrimary}" "${khPalette.textHighlight}" "${khPalette.textMuted}" <<'PY'
  import os
  import sys
  from PIL import Image, ImageDraw, ImageFont

  wp_path, heart_path, emblem_path, fonts_dir, out_path, *colors = sys.argv[1:]
  surface0, surface1, border, gold, gold_dim, text_primary, text_hi, text_muted = colors

  def rgb(hex_str):
      h = hex_str.lstrip("#")
      return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

  w, h = 2560, 1440
  with Image.open(wp_path) as raw_wp:
      wp = raw_wp.convert("RGBA")
      scale = max(w / wp.width, h / wp.height)
      nw, nh = int(round(wp.width * scale)), int(round(wp.height * scale))
      wp = wp.resize((nw, nh), Image.Resampling.LANCZOS)
      left = (nw - w) // 2
      top = (nh - h) // 2
      base = wp.crop((left, top, left + w, top + h))

  s0 = rgb(surface0)
  scrim_row = Image.new("RGBA", (w, 1))
  scrim_px = []
  for x in range(w):
      if x <= 900:
          a = 200
      elif x >= 2000:
          a = 105
      else:
          t = (x - 900) / 1100.0
          a = int(round(200 - 95 * t))
      scrim_px.append((s0[0], s0[1], s0[2], a))
  scrim_row.putdata(scrim_px)
  base = Image.alpha_composite(base, scrim_row.resize((w, h), Image.Resampling.NEAREST))

  overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
  draw = ImageDraw.Draw(overlay)

  cx, cy = w // 2, h // 2
  s1 = rgb(surface1)
  for r in range(220, 0, -4):
      t = 1.0 - (r / 220.0)
      alpha = int(round(145 * (t ** 1.6)))
      draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(s1[0], s1[1], s1[2], alpha))

  b_rgb = rgb(border)
  draw.ellipse((cx - 182, cy - 182, cx + 182, cy + 182), outline=(b_rgb[0], b_rgb[1], b_rgb[2], 115), width=2)

  for side in (-1, 1):
      for step in range(154):
          px = cx + side * (196 + step)
          alpha = int(round(190 * (1.0 - step / 154.0)))
          draw.line((px, cy, px + side, cy), fill=(b_rgb[0], b_rgb[1], b_rgb[2], alpha), width=2)

  g_rgb = rgb(gold)
  gd_rgb = rgb(gold_dim)
  def diamond(dx, dy, rad, fill):
      draw.polygon([(dx, dy - rad), (dx + rad, dy), (dx, dy + rad), (dx - rad, dy)], fill=fill)

  diamond(cx - 196, cy, 6, (*g_rgb, 240))
  diamond(cx + 196, cy, 6, (*g_rgb, 240))
  diamond(cx, cy - 182, 5, (*gd_rgb, 220))
  diamond(cx, cy + 182, 5, (*gd_rgb, 220))

  with Image.open(heart_path) as raw_heart:
      heart = raw_heart.convert("RGBA")
      bbox = heart.getbbox()
      if bbox:
          heart = heart.crop(bbox)
      th = 248
      tw = int(round(heart.width * (th / heart.height)))
      heart = heart.resize((tw, th), Image.Resampling.LANCZOS)
      hr, hg, hb, ha = heart.split()
      ha = ha.point(lambda v: int(v * 0.90))
      heart = Image.merge("RGBA", (hr, hg, hb, ha))
      overlay.alpha_composite(heart, (cx - tw // 2, 206))

  title_font = ImageFont.truetype(f"{fonts_dir}/share/fonts/opentype/KHTitle.otf", 78)
  data_17 = ImageFont.truetype(f"{fonts_dir}/share/fonts/opentype/KHData.otf", 17)
  data_14 = ImageFont.truetype(f"{fonts_dir}/share/fonts/opentype/KHData.otf", 14)
  jp_21 = ImageFont.truetype(f"{fonts_dir}/share/fonts/truetype/DatascapeJP.ttf", 21)
  jp_15 = ImageFont.truetype(f"{fonts_dir}/share/fonts/truetype/DatascapeJP.ttf", 15)

  draw.text(
      (cx, 336),
      "Kingdom Hearts",
      font=title_font,
      fill=(*rgb(text_primary), 255),
      stroke_width=4,
      stroke_fill=(*s0, 245),
      anchor="mm",
  )

  def save_layer(name):
      layer = scrim_row.resize((w, 1536), Image.Resampling.NEAREST)
      layer.alpha_composite(overlay, (0, (layer.height - h) // 2))
      layer.save(f"{out_path}/{name}.png")

  english = os.environ["LOCK_LANGUAGE"] == "en"
  if english:
      save_layer("preview")
      Image.new("RGB", (w, 1536), s0).save(f"{out_path}/canvas.png")

  pill_w, pill_h = 372, 54
  pill_x0, pill_y0 = cx - pill_w // 2, 964
  draw.rounded_rectangle(
      (pill_x0, pill_y0, pill_x0 + pill_w, pill_y0 + pill_h),
      radius=27,
      fill=(*s1, 226),
      outline=(*gd_rgb, 245),
      width=2,
  )

  with Image.open(emblem_path) as raw_emblem:
      emb = raw_emblem.convert("RGBA")
      eb = emb.getbbox()
      if eb:
          emb = emb.crop(eb)
      eh = 26
      ew = int(round(emb.width * (eh / emb.height)))
      emb = emb.resize((ew, eh), Image.Resampling.LANCZOS)

  jp_w = 0 if english else jp_21.getlength("画面施錠") + 18 + 2 + 18
  en_w = data_17.getlength("LOCKED")
  total_w = ew + 16 + jp_w + en_w
  sx = cx - total_w / 2.0
  py_mid = pill_y0 + pill_h // 2
  overlay.alpha_composite(emb, (int(round(sx)), py_mid - eh // 2))
  sx += ew + 16
  if not english:
      draw.text((sx, py_mid), "画面施錠", font=jp_21, fill=(*rgb(text_primary), 255), anchor="lm")
      sx += jp_21.getlength("画面施錠") + 18
      draw.line((int(round(sx)), pill_y0 + 14, int(round(sx)), pill_y0 + pill_h - 14), fill=(*b_rgb, 190), width=2)
      sx += 20
  draw.text((sx, py_mid), "LOCKED", font=data_17, fill=(*g_rgb, 255), anchor="lm")

  words = ("TYPE PASSWORD", "UNLOCK", "CLEAR") if english else ("暗証入力", "解除", "消去")
  word_font = data_14 if english else jp_15
  hint_parts = [
      (words[0], word_font, rgb(text_primary)),
      ("  ·  ", data_14, rgb(text_muted)),
      ("ENTER ", data_14, g_rgb),
      (words[1], word_font, rgb(text_hi)),
      ("  ·  ", data_14, rgb(text_muted)),
      ("ESC ", data_14, g_rgb),
      (words[2], word_font, rgb(text_hi)),
  ]
  hint_w = sum(f.getlength(t) for t, f, _ in hint_parts)
  hx = cx - hint_w / 2.0
  hy = 1048
  for text, fnt, col in hint_parts:
      draw.text((hx, hy), text, font=fnt, fill=(*col, 235), anchor="lm")
      hx += fnt.getlength(text)

  out = Image.alpha_composite(base, overlay).convert("RGB")
  out.save(f"{out_path}/title.png")
  save_layer("overlay")
  PY
  test "$(stat -c %s "$out/overlay.png")" -le 262144
  if [ "$LOCK_LANGUAGE" = en ]; then
    test "$(stat -c %s "$out/preview.png")" -le 262144
    test "$(stat -c %s "$out/canvas.png")" -le 16384
  fi
'')
