package com.sorbet.iconpack;

import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageInstaller;
import android.content.pm.PackageManager;
import android.security.keystore.KeyGenParameterSpec;
import android.security.keystore.KeyProperties;
import java.io.File;
import java.io.FileInputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.security.KeyPairGenerator;
import java.security.KeyStore;
import java.security.PrivateKey;
import java.security.cert.X509Certificate;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/** Makes Sorbet Gradient, the Soft gradient theme as a pack of its own. Its package keeps the name from when it held people's own changes, so it updates over that one. */
final class MyPack {
  static final String PACKAGE = "com.sorbet.iconpack.custom";

  static boolean installed(Context c) {
    try { c.getPackageManager().getPackageInfo(PACKAGE, 0); return true; } catch (PackageManager.NameNotFoundException e) { return false; }
  }

  /** This app's version: with a new Sorbet, the other one can be made again too. */
  static String state(Context c) {
    try { return "gradient " + c.getPackageManager().getPackageInfo(c.getPackageName(), 0).versionCode; } catch (PackageManager.NameNotFoundException e) { return ""; }
  }

  static boolean waiting(Context c) { Store s = Store.get(c); return installed(c) && (!state(c).equals(s.built()) || !s.hasAll()); }

  static File make(Context c, PrivateKey key, X509Certificate cert) throws Exception {
    Catalog cat = Catalog.get(c);
    Store s = Store.get(c);
    Map<String, Icon> icons = new LinkedHashMap<>();
    for (String k : cat.icons.keySet()) icons.put(k, k.equals("pack_icon") ? cat.icons.get(k) : Look.gradient(cat.icons.get(k)));
    for (Icon d : cat.days()) icons.put(d.key, Look.gradient(d));
    Map<String, String> filter = new LinkedHashMap<>(cat.filter);
    List<Apps.App> apps = Apps.scan(c);
    // The library has thousands of icons, so Sorbet Gradient takes only those for the apps on this phone.
    Map<String, String> names = Apps.otherNames(c, apps), slot = new LinkedHashMap<>();
    filter.values().removeIf(k -> !cat.drawn(k));
    for (Apps.App a : apps) if (a.key != null) names.put(a.component, a.key);
    for (String k : new java.util.TreeSet<>(names.values())) if (!cat.drawn(k) && slot.size() < cat.librarySlots) {
      String n = String.format(java.util.Locale.ROOT, "lib_%03d", slot.size());
      slot.put(k, n); icons.put(n, Look.gradient(cat.icon(k)));
    }
    for (Map.Entry<String, String> e : names.entrySet()) { String k = slot.getOrDefault(e.getValue(), e.getValue()); if (icons.containsKey(k)) filter.put(Catalog.full(e.getKey()), k); }
    List<String> list = new ArrayList<>(cat.icons.keySet());
    list.remove("pack_icon"); list.addAll(slot.values());
    File dir = new File(c.getCacheDir(), "build");
    dir.mkdirs();
    File out = new File(dir, "my-sorbet.apk");
    File template = new File(dir, "template.apk");
    try (InputStream in = c.getAssets().open("template.apk")) { java.nio.file.Files.copy(in, template.toPath(), java.nio.file.StandardCopyOption.REPLACE_EXISTING); }
    try {
      PackBuilder.build(template, icons, filter, list, s.nextVersion(), new File(dir, "unsigned.apk"), out, key, Collections.singletonList(cert));
    } finally { template.delete(); }
    return out;
  }

  /** The signing key is made on this phone and never leaves it. */
  static KeyStore.PrivateKeyEntry key() throws Exception {
    KeyStore ks = KeyStore.getInstance("AndroidKeyStore");
    ks.load(null);
    if (!ks.containsAlias("my-sorbet")) {
      KeyPairGenerator g = KeyPairGenerator.getInstance(KeyProperties.KEY_ALGORITHM_EC, "AndroidKeyStore");
      g.initialize(new KeyGenParameterSpec.Builder("my-sorbet", KeyProperties.PURPOSE_SIGN).setAlgorithmParameterSpec(new java.security.spec.ECGenParameterSpec("secp256r1")).setDigests(KeyProperties.DIGEST_SHA256).build());
      g.generateKeyPair();
    }
    return (KeyStore.PrivateKeyEntry) ks.getEntry("my-sorbet", null);
  }

  /** Builds the pack and hands it to Android, which asks the person to confirm. Run off the main thread. */
  static void install(Context c) throws Exception {
    Store.get(c).pending(state(c));
    KeyStore.PrivateKeyEntry k = key();
    File apk = make(c, k.getPrivateKey(), (X509Certificate) k.getCertificate());
    PackageInstaller.SessionParams p = new PackageInstaller.SessionParams(PackageInstaller.SessionParams.MODE_FULL_INSTALL);
    p.setAppPackageName(PACKAGE);
    commit(c, p, apk, "pack");
    apk.delete();
  }

  /** Hands an app file to Android. InstallReceiver hears how it went. */
  static void commit(Context c, PackageInstaller.SessionParams p, File apk, String what) throws java.io.IOException {
    PackageInstaller pi = c.getPackageManager().getPackageInstaller();
    int id = pi.createSession(p);
    try (PackageInstaller.Session session = pi.openSession(id)) {
      try (InputStream in = new FileInputStream(apk); OutputStream out = session.openWrite(what, 0, apk.length())) {
        byte[] buf = new byte[65536];
        for (int n; (n = in.read(buf)) > 0; ) out.write(buf, 0, n);
        session.fsync(out);
      }
      int flags = PendingIntent.FLAG_UPDATE_CURRENT | (android.os.Build.VERSION.SDK_INT >= 31 ? PendingIntent.FLAG_MUTABLE : 0);
      session.commit(PendingIntent.getBroadcast(c, id, new Intent(c, InstallReceiver.class).setAction(what), flags).getIntentSender());
    }
  }
}
