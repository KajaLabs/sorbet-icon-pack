package com.sorbet.iconpack;

import static org.junit.Assert.*;

import android.app.Application;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import java.io.File;
import java.io.FileInputStream;
import java.nio.file.Files;
import java.nio.file.StandardCopyOption;
import java.security.KeyStore;
import java.security.PrivateKey;
import java.security.cert.X509Certificate;
import java.util.Collections;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.robolectric.RobolectricTestRunner;

@RunWith(RobolectricTestRunner.class)
public class PackTest {
  private static File make(Application c, String name) throws Exception {
    KeyStore k = KeyStore.getInstance("PKCS12");
    try (java.io.InputStream in = PackTest.class.getResourceAsStream("/test-key.p12")) { k.load(in, "android".toCharArray()); }
    File f = MyPack.make(c, (PrivateKey) k.getKey("test", "android".toCharArray()), (X509Certificate) k.getCertificate("test"));
    File o = T.out(name); Files.copy(f.toPath(), o.toPath(), StandardCopyOption.REPLACE_EXISTING);
    com.android.apksig.ApkVerifier.Result r = new com.android.apksig.ApkVerifier.Builder(o).setMinCheckedPlatformVersion(26).build().verify();
    assertTrue(String.valueOf(r.getErrors()), r.isVerified());
    return o;
  }

  /** Android itself opens Sorbet Gradient and draws the same icons as this app. */
  @Test public void gradientsReachTheHomeScreen() throws Exception {
    Application c = T.phone(); Store s = Store.get(c); Catalog cat = Catalog.get(c);
    File f = make(c, "fade.apk"); // the pack always has gradients, whatever theme the app shows
    assertSame(cat.icons.get("instagram"), cat.styled(s, "instagram")); s.gradient = true;
    android.content.res.AssetManager am = android.content.res.AssetManager.class.getDeclaredConstructor().newInstance();
    assertNotEquals(0, android.content.res.AssetManager.class.getMethod("addAssetPath", String.class).invoke(am, f.getPath()));
    android.content.res.Resources r = new android.content.res.Resources(am, c.getResources().getDisplayMetrics(), c.getResources().getConfiguration());
    java.util.Map<String, Icon> want = new java.util.LinkedHashMap<>(); for (Icon d : cat.days()) want.put(d.key, Look.gradient(d)); for (String k : cat.icons.keySet()) want.put(k, k.equals("pack_icon") ? cat.icons.get(k) : cat.styled(s, k));
    StringBuilder bad = new StringBuilder(); int faded = 0, black = 0;
    for (java.util.Map.Entry<String, Icon> e : want.entrySet()) {
      Bitmap a = Bitmap.createBitmap(108, 108, Bitmap.Config.ARGB_8888), b = a.copy(Bitmap.Config.ARGB_8888, true); Canvas k = new Canvas(a);
      for (String part : new String[] {"_bg", "_fg"}) { android.graphics.drawable.Drawable d = r.getDrawable(r.getIdentifier(e.getKey() + part, "drawable", MyPack.PACKAGE), null); d.setBounds(0, 0, 108, 108); d.draw(k); }
      Icon i = e.getValue(); k = new Canvas(b); android.graphics.Paint p = new android.graphics.Paint(android.graphics.Paint.ANTI_ALIAS_FLAG);
      IconDrawable.shapes(k, p, i.back); IconDrawable.shapes(k, p, i.front);
      int off = 0; for (int n = 0; n < 108 * 108; n++) { int x = a.getPixel(n % 108, n / 108), y = b.getPixel(n % 108, n / 108); if (Math.abs((x >> 16 & 255) - (y >> 16 & 255)) + Math.abs((x >> 8 & 255) - (y >> 8 & 255)) + Math.abs((x & 255) - (y & 255)) > 24) off++; }
      if (off > 200) bad.append(e.getKey()).append('=').append(off).append(' ');
      if (cat.icons.containsKey(e.getKey()) && !e.getKey().equals("app_9292") && i.tile() == Look.BLACK) { black++; for (int[] x : new int[][] {{22, 22}, {86, 22}, {22, 86}, {86, 86}}) assertEquals(e.getKey(), Look.BLACK, a.getPixel(x[0], x[1])); }
      else if (a.getPixel(24, 24) != a.getPixel(84, 84)) faded++;
    }
    assertEquals("", bad.toString()); assertTrue(faded + " " + black, black > 20 && faded + black > 200);
    assertEquals(3, cat.styled(s, "instagram").back.get(0).fade.length);
  }

