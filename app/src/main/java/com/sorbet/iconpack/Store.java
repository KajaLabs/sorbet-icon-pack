package com.sorbet.iconpack;

import android.content.Context;
import android.content.SharedPreferences;
import java.util.Iterator;
import java.util.Map;
import java.util.TreeMap;
import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;

/** Everything the person has set. Kept only on this phone. */
final class Store {
  private static Store one;
  private final SharedPreferences prefs;
  boolean gradient; // the theme shown in the app: Soft gradient, or else Sorbet
  final Map<String, String> notes = new TreeMap<>();
  final java.util.Set<String> shared = new java.util.TreeSet<>();
  /** Simple icons the person wants redrawn. */
  final java.util.Set<String> redraw = new java.util.TreeSet<>();

  static Store get(Context c) { if (one == null) one = new Store(c.getApplicationContext()); return one; }
  static void forget() { one = null; }

  private Store(Context c) {
    prefs = c.getSharedPreferences("sorbet", Context.MODE_PRIVATE);
    try {
      JSONObject old = new JSONObject(prefs.getString("state", "{}")).optJSONObject("all"); // up to 5.20, with all the adjustments there were
      gradient = prefs.getBoolean("gradient", old != null && old.optBoolean("fade"));
      JSONObject t = new JSONObject(prefs.getString("notes", "{}"));
      for (Iterator<String> k = t.keys(); k.hasNext(); ) { String n = k.next(); notes.put(n, t.getString(n)); }
      JSONArray s = new JSONArray(prefs.getString("shared", "[]"));
      for (int j = 0; j < s.length(); j++) shared.add(s.getString(j));
      s = new JSONArray(prefs.getString("redraw", "[]"));
      for (int j = 0; j < s.length(); j++) redraw.add(s.getString(j));
    } catch (JSONException e) { /* start fresh */ }
  }

  void save() {
    prefs.edit().remove("state").remove("email").putBoolean("gradient", gradient).putString("notes", new JSONObject(notes).toString()).putString("shared", new JSONArray(shared).toString()).putString("redraw", new JSONArray(redraw).toString()).apply();
  }

  void redraw(String key, boolean on) { if (on) redraw.add(key); else redraw.remove(key); save(); }

  /** Notes go once they're sent or the app is updated. They can be put back for a day, in case sending went wrong. */
  void clearNotes() {
    if (notes.isEmpty()) return;
    prefs.edit().putString("oldNotes", new JSONObject(notes).toString()).putLong("oldNotesAt", System.currentTimeMillis()).apply();
    notes.clear(); save();
  }
  Map<String, String> oldNotes() {
    Map<String, String> m = new TreeMap<>();
    long age = System.currentTimeMillis() - prefs.getLong("oldNotesAt", 0);
    if (age < 0 || age > 24 * 3600 * 1000L) return m;
    try {
      JSONObject o = new JSONObject(prefs.getString("oldNotes", "{}"));
      for (Iterator<String> k = o.keys(); k.hasNext(); ) { String n = k.next(); m.put(n, o.getString(n)); }
    } catch (JSONException e) { /* nothing to put back */ }
    return m;
  }
  void restoreNotes() {
    for (Map.Entry<String, String> e : oldNotes().entrySet()) notes.putIfAbsent(e.getKey(), e.getValue());
    prefs.edit().remove("oldNotes").apply(); save();
  }
  /** Call when the app opens. Clears the notes the first time a new version runs. */
  void opened(int version) {
    if (prefs.getInt("lastVersion", 0) == version) return;
    clearNotes();
    prefs.edit().putInt("lastVersion", version).apply();
  }

  boolean autoUpdate() { return prefs.getBoolean("autoUpdate", true); }
  void autoUpdate(boolean on) { prefs.edit().putBoolean("autoUpdate", on).apply(); }

  /** Apps on the phone with a library icon. Sorbet Gradient needs an update when a new one appears. */
  void apps(java.util.Set<String> now) { prefs.edit().putStringSet("libApps", now).apply(); }
  boolean hasAll() { return prefs.getStringSet("libBuilt", new java.util.HashSet<>()).containsAll(prefs.getStringSet("libApps", new java.util.HashSet<>())); }

  /** The state the installed pack was made from. */
  String built() { return prefs.getString("built", ""); }
  void pending(String s) { prefs.edit().putString("pending", s).apply(); }
  void installed() { prefs.edit().putStringSet("libBuilt", new java.util.HashSet<>(prefs.getStringSet("libApps", new java.util.HashSet<>()))).putString("built", prefs.getString("pending", "")).apply(); }
  int nextVersion() { int v = Math.max(prefs.getInt("version", 0) + 1, (int) (System.currentTimeMillis() / 60000)); prefs.edit().putInt("version", v).apply(); return v; }
}
