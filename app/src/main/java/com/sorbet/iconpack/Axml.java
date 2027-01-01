package com.sorbet.iconpack;

import java.io.ByteArrayOutputStream;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

/** Writes Android's compiled XML format, so the phone can make vector icons and the app list without build tools. */
final class Axml {
  private static final String NS = "http://schemas.android.com/apk/res/android";
  private static final int REFERENCE = 1, STRING = 3, FLOAT = 4, DIMEN = 5, ENUM = 0x10, COLOR = 0x1c;

  /** An attribute: a framework one (id != 0) or a plain text one. */
  private static final class Attr {
    final String name, text; final int id, type, data;
    Attr(String name, int id, int type, int data, String text) { this.name = name; this.id = id; this.type = type; this.data = data; this.text = text; }
  }
  private static final class Tag {
    final String name; final boolean end; final List<Attr> attrs = new ArrayList<>();
    Tag(String name, boolean end) { this.name = name; this.end = end; }
    Tag f(String n, int id, float v) { attrs.add(new Attr(n, id, FLOAT, Float.floatToIntBits(v), null)); return this; }
    Tag dp(String n, int id, int v) { attrs.add(new Attr(n, id, DIMEN, v << 8 | 1, null)); return this; }
    Tag color(String n, int id, int v) { attrs.add(new Attr(n, id, COLOR, v, null)); return this; }
    /** A plain colour, or the number of a gradient. */
    Tag paint(String n, int id, Icon.Shape s, java.util.function.ToIntFunction<int[]> fades) { int r = s.fade == null ? 0 : fades.applyAsInt(s.fade); return r == 0 ? color(n, id, s.color) : add(n, id, REFERENCE, r); }
    private Tag add(String n, int id, int type, int v) { attrs.add(new Attr(n, id, type, v, null)); return this; }
    Tag choice(String n, int id, int v) { attrs.add(new Attr(n, id, ENUM, v, null)); return this; }
    Tag text(String n, int id, String v) { attrs.add(new Attr(n, id, STRING, 0, v)); return this; }
  }

  static byte[] vector(List<Icon.Shape> shapes, java.util.function.ToIntFunction<int[]> fades) {
    List<Tag> t = new ArrayList<>();
    t.add(new Tag("vector", false).dp("height", 0x01010155, 108).dp("width", 0x01010159, 108).f("viewportWidth", 0x01010402, 108).f("viewportHeight", 0x01010403, 108));
    for (Icon.Shape s : shapes) {
      Tag p = new Tag("path", false);
      if (s.stroke == 0) p.paint("fillColor", 0x01010404, s, fades).text("pathData", 0x01010405, s.path);
      else p.text("pathData", 0x01010405, s.path).paint("strokeColor", 0x01010406, s, fades).f("strokeWidth", 0x01010407, s.stroke).choice("strokeLineCap", 0x0101040b, 1).choice("strokeLineJoin", 0x0101040c, 1);
      t.add(p); t.add(new Tag("path", true));
    }
    t.add(new Tag("vector", true));
    return write(t);
  }

  static byte[] gradient(int[] colors) {
    List<Tag> t = new ArrayList<>();
    t.add(new Tag("gradient", false).choice("type", 0x010101a1, 0).f("startX", 0x01010510, Icon.FADE[0]).f("startY", 0x01010511, Icon.FADE[1]).f("endX", 0x01010512, Icon.FADE[2]).f("endY", 0x01010513, Icon.FADE[3]));
    for (int i = 0; i < colors.length; i++) { t.add(new Tag("item", false).color("color", 0x010101a5, colors[i]).f("offset", 0x01010514, i / (colors.length - 1f))); t.add(new Tag("item", true)); }
    t.add(new Tag("gradient", true));
    return write(t);
  }

  static byte[] appfilter(Map<String, String> items, List<String> days) {
    List<Tag> t = new ArrayList<>();
    t.add(new Tag("resources", false));
    for (Map.Entry<String, String> e : items.entrySet()) {
      t.add(new Tag("item", false).text("component", 0, e.getKey()).text("drawable", 0, e.getValue())); t.add(new Tag("item", true));
    }
    for (String c : days) { t.add(new Tag("calendar", false).text("component", 0, c).text("prefix", 0, "calendar_")); t.add(new Tag("calendar", true)); }
    t.add(new Tag("resources", true));
    return write(t);
  }

  static byte[] drawables(List<String> names) {
    List<Tag> t = new ArrayList<>();
    t.add(new Tag("resources", false));
    t.add(new Tag("category", false).text("title", 0, "All")); t.add(new Tag("category", true));
    for (String n : names) { t.add(new Tag("item", false).text("drawable", 0, n)); t.add(new Tag("item", true)); }
    t.add(new Tag("resources", true));
    return write(t);
  }

