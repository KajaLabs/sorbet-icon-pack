package com.sorbet.iconpack;

import android.app.Application;
import android.content.ComponentName;
import android.content.Intent;
import android.content.IntentFilter;
import android.content.pm.ActivityInfo;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.drawable.ColorDrawable;
import android.graphics.drawable.GradientDrawable;
import android.view.View;
import java.io.File;
import java.io.FileOutputStream;
import org.robolectric.RuntimeEnvironment;
import org.robolectric.Shadows;
import org.robolectric.shadows.ShadowPackageManager;

/** A pretend phone: some covered apps, a Phone app with an extra name, and some apps without an icon. */
final class T {
  static final String DIAL = "com.google.android.dialer/com.sorbet.test.SecretDialActivity";
  static Application phone() throws Exception {
    Application c = RuntimeEnvironment.getApplication();
    c.getSharedPreferences("sorbet", 0).edit().clear().commit();
    Store.forget();
    // It remembers the folders of the previous test's phone.
    java.lang.reflect.Field f = androidx.core.content.FileProvider.class.getDeclaredField("sCache"); f.setAccessible(true); ((java.util.Map<?, ?>) f.get(null)).clear();
    Catalog cat = Catalog.get(c);
    for (String k : new String[] {"phone", "whatsapp", "gmail", "chrome", "berichtenbox", "spotify", "reddit", "amazon", "jumbo", "steam", "app_9292", "maps", "netflix", "settings", "calendar", "youtube", "discord", "picnic"})
      for (String a : cat.icons.get(k).apps) if (!a.contains("/.")) { app(c, a, cat.icons.get(k).name, 0xFF888888, Intent.CATEGORY_LAUNCHER, Intent.ACTION_MAIN); break; }
    app(c, "org.example.garden/org.example.garden.Main", "Garden Planner", 0xFF2E9E4F, Intent.CATEGORY_LAUNCHER, Intent.ACTION_MAIN);
    app(c, "org.example.etage/org.example.etage.Main", "Étage", 0xFFE23B3B, Intent.CATEGORY_LAUNCHER, Intent.ACTION_MAIN);
    app(c, "org.example.long/org.example.long.Main", "A very long app name that does not fit on one line at all", 0xFF2255EE, Intent.CATEGORY_LAUNCHER, Intent.ACTION_MAIN);
    app(c, "org.example.jp/org.example.jp.Main", "日本語", 0xFFEEEEEE, Intent.CATEGORY_LAUNCHER, Intent.ACTION_MAIN);
    app(c, "com.airbnb.android/com.airbnb.android.activities.HomeActivityAlias", "Airbnb", 0xFF58CC02, Intent.CATEGORY_LAUNCHER, Intent.ACTION_MAIN);
    app(c, "com.strava/com.strava.BrandNewActivity", "Strava", 0xFF0061FF, Intent.CATEGORY_LAUNCHER, Intent.ACTION_MAIN);
    app(c, DIAL, "Phone", 0xFF888888, Intent.CATEGORY_DEFAULT, Intent.ACTION_DIAL);
    return c;
  }
  private static void app(Application c, String component, String label, int color, String category, String action) throws Exception {
    ShadowPackageManager pm = Shadows.shadowOf(c.getPackageManager());
    ComponentName n = ComponentName.unflattenFromString(component);
    ActivityInfo a = pm.addActivityIfNotPresent(n);
    a.nonLocalizedLabel = label; pm.addOrUpdateActivity(a);
    IntentFilter f = new IntentFilter(action); f.addCategory(category); f.addCategory(Intent.CATEGORY_DEFAULT);
    pm.addIntentFilterForActivity(n, f);
    GradientDrawable d = new GradientDrawable(); d.setColor(color); d.setShape(GradientDrawable.OVAL);
    pm.addActivityIcon(n, d);
  }
  /** Puts Sorbet Gradient on the pretend phone. */
  static void gradient(Application c) { android.content.pm.PackageInfo p = new android.content.pm.PackageInfo(); p.packageName = MyPack.PACKAGE; Shadows.shadowOf(c.getPackageManager()).installPackage(p); }
  static File out(String n) { File d = new File(System.getProperty("java.io.tmpdir"), "sorbet-shots"); d.mkdirs(); return new File(d, n); }
  static void shot(View v, String name) throws Exception {
    Bitmap b = Bitmap.createBitmap(v.getWidth(), v.getHeight(), Bitmap.Config.ARGB_8888);
    v.draw(new Canvas(b));
    try (FileOutputStream o = new FileOutputStream(out(name + ".png"))) { b.compress(Bitmap.CompressFormat.PNG, 100, o); }
  }
}
