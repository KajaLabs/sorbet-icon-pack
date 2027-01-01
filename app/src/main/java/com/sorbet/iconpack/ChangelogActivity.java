package com.sorbet.iconpack;

import android.app.Activity;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import java.io.IOException;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;

/** What changed in every version, read from assets/changelog.txt. */
public class ChangelogActivity extends Activity {
  @Override protected void onCreate(Bundle state) {
    super.onCreate(state);
    Ui ui = new Ui(this);
    getWindow().setStatusBarColor(ui.page); getWindow().setNavigationBarColor(ui.page);
    getWindow().getDecorView().setSystemUiVisibility(ui.night ? 0 : View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR | (android.os.Build.VERSION.SDK_INT >= 27 ? View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR : 0));
    LinearLayout l = ui.column();
    l.setPadding(ui.dp(20), ui.dp(8), ui.dp(20), ui.dp(28));
    TextView back = ui.text("‹ Back", 16, ui.night ? 0xFFC9BDFB : 0xFF5F49B8, true);
    back.setGravity(Gravity.CENTER_VERTICAL); back.setMinHeight(ui.dp(48)); back.setPadding(0, 0, ui.dp(24), 0);
    ui.tap(back, this::finish);
    l.addView(back, new LinearLayout.LayoutParams(-2, -2));
    TextView h = ui.text("Changelog", 28, ui.ink, true); Ui.heading(h);
    l.addView(h);
    String text = "";
    try (InputStream in = getAssets().open("changelog.txt")) { text = new String(PackBuilder.read(in), StandardCharsets.UTF_8); } catch (IOException e) { /* always there */ }
    String mine = Request.version(this);
    LinearLayout card = null;
    for (String line : text.split("\n")) {
      if (line.startsWith("# ")) {
        String version = line.substring(2);
        card = ui.card();
        card.addView(ui.title("Version " + version + (version.equals(mine) ? " · yours" : "")));
        l.addView(card, ui.wide(14));
      } else if (line.startsWith("- ") && card != null) {
        LinearLayout r = ui.row();
        r.setGravity(Gravity.TOP);
        TextView dot = ui.text("•", 15, ui.faint, false);
        dot.setImportantForAccessibility(View.IMPORTANT_FOR_ACCESSIBILITY_NO);
        r.addView(dot); r.addView(ui.text(line.substring(2), 15, ui.ink, false), ui.share(10));
        card.addView(r, ui.wide(6));
      }
    }
    ScrollView s = new ScrollView(this);
    s.setBackgroundColor(ui.page); s.setFitsSystemWindows(true); s.addView(l);
    setContentView(s);
  }
}
