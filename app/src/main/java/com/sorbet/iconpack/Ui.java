package com.sorbet.iconpack;

import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.Configuration;
import android.graphics.Typeface;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.GradientDrawable;
import android.graphics.drawable.RippleDrawable;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.BaseAdapter;
import android.widget.FrameLayout;
import android.widget.GridView;
import android.widget.HorizontalScrollView;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.SeekBar;
import android.widget.TextView;
import androidx.core.content.res.ResourcesCompat;
import java.util.List;
import java.util.function.Consumer;
import java.util.function.IntConsumer;
import java.util.function.IntFunction;
import java.util.function.Supplier;

/** The few building blocks every screen uses. */
final class Ui {
  final Context c;
  final boolean night;
  final int page, card, ink, faint, line, accent = 0xFF7A63D2, onAccent = 0xFFFFFFFF;
  final Typeface bold;

  Ui(Context c) {
    this.c = c;
    night = (c.getResources().getConfiguration().uiMode & Configuration.UI_MODE_NIGHT_MASK) == Configuration.UI_MODE_NIGHT_YES;
    page = night ? 0xFF1B1D2B : 0xFFF4F2FA; card = night ? 0xFF282B3E : 0xFFFFFFFF; ink = night ? 0xFFF1F0F8 : 0xFF2F3350;
    faint = night ? 0xFFADB0C8 : 0xFF666B8A; line = night ? 0xFF3C405A : 0xFFDEDBEC;
    bold = ResourcesCompat.getFont(c, R.font.nunito);
  }

  int dp(float v) { return Math.round(v * c.getResources().getDisplayMetrics().density); }

  TextView text(String s, float size, int color, boolean heavy) {
    TextView t = new TextView(c);
    t.setText(s); t.setTextSize(size); t.setTextColor(color); t.setLineSpacing(0, 1.12f);
    if (heavy) t.setTypeface(bold);
    return t;
  }
  TextView title(String s) { TextView t = text(s, 18, ink, true); heading(t); return t; }
  static void heading(View v) { androidx.core.view.ViewCompat.setAccessibilityHeading(v, true); }
  TextView note(String s) { return text(s, 14, faint, false); }

  GradientDrawable round(int color, float r) { GradientDrawable g = new GradientDrawable(); g.setColor(color); g.setCornerRadius(dp(r)); return g; }
  Drawable press(Drawable d, float r) { return new RippleDrawable(ColorStateList.valueOf(night ? 0x33FFFFFF : 0x227A63D2), d, round(0xFFFFFFFF, r)); }

  TextView button(String s, boolean main, Runnable go) {
    TextView t = text(s, 16, main ? onAccent : night ? 0xFFC9BDFB : 0xFF5F49B8, true);
    t.setGravity(Gravity.CENTER); t.setMinHeight(dp(48)); t.setPadding(dp(18), dp(10), dp(18), dp(10));
    t.setBackground(press(round(main ? accent : night ? 0xFF383B55 : 0xFFE9E4FA, 16), 16));
    tap(t, go);
    return t;
  }

  void tap(View v, Runnable go) {
    v.setOnClickListener(x -> go.run());
    v.setAccessibilityDelegate(new View.AccessibilityDelegate() {
      @Override public void onInitializeAccessibilityNodeInfo(View host, android.view.accessibility.AccessibilityNodeInfo i) { super.onInitializeAccessibilityNodeInfo(host, i); i.setClassName("android.widget.Button"); }
    });
  }

  LinearLayout column() { LinearLayout l = new LinearLayout(c); l.setOrientation(LinearLayout.VERTICAL); return l; }
  LinearLayout row() { LinearLayout l = new LinearLayout(c); l.setGravity(Gravity.CENTER_VERTICAL); return l; }
  LinearLayout card() { LinearLayout l = column(); l.setBackground(round(card, 22)); l.setPadding(dp(16), dp(16), dp(16), dp(16)); return l; }

