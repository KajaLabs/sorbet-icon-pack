package com.sorbet.iconpack;

/** The Soft gradient theme. */
final class Look {
  static final int WHITE = 0xFFF8FAFC, LINE = 0xFFDDE6F5, BLACK = 0xFF454C73; // the pack's black is a dark blue

  /** Soft gradients: every colour goes from a lighter to a deeper shade of itself, with almost the same hue. Logos get less of it, and white stays white. */
  static Icon gradient(Icon flat) {
    Icon out = new Icon();
    out.key = flat.key; out.name = flat.name;
    int tile = flat.tile();
    int[] brand = flat.fade;
    // A logo not far from its background, like McDonald's: only light and dark then, and the logo stays plain.
    int logo = flat.front.isEmpty() ? WHITE : flat.front.get(0).color;
    boolean close = logo != tile && logo != WHITE && logo != LINE && !dark(logo) && !dark(tile) && apart(logo, tile) < 170;
    int[] calm = {mix(tile, 0xFFFFFFFF, .06f), mix(tile, 0xFF30365A, .06f)};
    // Black backgrounds stay as they are in the Sorbet theme.
    for (Icon.Shape s : flat.back) if (brand == null || s == flat.back.get(0)) out.back.add(new Icon.Shape(s.path, s.color, s.stroke, s.color == BLACK ? null : brand != null ? brand : close && s.color == tile ? calm : shades(s.color, .8f)));
    // A shape in the background's colour is a hole in the logo, so it gets the same gradient and still looks cut out.
    for (Icon.Shape s : flat.front) out.front.add(new Icon.Shape(s.path, s.color, s.stroke, s.color == tile ? out.back.get(0).fade : close && apart(s.color, tile) < 170 ? null : shades(s.color, .48f)));
    return out;
  }

  static int[] shades(int c, float t) {
    if (c == WHITE || c == LINE || c == 0xFFFFFFFF) return null;
    if (dark(c)) return new int[] {mix(c, 0xFF7E86B8, .42f * t), mix(c, 0xFF30365A, .3f * t)};
    float[] h = new float[3]; android.graphics.Color.colorToHSV(c, h);
    boolean yellow = h[0] > 12 && h[0] < 70; // these go brown when they get darker
    float way = (h[0] < 70 || h[0] > 330 ? 3 : -3) * t; // hardly any: the brand's colour has to stay the brand's colour
    return new int[] {mix(turn(h, way, .94f, 1.03f), 0xFFFFFFFF, .17f * t), yellow ? turn(h, -way, 1 + .28f * t, 1 - .03f * t) : turn(h, -way, 1 + .13f * t, 1 - .09f * t)};
  }
  private static int turn(float[] h, float hue, float strong, float bright) { return android.graphics.Color.HSVToColor(new float[] {(h[0] + hue + 360) % 360, Math.min(1, h[1] * strong), Math.min(1, h[2] * bright)}); }

  private static int apart(int a, int b) { return Math.abs((a >> 16 & 255) - (b >> 16 & 255)) + Math.abs((a >> 8 & 255) - (b >> 8 & 255)) + Math.abs((a & 255) - (b & 255)); }

  /** The slates and the dark blue. */
  private static boolean dark(int c) { return c == 0xFF626D99 || c == BLACK; }

  static int mix(int a, int b, float t) {
    int out = 0xFF;
    for (int s = 16; s >= 0; s -= 8) out = out << 8 | Math.round((a >> s & 255) * (1 - t) + (b >> s & 255) * t);
    return out;
  }
}
