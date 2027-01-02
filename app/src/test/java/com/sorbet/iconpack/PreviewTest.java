package com.sorbet.iconpack;

import static org.junit.Assert.assertTrue;
import android.graphics.*;
import java.io.*;
import java.nio.file.*;
import java.security.MessageDigest;
import org.junit.Test;
import org.junit.runner.RunWith;

/** Draws the two icon previews for the README, with the app's own code. */
@RunWith(org.robolectric.RobolectricTestRunner.class)
public class PreviewTest {
  static final String[] ICONS = ("whatsapp instagram gmail chrome maps youtube spotify netflix discord reddit steam telegram "
      + "weather camera calendar clock photos settings shazam bluesky duolingo amazon dominos balatro").split(" ");

  @Test public void readmePreviews() throws Exception {
    Catalog cat = Catalog.get(T.phone());
    for (int g = 0; g < 2; g++) {
      Bitmap b = Bitmap.createBitmap(11 * 149 + 120, 269, Bitmap.Config.ARGB_8888); Canvas k = new Canvas(b);
      for (int i = 0; i < ICONS.length; i++) {
        assertTrue(ICONS[i], cat.has(ICONS[i]));
        Icon x = cat.icon(ICONS[i]); IconDrawable d = new IconDrawable(g == 1 ? Look.gradient(x) : x);
        int l = i % 12 * 149, t = i / 12 * 149; d.setBounds(l, t, l + 120, t + 120); d.draw(k);
      }
      try (OutputStream o = new FileOutputStream(T.out(g == 0 ? "icons-sorbet.png" : "icons-gradient.png"))) { b.compress(Bitmap.CompressFormat.PNG, 100, o); }
    }
    // what they were drawn from, so a release can tell whether they are up to date
    MessageDigest m = MessageDigest.getInstance("SHA-256");
    for (String f : new String[] {"src/main/assets/icons.json", "src/main/java/com/sorbet/iconpack/Look.java"}) m.update(Files.readAllBytes(Paths.get(f)));
    StringBuilder s = new StringBuilder(); for (byte x : m.digest()) s.append(String.format("%02x", x));
    Files.write(T.out("icons-preview.txt").toPath(), s.toString().getBytes("UTF-8"));
  }
}
