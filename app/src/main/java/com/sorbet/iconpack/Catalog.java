package com.sorbet.iconpack;

import android.content.Context;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import org.json.JSONArray;
import org.json.JSONObject;
import org.xmlpull.v1.XmlPullParser;

/** The icons that come with the pack: the drawn ones from assets/icons.json, and the names of the big library. */
final class Catalog {
  private static Catalog one;
  final Map<String, Icon> icons = new LinkedHashMap<>();
  final Map<String, String> filter = new LinkedHashMap<>(); // exactly as in appfilter.xml
  int librarySlots;
  private final List<String> days = new ArrayList<>(); // the numbers 1 to 31 for the calendar
  /** Every icon by name: {key, name, name in lower case}. The library's drawings are read only when needed. */
  final List<String[]> all = new ArrayList<>();
  private final Map<String, String> library = new HashMap<>();
  private final Map<String, String> packages = new HashMap<>(); // app to icon, or "" when an app has several
  private final Map<String, Icon> loaded = new LinkedHashMap<String, Icon>(64, .75f, true) { @Override protected boolean removeEldestEntry(Map.Entry<String, Icon> e) { return size() > 300; } };
  private final Context app;

  static synchronized Catalog get(Context c) { if (one == null) one = new Catalog(c); return one; }

  private Catalog(Context c) {
    app = c.getApplicationContext();
    try {
      JSONObject o = new JSONObject(asset(c, "icons.json")), list = o.getJSONObject("icons");
      for (java.util.Iterator<String> k = list.keys(); k.hasNext(); ) {
        Icon i = new Icon(); i.key = k.next();
        JSONObject x = list.getJSONObject(i.key);
        i.name = x.getString("name"); shapes(x.getJSONArray("bg"), i.back); shapes(x.getJSONArray("fg"), i.front);
        JSONArray a = x.getJSONArray("apps");
        for (int n = 0; n < a.length(); n++) i.apps.add(a.getString(n));
        JSONArray fade = o.getJSONObject("fades").optJSONArray(i.key);
        if (fade != null) { i.fade = new int[fade.length()]; for (int n = 0; n < i.fade.length; n++) i.fade[n] = android.graphics.Color.parseColor(fade.getString(n)); }
        icons.put(i.key, i);
      }
      librarySlots = o.getInt("library");
      for (int i = 0; i < 31; i++) days.add(o.getJSONArray("days").getString(i));
      String t = asset(c, "appfilter.xml");
      for (int at = 0; (at = t.indexOf("<item component=\"", at)) >= 0; ) { // plain searching: this list has over 20,000 lines
        int a = at + 17, b = t.indexOf('"', a), d = t.indexOf("drawable=\"", b) + 10, e = t.indexOf('"', d);
        String component = t.substring(a, b), key = t.substring(d, e);
        filter.put(component, key);
        int slash = component.indexOf('/');
        if (slash > 0) { String p = component.substring(component.indexOf('{') + 1, slash), old = packages.put(p, key); if (old != null && !old.equals(key)) packages.put(p, ""); }
        at = e;
      }
      for (String line : asset(c, "library.tsv").split("\n")) { int tab = line.indexOf('\t'); if (tab > 0) library.put(line.substring(0, tab), line.substring(tab + 1)); }
      for (Icon i : icons.values()) if (!i.key.equals("pack_icon")) all.add(new String[] {i.key, i.name, i.name.toLowerCase(Locale.ROOT)});
      for (Map.Entry<String, String> e : library.entrySet()) all.add(new String[] {e.getKey(), e.getValue(), e.getValue().toLowerCase(Locale.ROOT)});
      all.sort((x, y) -> x[2].compareTo(y[2]));
    } catch (Exception e) { throw new IllegalStateException(e); }
  }

  private static void shapes(JSONArray a, java.util.List<Icon.Shape> out) throws Exception {
    for (int i = 0; i < a.length(); i++) {
      JSONArray s = a.getJSONArray(i);
      out.add(new Icon.Shape(s.getString(0), (int) (0xFF000000L | Long.parseLong(s.getString(1).substring(1), 16)), s.length() > 2 ? (float) s.getDouble(2) : 0));
    }
  }

  private static String asset(Context c, String name) throws Exception {
    try (java.io.InputStream in = c.getAssets().open(name)) { return new String(PackBuilder.read(in), StandardCharsets.UTF_8); }
  }

  boolean has(String key) { return icons.containsKey(key) || library.containsKey(key); }
  /** How many icons were made automatically, not drawn for this pack. */
  int simple() { return library.size(); }
  boolean drawn(String key) { return icons.containsKey(key); }
  String name(String key) { Icon i = icons.get(key); return i != null ? i.name : library.getOrDefault(key, key); }

  synchronized Icon icon(String key) {
    Icon i = icons.get(key);
    if (i == null) i = loaded.get(key);
    if (i == null) loaded.put(key, i = read(key));
    return i;
  }

  /** Reads a library icon back from the app's own resources, so its drawing is stored only once. */
  private Icon read(String key) {
    final String ns = "http://schemas.android.com/apk/res/android";
    Icon i = new Icon(); i.key = key; i.name = name(key);
    try (android.content.res.XmlResourceParser x = app.getResources().getXml(app.getResources().getIdentifier(key, "drawable", app.getPackageName()))) {
      for (int e; (e = x.next()) != XmlPullParser.END_DOCUMENT; ) {
        if (e != XmlPullParser.START_TAG) continue;
        if (x.getName().equals("background")) i.back.add(new Icon.Shape("M0 0H108V108H0Z", app.getColor(x.getAttributeResourceValue(ns, "drawable", 0)), 0));
        else if (x.getName().equals("path")) {
          float w = x.getAttributeFloatValue(ns, "strokeWidth", 0);
          i.front.add(new Icon.Shape(x.getAttributeValue(ns, "pathData"), x.getAttributeIntValue(ns, w > 0 ? "strokeColor" : "fillColor", Look.WHITE), w));
        }
      }
    } catch (Exception e) { throw new IllegalStateException(key, e); }
    return i;
  }

  static String full(String component) { return "ComponentInfo{" + component + "}"; }
  String iconFor(String component) { return filter.get(full(component)); }
  /** The icon for an app whose exact name isn't listed, if the app has just one icon in the pack. */
  String iconForPackage(String pkg) { String k = packages.get(pkg); return k == null || k.isEmpty() ? null : k; }

  /** The calendar icon for each day of the month. */
  List<Icon> days() {
    List<Icon> out = new ArrayList<>();
    Icon base = icons.get("calendar");
    for (int i = 0; i < days.size(); i++) {
      Icon d = new Icon(); d.key = "calendar_" + (i + 1); d.name = base.name; d.fade = base.fade; d.back.addAll(base.back); d.front.addAll(base.front);
      Icon.Shape number = d.front.remove(d.front.size() - 1); d.front.add(new Icon.Shape(days.get(i), number.color, number.stroke));
      out.add(d);
    }
    return out;
  }

  /** An icon in the chosen theme. */
  Icon styled(Store s, String key) { return s.gradient ? Look.gradient(icon(key)) : icon(key); }
}
