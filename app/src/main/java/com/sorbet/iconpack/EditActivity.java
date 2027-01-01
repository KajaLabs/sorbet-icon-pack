package com.sorbet.iconpack;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.drawable.Drawable;
import android.os.Bundle;
import android.text.InputType;
import android.view.Gravity;
import android.view.View;
import android.widget.EditText;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;
import java.io.File;
import java.io.FileOutputStream;

/** One icon of the pack: ask to redraw it or say what should change. A note only counts once it is added to the requests. */
public class EditActivity extends Activity {
  private Ui ui;
  private Store store;
  private Catalog cat;
  private String key, label;
  private ScrollView scroll;
  private String draft; // what is typed in the note box, null until it is first shown

  @Override protected void onCreate(Bundle state) {
    super.onCreate(state);
    if (state != null) draft = state.getString("draft");
    ui = new Ui(this); store = Store.get(this); cat = Catalog.get(this);
    key = getIntent().getStringExtra("icon");
    if (key == null || !cat.has(key)) { finish(); return; }
    getWindow().setStatusBarColor(ui.page); getWindow().setNavigationBarColor(ui.page);
    getWindow().getDecorView().setSystemUiVisibility(ui.night ? 0 : View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR | (android.os.Build.VERSION.SDK_INT >= 27 ? View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR : 0));
    label = cat.name(key);
    show();
  }

  private void show() {
    int y = scroll == null ? 0 : scroll.getScrollY();
    LinearLayout l = ui.column();
    l.setPadding(ui.dp(20), ui.dp(8), ui.dp(20), ui.dp(28));
    TextView back = ui.text("‹ Back", 16, ui.night ? 0xFFC9BDFB : 0xFF5F49B8, true);
    back.setGravity(Gravity.CENTER_VERTICAL); back.setMinHeight(ui.dp(48)); back.setPadding(0, 0, ui.dp(24), 0);
    ui.tap(back, this::leave);
    l.addView(back, new LinearLayout.LayoutParams(-2, -2));

    LinearLayout top = ui.column();
    top.setGravity(Gravity.CENTER_HORIZONTAL);
    LinearLayout pics = ui.row(); pics.setGravity(Gravity.CENTER);
    ImageView big = ui.image(picture(), 148), small = ui.image(picture(), 48);
    big.setContentDescription(label + ", preview"); small.setImportantForAccessibility(View.IMPORTANT_FOR_ACCESSIBILITY_NO);
    pics.addView(big);
    LinearLayout.LayoutParams sp = new LinearLayout.LayoutParams(ui.dp(48), ui.dp(48)); sp.leftMargin = ui.dp(20); sp.gravity = Gravity.BOTTOM;
    pics.addView(small, sp);
    top.addView(pics);
    TextView h = ui.text(label, 24, ui.ink, true); Ui.heading(h); h.setGravity(Gravity.CENTER);
    top.addView(h, ui.wide(12));
    l.addView(top);

    LinearLayout ask = ui.card();
    if (!cat.drawn(key)) {
      boolean on = store.redraw.contains(key);
      ask.addView(ui.title("Automatic icon"));
      ask.addView(ui.note(on ? "On your list. Post it under Requests." : "This icon was made automatically. Request one drawn for Sorbet instead."), ui.wide(4));
      ask.addView(ui.button(on ? "Remove from list" : "Request a redraw", !on, () -> { store.redraw(key, !on); show(); }), ui.wide(12));
    }
    ask.addView(ui.title("Request a change"), ui.wide(cat.drawn(key) ? 0 : 20));
    ask.addView(ui.note("Add a note, then post it under Requests. Nothing is sent before that."), ui.wide(4));
    if (draft == null) draft = saved();
    EditText e = MainActivity.field(this, ui, "For example: too far from the logo", draft, InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_FLAG_CAP_SENTENCES | InputType.TYPE_TEXT_FLAG_MULTI_LINE);
    ask.addView(e, ui.wide(12));
    TextView in = ui.text("✓ In your requests", 14, ui.ink, true);
    TextView add = ui.button("Add to requests", true, () -> { addNote(); hideKeyboard(e); show(); });
    TextView off = ui.button("Remove from requests", false, () -> { store.notes.remove(key); store.save(); draft = ""; hideKeyboard(e); show(); toast("Removed from your requests"); });
    Runnable state = () -> {
      boolean has = !saved().isEmpty(), typed = unsaved();
      in.setVisibility(has && !typed ? View.VISIBLE : View.GONE);
      add.setVisibility(typed || !has ? View.VISIBLE : View.GONE);
      add.setEnabled(typed); add.setAlpha(typed ? 1 : .45f);
      add.setText(has ? "Save" : "Add to requests");
      off.setVisibility(has ? View.VISIBLE : View.GONE);
    };
    e.addTextChangedListener(MainActivity.watch(s -> { draft = s; state.run(); }));
    state.run();
    ask.addView(in, ui.wide(12)); ask.addView(add, ui.wide(12)); ask.addView(off, ui.wide(10));
    l.addView(ask, ui.wide(18));
    l.addView(ui.button("Share picture", false, this::share), ui.wide(14));

    scroll = new ScrollView(this);
    scroll.setBackgroundColor(ui.page); scroll.setFitsSystemWindows(true); scroll.addView(l);
    setContentView(scroll);
    scroll.post(() -> scroll.scrollTo(0, y));
  }