  private static byte[] write(List<Tag> tags) {
    // Framework attribute names come first in the string list, in step with the id list; the system matches them by position.
    TreeMap<Integer, String> ids = new TreeMap<>();
    for (Tag t : tags) for (Attr a : t.attrs) if (a.id != 0) ids.put(a.id, a.name);
    List<String> pool = new ArrayList<>(ids.values());
    Map<Integer, Integer> idIndex = new LinkedHashMap<>();
    for (int id : ids.keySet()) idIndex.put(id, idIndex.size());
    Map<String, Integer> at = new LinkedHashMap<>();
    int ns = add(pool, at, NS), prefix = add(pool, at, "android");
    for (Tag t : tags) { add(pool, at, t.name); for (Attr a : t.attrs) { if (a.id == 0) add(pool, at, a.name); if (a.text != null) add(pool, at, a.text); } }

    ByteArrayOutputStream body = new ByteArrayOutputStream();
    put(body, strings(pool));
    ByteBuffer map = le(8 + 4 * ids.size()).putShort((short) 0x0180).putShort((short) 8).putInt(8 + 4 * ids.size());
    for (int id : ids.keySet()) map.putInt(id);
    put(body, map.array());
    put(body, namespace(0x0100, prefix, ns));
    for (Tag t : tags) {
      int size = t.end ? 24 : 36 + 20 * t.attrs.size();
      ByteBuffer b = le(size).putShort((short) (t.end ? 0x0103 : 0x0102)).putShort((short) 16).putInt(size).putInt(1).putInt(-1).putInt(-1).putInt(at.get(t.name));
      if (!t.end) {
        b.putShort((short) 20).putShort((short) 20).putShort((short) t.attrs.size()).putShort((short) 0).putShort((short) 0).putShort((short) 0);
        for (Attr a : t.attrs) { // callers list framework attributes in rising id order, as the system requires
          int text = a.text == null ? -1 : at.get(a.text);
          b.putInt(a.id == 0 ? -1 : ns).putInt(a.id == 0 ? at.get(a.name) : idIndex.get(a.id)).putInt(text).putShort((short) 8).put((byte) 0).put((byte) a.type).putInt(a.text == null ? a.data : text);
        }
      }
      put(body, b.array());
    }
    put(body, namespace(0x0101, prefix, ns));
    ByteBuffer head = le(8).putShort((short) 3).putShort((short) 8).putInt(8 + body.size());
    ByteArrayOutputStream out = new ByteArrayOutputStream();
    put(out, head.array()); put(out, body.toByteArray());
    return out.toByteArray();
  }

  private static byte[] namespace(int type, int prefix, int uri) {
    return le(24).putShort((short) type).putShort((short) 16).putInt(24).putInt(1).putInt(-1).putInt(prefix).putInt(uri).array();
  }

  private static byte[] strings(List<String> pool) {
    ByteArrayOutputStream data = new ByteArrayOutputStream();
    int[] offsets = new int[pool.size()];
    for (int i = 0; i < offsets.length; i++) { // UTF-16, because the UTF-8 form cannot hold paths over 32767 bytes
      offsets[i] = data.size();
      String s = pool.get(i);
      byte[] raw = s.getBytes(StandardCharsets.UTF_16LE);
      int n = s.length();
      if (n > 0x7FFF) { int hi = n >> 16 | 0x8000; data.write(hi & 255); data.write(hi >> 8); }
      data.write(n & 255); data.write(n >> 8 & 255);
      put(data, raw); data.write(0); data.write(0);
    }
    while (data.size() % 4 != 0) data.write(0);
    int start = 28 + 4 * offsets.length;
    ByteBuffer b = le(start + data.size()).putShort((short) 1).putShort((short) 28).putInt(start + data.size()).putInt(offsets.length).putInt(0).putInt(0).putInt(start).putInt(0);
    for (int o : offsets) b.putInt(o);
    return b.put(data.toByteArray()).array();
  }

  private static int add(List<String> pool, Map<String, Integer> at, String s) {
    Integer i = at.get(s);
    if (i == null) { at.put(s, i = pool.size()); pool.add(s); }
    return i;
  }
  private static ByteBuffer le(int n) { return ByteBuffer.allocate(n).order(ByteOrder.LITTLE_ENDIAN); }
  private static void put(ByteArrayOutputStream o, byte[] b) { o.write(b, 0, b.length); }
}
