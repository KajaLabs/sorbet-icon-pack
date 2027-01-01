package com.sorbet.iconpack;

import android.content.ClipData;
import android.content.ContentValues;
import android.content.Context;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.Typeface;
import android.graphics.drawable.Drawable;
import android.net.Uri;
import android.provider.MediaStore;
import android.text.StaticLayout;
import android.text.TextUtils;
import android.text.TextPaint;
import androidx.core.content.FileProvider;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.OutputStream;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;

/** The message to the icon makers: which apps need an icon, which icons to change, and a picture of the original logos. */
final class Request {
  static String text(Context c, List<Apps.App> apps, List<Apps.App> missing, Map<String, String> otherNames) {
    Store s = Store.get(c);
    Catalog cat = Catalog.get(c);
    StringBuilder t = new StringBuilder("Sorbet Icons request (version ").append(version(c)).append(")\n");
    if (!missing.isEmpty()) {
      t.append("\nApps without an icon:\n");
      int n = 1;
      for (Apps.App a : missing) t.append(n++).append(". ").append(a.label).append(" | ").append(a.component).append("\n");
    }
    if (!s.redraw.isEmpty()) {
      t.append("\nAutomatic icons to redraw:\n");
      for (String k : s.redraw) t.append("- ").append(cat.name(k)).append(" (").append(k).append(")").append(where(apps, k)).append("\n");
    }
    if (!s.notes.isEmpty()) {
      t.append("\nIcons to change:\n");
      for (Map.Entry<String, String> e : s.notes.entrySet()) if (cat.has(e.getKey())) t.append("- ").append(cat.name(e.getKey())).append(" (").append(e.getKey()).append("): ").append(e.getValue()).append("\n");
    }
    if (!otherNames.isEmpty()) {
      t.append("\nOther names for apps with an icon:\n");
      for (Map.Entry<String, String> e : otherNames.entrySet()) t.append("- ").append(e.getValue()).append(" | ").append(e.getKey()).append("\n");
    }
    return t.toString();
  }

  /** GitHub refuses addresses much longer than this. */
  static final int LONGEST = 6000;

  /** A new issue on GitHub with the request filled in. The person posts it there. A list that's too long is cut: then whole is false. */
  static Uri issue(Context c, List<Apps.App> apps, List<Apps.App> missing, Map<String, String> otherNames, boolean whole) {
    Store s = Store.get(c);
    List<String> names = new ArrayList<>();
    for (Apps.App a : missing) names.add(a.label);
    for (String k : s.redraw) names.add(Catalog.get(c).name(k));
    for (String k : s.notes.keySet()) if (Catalog.get(c).has(k) && !s.redraw.contains(k)) names.add(Catalog.get(c).name(k));
    String title = "Icon request" + (names.isEmpty() ? "" : ": " + TextUtils.join(", ", names.subList(0, Math.min(3, names.size()))) + (names.size() > 3 ? " and " + (names.size() - 3) + " more" : ""));
    String body = whole ? "```\n" + text(c, apps, missing, otherNames) + "```\n" : "Paste the copied request here.\n";
    return Uri.parse(BuildConfig.ISSUES).buildUpon().appendQueryParameter("title", title).appendQueryParameter("body", body).build();
  }

  private static Apps.App find(List<Apps.App> apps, String key) { for (Apps.App a : apps) if (key.equals(a.key)) return a; return null; }
  private static String where(List<Apps.App> apps, String key) { Apps.App a = find(apps, key); return a == null ? "" : " | " + a.component; }

  static String version(Context c) {
    try { return c.getPackageManager().getPackageInfo(c.getPackageName(), 0).versionName; } catch (Exception e) { return "?"; }
  }

  /** How many apps fit in one picture while its small print stays readable. */
  static final int PER_PICTURE = 8;