  private String saved() { return store.notes.getOrDefault(key, ""); }
  private static String clean(String s) { return s.trim().replace('\n', ' '); }
  /** Something is typed that isn't in the requests yet. An emptied box is not a note; Remove takes one off. */
  private boolean unsaved() { return draft != null && !clean(draft).isEmpty() && !clean(draft).equals(saved()); }
  private void addNote() {
    if (!unsaved()) return;
    boolean had = !saved().isEmpty();
    draft = clean(draft); store.notes.put(key, draft); store.save();
    toast(had ? "Request updated" : "Added to your requests");
  }
  private void toast(String s) { Toast.makeText(this, s, Toast.LENGTH_SHORT).show(); }
  private void hideKeyboard(View v) { getSystemService(android.view.inputmethod.InputMethodManager.class).hideSoftInputFromWindow(v.getWindowToken(), 0); }

  /** Going back with a note that isn't added yet asks first, so it is neither sent unasked nor lost. */
  private void leave() {
    if (!unsaved()) { finish(); return; }
    ui.dialog().setTitle("Add this note to your requests?").setMessage("“" + clean(draft) + "”")
      .setPositiveButton("Add", (d, w) -> { addNote(); finish(); })
      .setNegativeButton("Don't add", (d, w) -> finish())
      .setNeutralButton("Keep writing", null).show();
  }
  @Override public void onBackPressed() { leave(); }
  @Override protected void onSaveInstanceState(Bundle o) { super.onSaveInstanceState(o); o.putString("draft", draft); }

  private Drawable picture() { return new IconDrawable(cat.styled(store, key)); }

  /** For launchers that take a picture for a single icon. */
  private void share() {
    try {
      Bitmap b = Bitmap.createBitmap(512, 512, Bitmap.Config.ARGB_8888);
      Drawable d = picture(); d.setBounds(0, 0, 512, 512); d.draw(new Canvas(b));
      File dir = new File(getCacheDir(), "share"); dir.mkdirs();
      File f = new File(dir, "icon.png");
      try (FileOutputStream out = new FileOutputStream(f)) { b.compress(Bitmap.CompressFormat.PNG, 100, out); }
      Intent i = new Intent(Intent.ACTION_SEND);
      Request.attach(this, i, f);
      startActivity(Intent.createChooser(i, label));
    } catch (Exception e) { Toast.makeText(this, "Couldn't share the picture", Toast.LENGTH_SHORT).show(); }
  }
}