  /** Updating from 5.20: the gradient switch becomes the theme, everything else that could be adjusted is dropped, notes and picks stay. */
  @Test public void settingsFromBefore() throws Exception {
    Application c = T.phone();
    for (boolean on : new boolean[] {true, false}) {
      c.getSharedPreferences("sorbet", 0).edit().clear().putString("notes", "{\"reddit\":\"ears\"}").putString("redraw", "[\"trello\"]").putString("state", "{\"all\":{\"mode\":\"night\",\"tile\":-34436,\"size\":80,\"fade\":" + on + "},\"icons\":{\"reddit\":{\"swap\":\"discord\"}},\"own\":{\"a/b\":{\"kind\":\"letter\"}}}").commit();
      Store.forget(); Store s = Store.get(c); assertEquals(on, s.gradient); assertEquals("ears", s.notes.get("reddit")); assertTrue(s.redraw.contains("trello"));
      s.save(); assertFalse(c.getSharedPreferences("sorbet", 0).contains("state")); Store.forget(); assertEquals(on, Store.get(c).gradient);
      assertEquals("reddit", Catalog.get(c).styled(Store.get(c), "reddit").key);
    }
    Store.get(c).gradient = true; Store.get(c).save(); Store.forget(); assertTrue(Store.get(c).gradient);
  }

  /** The app only says Sorbet Gradient can be updated when it is there and older. */
  @Test public void gradientVersionGetsOld() throws Exception {
    Application c = T.phone(); Store s = Store.get(c); assertFalse(MyPack.waiting(c));
    T.gradient(c); assertTrue(MyPack.waiting(c)); // one from 5.20, with the person's own changes
    s.pending(MyPack.state(c)); s.installed(); assertFalse(MyPack.waiting(c));
    s.apps(new java.util.HashSet<>(java.util.Arrays.asList("airbnb"))); assertTrue(MyPack.waiting(c)); s.installed(); assertFalse(MyPack.waiting(c));
  }

  /** Both packs name today's drawing for the calendar app. */
  @Test public void calendarShowsTheDate() throws Exception {
    Application c = T.phone(); Catalog cat = Catalog.get(c);
    String tag = "<calendar component=\"ComponentInfo{com.google.android.calendar/com.android.calendar.AllInOneActivity}\" prefix=\"calendar_\"/>";
    try (java.io.InputStream in = c.getAssets().open("appfilter.xml")) { assertTrue(new String(PackBuilder.read(in)).contains(tag)); }
    for (int i = 1; i <= 31; i++) assertTrue("" + i, c.getResources().getIdentifier("calendar_" + i, "drawable", c.getPackageName()) != 0);
    java.util.List<Icon> days = cat.days(); java.util.Set<String> numbers = new java.util.HashSet<>();
    assertEquals(31, days.size()); for (Icon d : days) numbers.add(d.front.get(d.front.size() - 1).path); assertEquals(31, numbers.size());
    assertEquals("calendar_14", days.get(13).key); assertEquals(cat.icons.get("calendar").front.get(3).path, days.get(13).front.get(3).path);
    try (java.util.zip.ZipFile z = new java.util.zip.ZipFile(make(c, "days.apk"))) { assertTrue(new String(PackBuilder.read(z.getInputStream(z.getEntry("assets/appfilter.xml")))).contains(tag)); }
  }

  @Test public void otherNamesAndRequest() throws Exception {
    Application c = T.phone(); Store s = Store.get(c);
    s.notes.put("reddit", "mouth looks odd"); s.redraw("airbnb", true); s.redraw("trello", true); s.notes.put("airbnb", "keep the green"); s.save();
    Store.forget(); s = Store.get(c); assertEquals(2, s.redraw.size()); assertEquals(2, s.notes.size()); // remembered
    java.util.List<Apps.App> all = Apps.scan(c), none = new java.util.ArrayList<>();
    for (Apps.App a : all) if (a.key == null) none.add(a);
    assertEquals(4, none.size());
    java.util.Map<String, String> extra = Apps.otherNames(c, all);
    assertEquals("phone", extra.get(T.DIAL)); assertEquals("strava", extra.get("com.strava/com.strava.BrandNewActivity")); assertEquals(extra.toString(), 2, extra.size());
    String t = Request.text(c, all, none, Apps.otherNames(c, all));
    System.out.println(t);
    assertTrue(t.contains("Garden Planner | org.example.garden/org.example.garden.Main")); assertTrue(t.contains("Reddit (reddit): mouth looks odd")); assertTrue(t.contains(T.DIAL));
    assertTrue(t, t.contains("- Airbnb (airbnb) | com.airbnb.android/com.airbnb.android.activities.HomeActivityAlias")); assertTrue(t.contains("- Trello (trello)\n"));
    java.util.List<Bitmap> one = Request.pictures(c, all, none);
    assertEquals(1, one.size());
    try (java.io.FileOutputStream f = new java.io.FileOutputStream(T.out("sheet.png"))) { one.get(0).compress(Bitmap.CompressFormat.PNG, 100, f); }
  }

