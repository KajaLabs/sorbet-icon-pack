package com.sorbet.iconpack;

import android.graphics.Canvas;
import android.graphics.ColorFilter;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.PixelFormat;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import androidx.core.graphics.PathParser;
import java.util.Map;

/** Draws an icon the way a launcher does: the middle 72 of 108 units, in a rounded square. */
final class IconDrawable extends Drawable {
  private static final Map<String, Path> PATHS = new java.util.LinkedHashMap<String, Path>(256, .75f, true) { @Override protected boolean removeEldestEntry(Map.Entry<String, Path> e) { return size() > 3000; } };
  private final Icon icon;
  private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
  private final Path clip = new Path();

  IconDrawable(Icon icon) { this.icon = icon; }
  private static android.graphics.Shader shader(int[] fade) { return fade == null ? null : new android.graphics.LinearGradient(Icon.FADE[0], Icon.FADE[1], Icon.FADE[2], Icon.FADE[3], fade, null, android.graphics.Shader.TileMode.CLAMP); }

  static synchronized Path path(String d) {
    Path p = PATHS.get(d);
    if (p == null) PATHS.put(d, p = PathParser.createPathFromPathData(d));
    return p;
  }

  static void shapes(Canvas c, Paint paint, Iterable<Icon.Shape> shapes) {
    paint.setStrokeCap(Paint.Cap.ROUND); paint.setStrokeJoin(Paint.Join.ROUND);
    for (Icon.Shape s : shapes) {
      paint.setColor(s.color); paint.setStyle(s.stroke == 0 ? Paint.Style.FILL : Paint.Style.STROKE); paint.setStrokeWidth(s.stroke); paint.setShader(shader(s.fade));
      c.drawPath(path(s.path), paint);
    }
    paint.setStyle(Paint.Style.FILL); paint.setShader(null);
  }

  @Override public void draw(Canvas c) {
    Rect b = getBounds();
    float k = b.width() / 72f;
    c.save();
    c.translate(b.left, b.top); c.scale(k, k); c.translate(-18, -18);
    c.clipPath(clip);
    shapes(c, paint, icon.back);
    shapes(c, paint, icon.front);
    c.restore();
  }

  @Override protected void onBoundsChange(Rect b) { clip.reset(); clip.addRoundRect(18, 18, 90, 90, 22, 22, Path.Direction.CW); }
  @Override public void setAlpha(int a) {}
  @Override public void setColorFilter(ColorFilter f) {}
  @Override public int getOpacity() { return PixelFormat.TRANSLUCENT; }
}
