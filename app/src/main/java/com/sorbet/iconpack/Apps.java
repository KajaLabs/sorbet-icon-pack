package com.sorbet.iconpack;

import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.content.pm.ResolveInfo;
import android.graphics.drawable.Drawable;
import android.net.Uri;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;
import java.util.TreeSet;

/** The apps on this phone, and which of them the pack covers. */
final class Apps {
  static final class App {
    String label, component, key; // key: the pack's icon, or null
    boolean renamed; // the pack knows this app, but under another name
    String pkg() { return component.substring(0, component.indexOf('/')); }
  }

  static List<App> scan(Context c) {
    PackageManager pm = c.getPackageManager();
    Catalog cat = Catalog.get(c);
    List<App> out = new ArrayList<>();
    for (ResolveInfo r : pm.queryIntentActivities(launcher(), 0)) {
      if (r.activityInfo.packageName.startsWith(c.getPackageName())) continue;
      App a = new App();
      a.component = r.activityInfo.packageName + "/" + r.activityInfo.name;
      a.label = String.valueOf(r.loadLabel(pm));
      a.key = cat.iconFor(a.component);
      if (a.key == null) { a.key = cat.iconForPackage(a.pkg()); a.renamed = a.key != null; }
      out.add(a);
    }
    out.sort((x, y) -> x.label.compareToIgnoreCase(y.label));
    return out;
  }

  /** Other names covered apps can be opened under that the pack does not know yet, such as a dock's Phone button. */
  static Map<String, String> otherNames(Context c, List<App> apps) {
    PackageManager pm = c.getPackageManager();
    Catalog cat = Catalog.get(c);
    Map<String, String> byPackage = new TreeMap<>(), out = new TreeMap<>();
    Set<String> twice = new TreeSet<>();
    for (App a : apps) if (a.key != null) { String old = byPackage.put(a.pkg(), a.key); if (old != null && !old.equals(a.key)) twice.add(a.pkg()); }
    List<ResolveInfo> found = new ArrayList<>(pm.queryIntentActivities(launcher(), PackageManager.MATCH_DISABLED_COMPONENTS));
    found.addAll(pm.queryIntentActivities(new Intent(Intent.ACTION_DIAL), 0));
    found.addAll(pm.queryIntentActivities(new Intent(Intent.ACTION_DIAL, Uri.parse("tel:")), 0));
    for (ResolveInfo r : found) {
      String p = r.activityInfo.packageName, n = p + "/" + r.activityInfo.name, key = byPackage.get(p);
      if (key != null && !twice.contains(p) && cat.iconFor(n) == null) out.put(n, key);
    }
    for (App a : apps) if (a.renamed) out.put(a.component, a.key);
    for (App a : apps) out.remove(a.key == null ? a.component : ""); // a separate app without an icon is a missing app, not another name
    return out;
  }

  private static Intent launcher() { return new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER); }

  static Drawable logo(Context c, String component) {
    try { return c.getPackageManager().getActivityIcon(android.content.ComponentName.unflattenFromString(component)); }
    catch (PackageManager.NameNotFoundException e) { return c.getPackageManager().getDefaultActivityIcon(); }
  }
}