  /** With gradients, at least a fair part of each icon must still stand out from its background. */
  static void noLogoDisappears() throws Exception {
    Catalog cat = Catalog.get(T.phone()); StringBuilder bad = new StringBuilder();
    Bitmap all = Bitmap.createBitmap(19 * 128, 10 * 128, Bitmap.Config.ARGB_8888); Canvas sheet = new Canvas(all); sheet.drawColor(0xFF8D7391); int at = 0;
    for (String[] row : cat.all) {
      String n = row[0]; Icon flat = cat.icon(n), i = Look.gradient(flat);
      if (cat.drawn(n)) { IconDrawable d = new IconDrawable(i); d.setBounds(at % 19 * 128 + 8, at / 19 * 128 + 8, at % 19 * 128 + 120, at / 19 * 128 + 120); d.draw(sheet); at++; }
      double[] seen = new double[2]; int k = 0;
      for (Icon x : new Icon[] {flat, i}) {
        // Only the logo counts: compare with the same icon without it. 9292's squares are its logo.
        Icon bare = new Icon(); bare.back.addAll(n.equals("app_9292") ? x.back.subList(0, 1) : x.back);
        Bitmap b = Bitmap.createBitmap(36, 36, Bitmap.Config.ARGB_8888); IconDrawable d = new IconDrawable(x); d.setBounds(0, 0, 36, 36); d.draw(new Canvas(b));
        Bitmap e = Bitmap.createBitmap(36, 36, Bitmap.Config.ARGB_8888); d = new IconDrawable(bare); d.setBounds(0, 0, 36, 36); d.draw(new Canvas(e));
        int count = 0;
        for (int p = 0; p < 1296; p++) { int q = b.getPixel(p % 36, p / 36); if (q >>> 24 < 255) continue; int t = e.getPixel(p % 36, p / 36), diff = Math.abs((q >> 16 & 255) - (t >> 16 & 255)) + Math.abs((q >> 8 & 255) - (t >> 8 & 255)) + Math.abs((q & 255) - (t & 255)); if (diff > 60) count++; }
        seen[k++] = count;
      }
      if (seen[1] < seen[0] * .3) bad.append(n).append(' ').append((int) seen[0]).append("->").append((int) seen[1]).append('\n');
    }
    try (java.io.FileOutputStream f = new java.io.FileOutputStream(T.out("look-fade.png"))) { all.compress(Bitmap.CompressFormat.PNG, 100, f); }
    assertEquals("", bad.toString());
  }

  /** Every library icon reads back from the app, has a drawing, and stands out from its background. */
  @Test public void libraryIsComplete() throws Exception {
    Application c = T.phone(); Catalog cat = Catalog.get(c); int n = 0; StringBuilder bad = new StringBuilder();
    for (String[] i : cat.all) {
      Icon x = cat.icon(i[0]);
      if (x.back.isEmpty() || x.front.isEmpty()) bad.append(i[0]).append(' ');
      if (!cat.drawn(i[0])) { n++; Bitmap b = Bitmap.createBitmap(24, 24, Bitmap.Config.ARGB_8888); IconDrawable d = new IconDrawable(x); d.setBounds(0, 0, 24, 24); d.draw(new Canvas(b));
        int seen = 0; for (int p = 0; p < 576; p++) if (b.getPixel(p % 24, p / 24) >>> 24 == 255 && b.getPixel(p % 24, p / 24) != x.tile()) seen++;
        if (seen < 25) bad.append(i[0]).append('=').append(seen).append(' '); }
    }
    assertTrue("" + n, n > 11000); assertEquals("", bad.toString());
    for (String k : cat.filter.values()) assertTrue(k, cat.has(k));
  }

  @Test public void myPackTakesLibraryIconsForThisPhone() throws Exception {
    Application c = T.phone();
    File f = make(c, "library.apk");
    String t; try (java.util.zip.ZipFile z = new java.util.zip.ZipFile(f)) { t = new String(PackBuilder.read(z.getInputStream(z.getEntry("assets/appfilter.xml"))), "UTF-8"); }
    for (String a : new String[] {"com.airbnb.android/com.airbnb.android.activities.HomeActivityAlias", "com.strava/com.strava.BrandNewActivity"}) assertTrue(a, t.contains(a + "}\" drawable=\"lib_"));
    assertTrue(t.length() < 400000);
  }