  LinearLayout.LayoutParams wide(int top) { LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(-1, -2); p.topMargin = dp(top); return p; }
  LinearLayout.LayoutParams share(int left) { LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(0, -2, 1); p.leftMargin = dp(left); return p; }

  ImageView image(Drawable d, int size) {
    ImageView v = new ImageView(c);
    v.setImageDrawable(d); v.setLayoutParams(new LinearLayout.LayoutParams(dp(size), dp(size)));
    return v;
  }

  /** A row of choices of which one is on. */
  LinearLayout choices(String[] names, int on, IntConsumer pick) {
    LinearLayout l = row();
    l.setBackground(round(night ? 0xFF1F2132 : 0xFFECE9F6, 16)); l.setPadding(dp(4), dp(4), dp(4), dp(4));
    for (int i = 0; i < names.length; i++) {
      int n = i;
      TextView t = text(names[i], 14, i == on ? onAccent : ink, true);
      t.setGravity(Gravity.CENTER); t.setMinHeight(dp(44)); t.setSelected(i == on); t.setMaxLines(2);
      // Very large text would break a long word in two, so it grows a little less here.
      for (String w : names[i].split(" ")) if (w.length() > 8) t.setTextSize(android.util.TypedValue.COMPLEX_UNIT_DIP, 14 * Math.min(1.15f, c.getResources().getConfiguration().fontScale));
      t.setBackground(press(round(i == on ? accent : 0, 13), 13));
      tap(t, () -> pick.accept(n));
      l.addView(t, new LinearLayout.LayoutParams(0, -2, 1));
    }
    return l;
  }

  GridView grid(int columnDp) {
    GridView g = new GridView(c);
    g.setNumColumns(GridView.AUTO_FIT); g.setColumnWidth(dp(columnDp)); g.setStretchMode(GridView.STRETCH_COLUMN_WIDTH);
    g.setVerticalSpacing(dp(6)); g.setSelector(press(round(0, 18), 18)); g.setClipToPadding(false);
    return g;
  }

  /** Icons with their names underneath. */
  static final class Cell { boolean picked; String key, name; Supplier<Drawable> picture; boolean mark; Cell(String key, String name, Supplier<Drawable> picture, boolean mark) { this.key = key; this.name = name; this.picture = picture; this.mark = mark; } }

  final class Cells extends BaseAdapter {
    List<Cell> items;
    Cells(List<Cell> items) { this.items = items; }
    @Override public int getCount() { return items.size(); }
    @Override public Object getItem(int i) { return items.get(i); }
    @Override public long getItemId(int i) { return i; }
    @Override public View getView(int i, View old, ViewGroup parent) {
      LinearLayout l = (LinearLayout) old;
      if (l == null) {
        l = column(); l.setGravity(Gravity.CENTER_HORIZONTAL); l.setPadding(dp(4), dp(8), dp(4), dp(8));
        l.addView(image(null, 58));
        TextView t = text("", 12, ink, false);
        t.setGravity(Gravity.CENTER); t.setMaxLines(1); t.setEllipsize(android.text.TextUtils.TruncateAt.END); t.setPadding(0, dp(5), 0, 0);
        l.addView(t, new LinearLayout.LayoutParams(-1, -2));
      }
      Cell x = items.get(i);
      ((ImageView) l.getChildAt(0)).setImageDrawable(x.picture.get());
      ((TextView) l.getChildAt(1)).setText(x.picked ? "✓ " + x.name : x.mark ? "• " + x.name : x.name);
      l.setBackground(x.picked ? round(night ? 0xFF4B4675 : 0xFFDDD5FA, 18) : null);
      l.setContentDescription(x.name + (x.picked ? ", picked" : x.mark ? ", has a note" : ""));
      return l;
    }
  }

  android.app.AlertDialog.Builder dialog() { return new android.app.AlertDialog.Builder(c, night ? android.R.style.Theme_DeviceDefault_Dialog_Alert : android.R.style.Theme_DeviceDefault_Light_Dialog_Alert); }
}