  /** The whole request as ordinary pictures: each app's original logo next to its name and its technical name, then the notes. */
  static List<Bitmap> pictures(Context c, List<Apps.App> apps, List<Apps.App> missing) {
    Store s = Store.get(c);
    Catalog cat = Catalog.get(c);
    List<Object[]> rows = new ArrayList<>(); // logo, name, small print
    for (Apps.App a : missing) rows.add(new Object[] {Apps.logo(c, a.component), a.label, a.component});
    for (String k : s.redraw) { // the original logo if the app is here, or else our simple icon
      Apps.App a = find(apps, k);
      String note = s.notes.get(k);
      rows.add(new Object[] {a != null ? Apps.logo(c, a.component) : new IconDrawable(cat.icon(k)), "Redraw " + cat.name(k), k + (a != null ? "\n" + a.component : "") + (note != null ? "\nNote: " + note : "")});
    }
    for (Map.Entry<String, String> e : s.notes.entrySet()) if (cat.has(e.getKey()) && !s.redraw.contains(e.getKey())) rows.add(new Object[] {new IconDrawable(cat.styled(s, e.getKey())), "Change " + cat.name(e.getKey()), e.getValue()});
    List<Bitmap> out = new ArrayList<>();
    int pages = (rows.size() + PER_PICTURE - 1) / PER_PICTURE;
    for (int page = 0; page < pages; page++) {
      List<Object[]> part = rows.subList(page * PER_PICTURE, Math.min(rows.size(), (page + 1) * PER_PICTURE));
      List<StaticLayout[]> texts = new ArrayList<>();
      int height = 130;
      for (Object[] r : part) {
        StaticLayout[] t = {block((String) r[1], 42, 0xFF2A2E45, Typeface.DEFAULT_BOLD, 2), block((String) r[2], 30, 0xFF4A506E, Typeface.MONOSPACE, 5)}; // in this type I, l and 1 look different
        texts.add(t);
        height += rowHeight(t);
      }
      Bitmap b = Bitmap.createBitmap(WIDTH, height + 20, Bitmap.Config.ARGB_8888);
      Canvas k = new Canvas(b);
      k.drawColor(0xFFFFFFFF);
      k.save(); k.translate(40, 40);
      block("Sorbet Icons request " + version(c) + (pages > 1 ? " (" + (page + 1) + " of " + pages + ")" : ""), 34, 0xFF7A63D2, Typeface.DEFAULT_BOLD, 1).draw(k);
      k.restore();
      int y = 130;
      for (int i = 0; i < part.size(); i++) {
        StaticLayout[] t = texts.get(i);
        Drawable d = (Drawable) part.get(i)[0];
        d.setBounds(40, y, 200, y + 160); d.draw(k);
        k.save(); k.translate(LEFT, y); t[0].draw(k); k.translate(0, t[0].getHeight() + 6); t[1].draw(k); k.restore();
        y += rowHeight(t);
      }
      out.add(b);
    }
    return out;
  }

  private static final int WIDTH = 1080, LEFT = 236;

  private static int rowHeight(StaticLayout[] t) { return Math.max(160, t[0].getHeight() + 6 + t[1].getHeight()) + 40; }

  private static StaticLayout block(String s, int size, int color, Typeface face, int lines) {
    TextPaint p = new TextPaint(Paint.ANTI_ALIAS_FLAG);
    p.setTextSize(size); p.setColor(color); p.setTypeface(face);
    return StaticLayout.Builder.obtain(s, 0, s.length(), p, WIDTH - LEFT - 40).setMaxLines(lines).setEllipsize(TextUtils.TruncateAt.END).build();
  }

  /** Puts the pictures in the gallery, to attach from there. Needs no permission from Android 10 on. */
  @androidx.annotation.RequiresApi(29)
  static int save(Context c, List<Apps.App> apps, List<Apps.App> missing) throws IOException {
    int n = 0;
    for (Bitmap b : pictures(c, apps, missing)) {
      ContentValues v = new ContentValues();
      v.put(MediaStore.Images.Media.DISPLAY_NAME, "Sorbet request " + (++n) + ".png");
      v.put(MediaStore.Images.Media.MIME_TYPE, "image/png");
      v.put(MediaStore.Images.Media.RELATIVE_PATH, "Pictures/Sorbet Icons");
      Uri u = c.getContentResolver().insert(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, v);
      if (u == null) throw new IOException("The gallery didn't accept the picture");
      try (OutputStream o = c.getContentResolver().openOutputStream(u)) { b.compress(Bitmap.CompressFormat.PNG, 100, o); }
    }
    return n;
  }

  static void attach(Context c, Intent i, File f) {
    Uri u = FileProvider.getUriForFile(c, c.getPackageName() + ".files", f);
    i.setType("image/png").putExtra(Intent.EXTRA_STREAM, u).addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
    i.setClipData(ClipData.newRawUri("", u)); // passes the read permission through the chooser
  }
}
