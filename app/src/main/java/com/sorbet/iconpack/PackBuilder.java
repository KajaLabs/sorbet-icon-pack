package com.sorbet.iconpack;

import com.android.apksig.ApkSigner;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.charset.StandardCharsets;
import java.security.PrivateKey;
import java.security.cert.X509Certificate;
import java.util.Collections;
import java.util.List;
import java.util.Map;
import java.util.zip.CRC32;
import java.util.zip.ZipEntry;
import java.util.zip.ZipFile;

import java.util.zip.ZipOutputStream;

/** Fills the empty pack with the icons and signs it. No Android calls here, so it can be tested on a computer. */
final class PackBuilder {
  static final int MARK = 1987654321; // versionCode in custom/build.gradle

  /** icons: finished drawings by key. filter: app name to icon. */
  static void build(File template, Map<String, Icon> icons, Map<String, String> filter,
      List<String> list, int version, File unsigned, File out, PrivateKey key, List<X509Certificate> certs) throws Exception {
    Map<String, Integer> slot = new java.util.HashMap<>(); // gradient to its place among the empty pack's colours
    List<int[]> fades = new java.util.ArrayList<>();
    List<Icon.Shape> all = new java.util.ArrayList<>();
    for (Icon i : icons.values()) { all.addAll(i.back); all.addAll(i.front); }
    for (Icon.Shape s : all) if (s.fade != null && slot.putIfAbsent(java.util.Arrays.toString(s.fade), fades.size()) == null) fades.add(s.fade);
    int first, room = 0;
    try (ZipFile in = new ZipFile(template)) {
      try (InputStream s = in.getInputStream(in.getEntry("res/xml/fades.xml"))) { first = reference(read(s)); }
      while (in.getEntry(fadeFile(room)) != null) room++;
    }
    int places = room;
    java.util.function.ToIntFunction<int[]> number = f -> { int n = slot.get(java.util.Arrays.toString(f)); return n < places ? first + n : 0; }; // no place left: a plain colour
    boolean marked = false;
    int filled = 0;
    try (ZipFile in = new ZipFile(template); ZipOutputStream zip = new ZipOutputStream(new FileOutputStream(unsigned))) {
      for (ZipEntry e : Collections.list(in.entries())) { // by its index: the build tool leaves filler between the real files
        String n = e.getName();
        if (n.isEmpty() || n.startsWith("META-INF/")) continue;
        byte[] data;
        try (InputStream s = in.getInputStream(e)) { data = read(s); }
        String file = n.substring(n.lastIndexOf('/') + 1), base = file.contains(".") ? file.substring(0, file.indexOf('.')) : file;
        if (n.equals("AndroidManifest.xml")) { marked = version(data, version); }
        else if (n.equals("assets/appfilter.xml")) data = filterText(filter, days(icons, filter));
        else if (n.startsWith("res/color/fade_")) { int f = Integer.parseInt(base.substring(5)); if (f < fades.size()) data = Axml.gradient(fades.get(f)); }
        else if (n.equals("assets/drawable.xml")) data = listText(list);
        else if (n.equals("res/xml/appfilter.xml")) data = Axml.appfilter(filter, days(icons, filter));
        else if (n.equals("res/xml/drawable.xml")) data = Axml.drawables(list);
        else if (n.startsWith("res/drawable") && !n.contains("anydpi") && (base.endsWith("_bg") || base.endsWith("_fg"))) {
          String k = base.substring(0, base.length() - 3);
          boolean back = base.endsWith("_bg");
          if (icons.containsKey(k)) { Icon i = icons.get(k); data = back ? Axml.vector(i.back, number) : Axml.vector(i.front, number); filled++; }
        }
        ZipEntry w = new ZipEntry(n);
        w.setTime(315532800000L);
        if (n.equals("resources.arsc") || n.endsWith(".png")) { // the system requires the resource table to be stored uncompressed
          CRC32 crc = new CRC32(); crc.update(data);
          w.setMethod(ZipEntry.STORED); w.setSize(data.length); w.setCompressedSize(data.length); w.setCrc(crc.getValue());
        }
        zip.putNextEntry(w); zip.write(data); zip.closeEntry();
      }
    }
    if (!marked) throw new IOException("version marker not found");
    if (filled != 2 * icons.size()) throw new IOException("filled " + filled + " of " + 2 * icons.size());
    new ApkSigner.Builder(Collections.singletonList(new ApkSigner.SignerConfig.Builder("sorbet", key, certs).build()))
        .setInputApk(unsigned).setOutputApk(out).setMinSdkVersion(26).setV1SigningEnabled(false).setV2SigningEnabled(true).setV3SigningEnabled(false).setV4SigningEnabled(false).build().sign();
    unsigned.delete();
  }

  private static String fadeFile(int n) { return String.format(java.util.Locale.ROOT, "res/color/fade_%03d.xml", n); }
  /** The one resource number in a compiled file. */
  private static int reference(byte[] xml) throws IOException {
    ByteBuffer b = ByteBuffer.wrap(xml).order(ByteOrder.LITTLE_ENDIAN);
    for (int i = 0; i + 4 <= xml.length; i += 4) if (b.getInt(i) >>> 24 == 0x7f) return b.getInt(i);
    throw new IOException("no gradients in the empty pack");
  }

  private static boolean version(byte[] manifest, int version) {
    ByteBuffer b = ByteBuffer.wrap(manifest).order(ByteOrder.LITTLE_ENDIAN);
    for (int i = 0; i + 4 <= manifest.length; i += 4) if (b.getInt(i) == MARK) { b.putInt(i, version); return true; }
    return false;
  }

  /** The calendar apps whose icon shows today's date. */
  private static List<String> days(Map<String, Icon> icons, Map<String, String> filter) {
    List<String> out = new java.util.ArrayList<>();
    if (icons.containsKey("calendar_1")) for (Map.Entry<String, String> e : filter.entrySet()) if (e.getValue().equals("calendar") && e.getKey().startsWith("ComponentInfo")) out.add(e.getKey());
    return out;
  }

  private static byte[] filterText(Map<String, String> filter, List<String> days) {
    StringBuilder s = new StringBuilder("<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<resources>\n");
    for (Map.Entry<String, String> e : filter.entrySet()) s.append("  <item component=\"").append(e.getKey()).append("\" drawable=\"").append(e.getValue()).append("\"/>\n");
    for (String c : days) s.append("  <calendar component=\"").append(c).append("\" prefix=\"calendar_\"/>\n");
    return s.append("</resources>\n").toString().getBytes(StandardCharsets.UTF_8);
  }

  private static byte[] listText(List<String> list) {
    StringBuilder s = new StringBuilder("<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<resources>\n  <version>1</version>\n  <category title=\"All\"/>\n");
    for (String n : list) s.append("  <item drawable=\"").append(n).append("\"/>\n");
    return s.append("</resources>\n").toString().getBytes(StandardCharsets.UTF_8);
  }

  static byte[] read(InputStream in) throws IOException {
    ByteArrayOutputStream out = new ByteArrayOutputStream();
    byte[] buf = new byte[16384];
    for (int n; (n = in.read(buf)) > 0; ) out.write(buf, 0, n);
    return out.toByteArray();
  }
}
