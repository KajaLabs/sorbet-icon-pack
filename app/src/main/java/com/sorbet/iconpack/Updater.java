package com.sorbet.iconpack;

import android.content.Context;
import android.content.pm.PackageInstaller;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import org.json.JSONArray;
import org.json.JSONObject;

/** Looks for a newer Sorbet Icons and installs it over this one. Only reads two public files and sends nothing about the person. */
final class Updater {
  static String base = BuildConfig.UPDATES;

  static final class Release {
    int version; long size; String name, file, sha256, notes = "";
    String megabytes() { return Math.max(1, Math.round(size / 1e6)) + " MB"; }
  }
  interface Progress { void at(int percent); }

  /** The newest version, or null if this one is up to date. */
  static Release check(Context c) throws Exception {
    JSONObject o = json(base + "update.json", 15000);
    Release r = new Release();
    r.version = o.getInt("version"); r.name = o.getString("name"); r.file = o.getString("file"); r.size = o.getLong("size"); r.sha256 = o.getString("sha256");
    if (!r.file.matches("[\\w.-]+\\.apk")) throw new IOException("Unexpected file name");
    JSONArray n = o.optJSONArray("notes");
    for (int i = 0; n != null && i < n.length(); i++) r.notes += "• " + n.getString(i) + "\n";
    return r.version > c.getPackageManager().getPackageInfo(c.getPackageName(), 0).versionCode ? r : null;
  }

  private static JSONObject json(String url, int wait) throws IOException, org.json.JSONException {
    HttpURLConnection h = open(url, wait);
    try (InputStream in = h.getInputStream()) { return new JSONObject(new String(PackBuilder.read(in), StandardCharsets.UTF_8)); } finally { h.disconnect(); }
  }

  /** Downloads the version and makes sure it arrived whole. */
  static File download(Context c, Release r, Progress p) throws Exception {
    File dir = new File(c.getCacheDir(), "update"), f = new File(dir, "sorbet.apk");
    dir.mkdirs();
    MessageDigest sha = MessageDigest.getInstance("SHA-256");
    HttpURLConnection h = open(base + r.file, 15000);
    long done = 0;
    try (InputStream in = h.getInputStream(); OutputStream out = new FileOutputStream(f)) {
      byte[] buf = new byte[65536];
      int last = -1;
      for (int n; (n = in.read(buf)) > 0; ) {
        done += n;
        if (done > r.size) break;
        out.write(buf, 0, n); sha.update(buf, 0, n);
        int percent = (int) (done * 100 / r.size);
        if (percent != last) p.at(last = percent);
      }
    } finally { h.disconnect(); }
    StringBuilder hex = new StringBuilder();
    for (byte b : sha.digest()) hex.append(String.format(java.util.Locale.ROOT, "%02x", b));
    if (done != r.size || !hex.toString().equals(r.sha256)) { f.delete(); throw new IOException("The download was incomplete"); }
    return f;
  }

  /** Android only accepts the file if it's signed with the same key as this app. */
  static void install(Context c, File apk) throws IOException {
    PackageInstaller.SessionParams p = new PackageInstaller.SessionParams(PackageInstaller.SessionParams.MODE_FULL_INSTALL);
    p.setAppPackageName(c.getPackageName());
    if (android.os.Build.VERSION.SDK_INT >= 31) p.setRequireUserAction(PackageInstaller.SessionParams.USER_ACTION_NOT_REQUIRED);
    MyPack.commit(c, p, apk, "update");
    apk.delete();
  }

  private static HttpURLConnection open(String url, int wait) throws IOException {
    HttpURLConnection h = (HttpURLConnection) new URL(url).openConnection();
    h.setConnectTimeout(wait); h.setReadTimeout(2 * wait); h.setUseCaches(false);
    h.setRequestProperty("Accept", "*/*");
    h.setRequestProperty("User-Agent", "Sorbet-Icons"); // Android's own text names the phone's model
    if (h.getResponseCode() != 200) { int code = h.getResponseCode(); h.disconnect(); throw new IOException("The download page answered " + code); }
    return h;
  }
}