  /** A long list is split over several pictures. */
  @Test public void manyAppsBecomeSeveralPictures() throws Exception {
    Application c = T.phone(); java.util.List<Apps.App> none = new java.util.ArrayList<>(), many = new java.util.ArrayList<>();
    for (Apps.App a : Apps.scan(c)) if (a.key == null) none.add(a);
    while (many.size() < 17) many.add(none.get(many.size() % none.size()));
    for (Bitmap b : Request.pictures(c, many, many)) assertTrue("" + b.getHeight(), b.getHeight() < 2700);
    assertEquals(3, Request.pictures(c, many, many).size());
    assertTrue(Request.pictures(c, none, new java.util.ArrayList<>()).isEmpty());
  }

  /** Finds only newer versions, and refuses a damaged download. */
  @Test public void updates() throws Exception {
    Application c = T.phone(); byte[] apk = new byte[300000]; new java.util.Random(1).nextBytes(apk);
    StringBuilder sha = new StringBuilder(); for (byte b : java.security.MessageDigest.getInstance("SHA-256").digest(apk)) sha.append(String.format("%02x", b));
    int[] version = {BuildConfig.VERSION_CODE + 1}; byte[][] served = {apk}; String[] file = {"sorbet-icons-9.apk"};
    java.net.ServerSocket web = new java.net.ServerSocket(0, 50, java.net.InetAddress.getByName("127.0.0.1"));
    Thread t = new Thread(() -> { while (true) try (java.net.Socket x = web.accept()) {
      java.io.BufferedReader in = new java.io.BufferedReader(new java.io.InputStreamReader(x.getInputStream())); String p = in.readLine().split(" ")[1];
      while (!in.readLine().isEmpty()) { /* headers */ }
      byte[] b = p.equals("/update.json") ? ("{\"version\":" + version[0] + ",\"name\":\"9\",\"file\":\"" + file[0] + "\",\"size\":300000,\"sha256\":\"" + sha + "\",\"notes\":[\"One\",\"Two\"]}").getBytes() : p.endsWith("9.apk") ? served[0] : null;
      x.getOutputStream().write(((b == null ? "HTTP/1.1 404 No" : "HTTP/1.1 200 OK") + "\r\nConnection: close\r\nContent-Length: " + (b == null ? 0 : b.length) + "\r\n\r\n").getBytes()); if (b != null) x.getOutputStream().write(b);
    } catch (java.io.IOException e) { if (web.isClosed()) return; } });
    t.setDaemon(true); t.start(); String old = Updater.base; Updater.base = "http://127.0.0.1:" + web.getLocalPort() + "/";
    try {
      Updater.Release r = Updater.check(c);
      assertEquals("• One\n• Two\n", r.notes); int[] last = {0};
      assertEquals(300000, Updater.download(c, r, n -> last[0] = n).length()); assertEquals(100, last[0]);
      byte[] bad = apk.clone(); bad[7]++; served[0] = bad; assertThrows(java.io.IOException.class, () -> Updater.download(c, r, n -> {}));
      served[0] = java.util.Arrays.copyOf(apk, 1000); assertThrows(java.io.IOException.class, () -> Updater.download(c, r, n -> {}));
      served[0] = java.util.Arrays.copyOf(apk, 400000); assertThrows(java.io.IOException.class, () -> Updater.download(c, r, n -> {}));
      version[0]--; assertNull(Updater.check(c));
      file[0] = "../x.apk"; assertThrows(java.io.IOException.class, () -> Updater.check(c));
    } finally { Updater.base = old; web.close(); }
  }

  /** Notes go after sending or an update, can be put back, and picks stay. */
  @Test public void notesAreCleared() throws Exception {
    Application c = T.phone(); Store s = Store.get(c);
    s.opened(1); s.notes.put("reddit", "a"); s.notes.put("youtube", "b"); s.redraw("trello", true); s.save();
    s.opened(1); assertEquals(2, s.notes.size()); // same version: nothing happens
    s.opened(2); assertTrue(s.notes.isEmpty()); assertEquals(1, s.redraw.size());
    Store.forget(); s = Store.get(c); assertTrue(s.notes.isEmpty()); assertEquals(2, s.oldNotes().size());
    s.notes.put("reddit", "newer"); s.restoreNotes(); assertEquals("newer", s.notes.get("reddit")); assertEquals("b", s.notes.get("youtube")); assertTrue(s.oldNotes().isEmpty());
    s.clearNotes(); assertTrue(s.notes.isEmpty());
    s.clearNotes(); assertEquals(2, s.oldNotes().size()); // clearing twice keeps them
  }
}
