package com.sorbet.iconpack;

import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageInstaller;
import android.net.Uri;
import android.os.Bundle;
import android.provider.Settings;
import android.text.Editable;
import android.text.InputType;
import android.text.TextWatcher;
import android.view.Gravity;
import android.view.View;
import android.widget.CheckBox;
import android.widget.EditText;
import android.widget.FrameLayout;
import android.widget.GridView;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;
import java.util.TreeSet;

/** Three tabs: all icons, what to ask the makers for, and the two themes. */
public class MainActivity extends Activity {
  static final String[] TABS = {"Icons", "Requests", "Style"};
  private Ui ui;
  private Store store;
  private Catalog cat;
  private FrameLayout body;
  private LinearLayout tabs, news;
  int tab = 0;
  private int filter = -1; // MINE to CHANGED; -1 until the apps are known
  private static final int MINE = 0, DRAWN = 1, SIMPLE = 2, CHANGED = 3; // while picking, CHANGED shows the picked ones and DRAWN isn't used
  private static final String[] GROUPS = {"My apps", "Other apps", "Automatic"};
  private String search = "";
  private List<Apps.App> apps; // null while loading
  private Map<String, String> otherNames = new TreeMap<>();
  private final Map<String, android.graphics.drawable.Drawable> logos = new HashMap<>();
  private final Set<String> skipped = new TreeSet<>();
  private int scroll;
  private boolean busy;
  private static Updater.Release release; // a newer version, once found
  private static boolean checked; // once each time the app starts
  private static int percent = -1; // how far the download is, 100 while installing, -1 when idle
  boolean picking; // choosing simple icons to be redrawn

  @Override protected void onCreate(Bundle state) {
    super.onCreate(state);
    if (!getSystemService(android.os.UserManager.class).isUserUnlocked()) { finish(); return; } // still starting up: saved data can't be read yet
    ui = new Ui(this); store = Store.get(this); cat = Catalog.get(this);
    if (state != null) { tab = state.getInt("tab"); filter = state.getInt("filter", -1); search = state.getString("search", ""); picking = state.getBoolean("picking"); posting = state.getStringArrayList("posting"); }
    store.opened(BuildConfig.VERSION_CODE);
    if (store.redraw.removeIf(k -> !cat.has(k) || cat.drawn(k))) store.save(); // redrawn since
    getWindow().setStatusBarColor(ui.page); getWindow().setNavigationBarColor(ui.card);
    getWindow().getDecorView().setSystemUiVisibility(ui.night ? 0 : View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR | (android.os.Build.VERSION.SDK_INT >= 27 ? View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR : 0));
    LinearLayout root = ui.column();
    root.setBackgroundColor(ui.page); root.setFitsSystemWindows(true);
    body = new FrameLayout(this);
    tabs = ui.row(); tabs.setBackgroundColor(ui.card); tabs.setPadding(ui.dp(8), ui.dp(6), ui.dp(8), ui.dp(6));
    news = ui.row(); news.setBackgroundColor(ui.night ? 0xFF383B55 : 0xFFE9E4FA); news.setPadding(ui.dp(20), ui.dp(10), ui.dp(16), ui.dp(10));
    root.addView(news);
    root.addView(body, new LinearLayout.LayoutParams(-1, 0, 1)); root.addView(tabs);
    setContentView(root);
  }

  @Override protected void onSaveInstanceState(Bundle o) { super.onSaveInstanceState(o); o.putInt("tab", tab); o.putInt("filter", filter); o.putString("search", search); o.putBoolean("picking", picking); if (posting != null) o.putStringArrayList("posting", new ArrayList<>(posting)); }

  @Override public void onBackPressed() { if (picking) pick(false); else super.onBackPressed(); }
  void pick(boolean on) { picking = on; tab = 0; scroll = 0; search = ""; filter = coveredKeys().isEmpty() ? on ? SIMPLE : DRAWN : MINE; show(); }

  @Override protected void onStart() {
    super.onStart();
    InstallReceiver.listener = this::installResult;
    show(); news(); posted();
    if (!checked && store.autoUpdate()) lookForUpdate(false);
    new Thread(() -> {
      List<Apps.App> found = Apps.scan(this);
      Map<String, String> names = Apps.otherNames(this, found);
      Map<String, android.graphics.drawable.Drawable> pictures = new HashMap<>();
      for (Apps.App a : found) if (a.key == null) pictures.put(a.component, Apps.logo(this, a.component));
      Set<String> library = new java.util.HashSet<>();
      for (Apps.App a : found) if (a.key != null && !cat.drawn(a.key)) library.add(a.component);
      runOnUiThread(() -> {
        boolean same = apps != null && ids(apps).equals(ids(found));
        apps = found; otherNames = names; logos.putAll(pictures);
        store.apps(library);
        if (filter < 0) filter = coveredKeys().isEmpty() ? DRAWN : MINE;
        if (!same || tab == 2) show();
      });
    }).start();
  }
  @Override protected void onStop() { super.onStop(); InstallReceiver.listener = null; }

  private static String ids(List<Apps.App> l) { StringBuilder s = new StringBuilder(); for (Apps.App a : l) s.append(a.component).append(' '); return s.toString(); }
  private Set<String> coveredKeys() { Set<String> k = new TreeSet<>(); if (apps != null) for (Apps.App a : apps) if (a.key != null) k.add(a.key); return k; }
  /** Icons of apps on this phone, with the other icons those apps have, such as Assistant in the Google app. */
  private Set<String> installed() {
    Set<String> k = coveredKeys(), packages = new java.util.HashSet<>();
    if (apps != null) for (Apps.App a : apps) packages.add(a.pkg());
    for (Icon i : cat.icons.values()) for (String a : i.apps) if (packages.contains(a.substring(0, Math.max(0, a.indexOf('/'))))) { k.add(i.key); break; }
    return k;
  }
  private List<Apps.App> missing() { List<Apps.App> m = new ArrayList<>(); if (apps != null) for (Apps.App a : apps) if (a.key == null) m.add(a); return m; }

  void open(int t) { tab = t; picking = false; scroll = 0; show(); }

  private void show() {
    View old = body.getChildAt(0);
    if (old instanceof ScrollView) scroll = old.getScrollY(); else if (old != null && old.findViewById(android.R.id.list) != null) scroll = ((GridView) old.findViewById(android.R.id.list)).getFirstVisiblePosition();
    body.removeAllViews();
    body.addView(tab == 0 ? icons() : tab == 1 ? missingTab() : style());
    tabs.removeAllViews();
    int count = missing().size() + store.redraw.size();
    for (int i = 0; i < TABS.length; i++) {
      int n = i;
      boolean on = i == tab;
      TextView t = ui.text(TABS[i] + (i == 1 && count > 0 ? " (" + count + ")" : ""), 15, on ? ui.night ? 0xFFC9BDFB : 0xFF5F49B8 : ui.faint, true);
      t.setGravity(Gravity.CENTER); t.setMinHeight(ui.dp(48)); t.setSelected(on);
      t.setBackground(ui.press(ui.round(on ? ui.night ? 0xFF383B55 : 0xFFE9E4FA : 0, 16), 16));
      ui.tap(t, () -> open(n));
      tabs.addView(t, new LinearLayout.LayoutParams(0, -2, 1));
    }
  }

  // ---- New versions of the app

  /** The strip at the top that says a new version is ready, or that Sorbet Gradient is behind. */
  private void news() {
    news.removeAllViews();
    boolean gradient = release == null && !busy && MyPack.waiting(this);
    news.setVisibility(release != null || gradient ? View.VISIBLE : View.GONE);
    if (gradient) {
      news.addView(ui.text("Sorbet Gradient needs an update", 14, ui.ink, false), ui.share(0));
      news.addView(ui.button("Update", true, this::update));
    }
    if (release == null) return;
    news.addView(ui.text(percent < 0 ? "Version " + release.name + " is ready" : percent < 100 ? "Downloading… " + percent + "%" : "Installing… The app closes when it's done.", 14, ui.ink, false), ui.share(0));
    if (percent < 0) news.addView(ui.button("See update", true, this::offer));
  }

  private void lookForUpdate(boolean asked) {
    checked = true;
    new Thread(() -> {
      Updater.Release r = null; String error = null;
      try { r = Updater.check(this); } catch (Exception e) { error = String.valueOf(e.getMessage()); }
      Updater.Release found = r; String x = error;
      runOnUiThread(() -> {
        if (isDestroyed()) return;
        if (x == null) release = found;
        news();
        if (!asked || isFinishing()) return;
        if (x != null) ui.dialog().setTitle("Couldn't check for updates").setMessage("Check the internet connection and try again.\n\nDetails: " + x).setPositiveButton("OK", null).show();
        else if (found == null) toast("You have the newest version");
        else offer();
      });
    }).start();
  }

  private void offer() {
    if (release == null || percent >= 0) return;
    ui.dialog().setTitle("Sorbet Icons " + release.name).setMessage((release.notes.isEmpty() ? "" : release.notes + "\n") + "Download: " + release.megabytes() + "." + (MyPack.installed(this) ? " Open the app again afterwards to update Sorbet Gradient." : ""))
        .setPositiveButton("Update", (d, w) -> download()).setNegativeButton("Later", null).show();
  }

  private void download() {
    if (percent >= 0) return;
    if (!getPackageManager().canRequestPackageInstalls()) { allow("Allow updates", "Turn on the switch in Android's settings, then come back and tap See update again. This is only needed once."); return; }
    Updater.Release r = release;
    percent = 0; news();
    Context app = getApplicationContext();
    new Thread(() -> {
      String error = null;
      try {
        java.io.File f = Updater.download(app, r, n -> runOnUiThread(() -> { percent = Math.min(n, 99); if (!isDestroyed()) news(); }));
        runOnUiThread(() -> { percent = 100; if (!isDestroyed()) news(); });
        Updater.install(app, f);
      } catch (Exception e) { android.util.Log.e("Sorbet", "update", e); error = String.valueOf(e.getMessage()); }
      String x = error;
      if (x != null) runOnUiThread(() -> { percent = -1; if (!isFinishing() && !isDestroyed()) { news(); notUpdated(x); } });
    }).start();
  }

  private void notUpdated(String why) { ui.dialog().setTitle("Update failed").setMessage("The current version still works. Try again in a few minutes.\n\nDetails: " + why).setPositiveButton("OK", null).setNeutralButton("Copy details", (d, w) -> copy("Sorbet " + Request.version(this) + " update: " + why)).show(); }

  private void allow(String title, String why) {
    ui.dialog().setTitle(title).setMessage(why)
        .setPositiveButton("Open settings", (d, w) -> startActivity(new Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + getPackageName())))).setNegativeButton("Cancel", null).show();
  }

  // ---- Icons

  private View icons() {
    LinearLayout l = ui.column();
    LinearLayout top = ui.column();
    top.setPadding(ui.dp(20), ui.dp(18), ui.dp(20), ui.dp(8));
    TextView h = ui.text(picking ? "Pick icons" : "Sorbet Icons", 28, ui.ink, true);
    Ui.heading(h);
    LinearLayout head = ui.row();
    head.addView(h, ui.share(0));
    TextView done = ui.button("Done", true, () -> open(1));
    if (picking) head.addView(done);
    top.addView(head);
    int f = Math.max(MINE, filter), total = apps == null ? 0 : apps.size(), none = missing().size();
    String automatic = java.text.NumberFormat.getInstance().format(cat.simple());
    top.addView(ui.note(picking ? "Tap the automatic icons that should be redrawn."
        : f == DRAWN ? "Icons for apps that aren't on this phone."
        : f == SIMPLE ? automatic + " simpler icons, made automatically."
        : f == CHANGED ? "Icons with a note."
        : apps == null ? "Checking your apps…" : (total - none) + " of " + total + " apps have an icon. Tap one to request a change."));
    EditText find = field("Search icons", search, false);
    top.addView(find, ui.wide(12));
    GridView g = ui.grid(78);
    g.setId(android.R.id.list); g.setPadding(ui.dp(12), ui.dp(4), ui.dp(12), ui.dp(16));
    TextView empty = ui.note(""); empty.setGravity(Gravity.CENTER); empty.setPadding(ui.dp(32), ui.dp(48), ui.dp(32), 0);
    Ui.Cells cells = ui.new Cells(new ArrayList<>());
    Runnable fill = () -> {
      Set<String> mine = installed();
      if (picking) done.setText(store.redraw.isEmpty() ? "Done" : "Done (" + store.redraw.size() + ")");
      List<Ui.Cell> out = new ArrayList<>();
      String q = search.trim().toLowerCase(java.util.Locale.ROOT);
      int[] matches = new int[GROUPS.length]; // how many each tab has, to point to when this one has none
      for (String[] i : cat.all) {
        boolean drawn = cat.drawn(i[0]), own = mine.contains(i[0]);
        if (picking && drawn || !i[2].contains(q)) continue;
        if (own) matches[MINE]++;
        if (!drawn) matches[SIMPLE]++; else if (!own) matches[DRAWN]++;
        boolean picked = picking && store.redraw.contains(i[0]), changed = changed(i[0]);
        if (f == MINE ? apps != null && !own : f == DRAWN ? apps == null || !drawn || own : f == SIMPLE ? drawn : !(picking ? picked : changed)) continue;
        Ui.Cell x = new Ui.Cell(i[0], i[1], () -> new IconDrawable(cat.styled(store, i[0])), changed && !picking);
        x.picked = picked;
        out.add(x);
      }
      cells.items = out; cells.notifyDataSetChanged();
      if (!out.isEmpty()) return;
      if (q.isEmpty()) { empty.setText(picking ? f == CHANGED ? "Nothing picked yet." : "None of your apps use an automatic icon. The rest are under Automatic." : f == CHANGED ? "No notes yet." : f == DRAWN ? apps == null ? "Checking your apps…" : "All of these apps are on this phone." : "None of your apps have an icon yet."); return; }
      List<String> places = new ArrayList<>();
      for (int i = 0; i < matches.length; i++) if (i != f && matches[i] > 0) places.add(GROUPS[i]);
      empty.setText("No icons here for “" + search.trim() + "”. " + (!places.isEmpty() ? "Look under " + String.join(" or ", places) + "." : picking ? "It may already be redrawn." : "Missing apps are under Requests."));
    };
    java.util.function.IntConsumer go = i -> { filter = i; scroll = 0; g.setSelection(0); show(); };
    if (picking) top.addView(ui.choices(new String[] {GROUPS[MINE], GROUPS[SIMPLE], "Picked"}, f == MINE ? 0 : f == SIMPLE ? 1 : 2, i -> go.accept(new int[] {MINE, SIMPLE, CHANGED}[i])), ui.wide(10));
    else {
      top.addView(ui.choices(GROUPS, f, go), ui.wide(10)); // none is on while the notes show
      LinearLayout links = ui.row();
      links.addView(link("Pick icons to redraw", () -> pick(true)), ui.share(0));
      int changes = 0;
      for (String[] i : cat.all) if (changed(i[0])) changes++;
      if (f == CHANGED) links.addView(link("Close", () -> go.accept(MINE)));
      else if (changes > 0) links.addView(link("Notes (" + changes + ")", () -> go.accept(CHANGED)));
      top.addView(links);
    }
    find.addTextChangedListener(watch(s -> { search = s; fill.run(); }));
    g.setAdapter(cells); g.setOnItemClickListener((p, v, i, id) -> {
      String k = cells.items.get(i).key;
      if (!picking) { edit(k); return; }
      store.redraw(k, !store.redraw.contains(k)); fill.run();
    });
    fill.run();
    int at = scroll; g.post(() -> g.setSelection(at));
    FrameLayout hold = new FrameLayout(this);
    hold.addView(g); hold.addView(empty); g.setEmptyView(empty);
    l.addView(top); l.addView(hold, new LinearLayout.LayoutParams(-1, 0, 1));
    return l;
  }

  private boolean changed(String key) { return store.notes.containsKey(key); }
  private TextView link(String s, Runnable go) {
    TextView t = ui.text(s, 14, ui.night ? 0xFFC9BDFB : 0xFF5F49B8, true);
    t.setGravity(Gravity.CENTER_VERTICAL); t.setMinHeight(ui.dp(48));
    ui.tap(t, go);
    return t;
  }

  private void edit(String key) { startActivity(new Intent(this, EditActivity.class).putExtra("icon", key)); }

  // ---- Missing

  private View missingTab() {
    LinearLayout l = page("Requests");
    List<Apps.App> none = missing();
    if (apps == null) { l.addView(ui.note("Checking your apps…")); return scroll(l); }
    l.addView(ui.note(none.isEmpty() ? "Every app on this phone has an icon." : "These apps have no icon yet. Request them below."));
    if (!none.isEmpty()) {
      LinearLayout card = ui.card();
      card.setPadding(ui.dp(8), ui.dp(8), ui.dp(8), ui.dp(8));
      for (Apps.App a : none) {
        LinearLayout r = ui.row();
        r.setMinimumHeight(ui.dp(64)); r.setPadding(ui.dp(8), ui.dp(6), 0, ui.dp(6)); r.setBackground(ui.press(ui.round(0, 16), 16));
        r.addView(ui.image(logos.get(a.component), 46));
        LinearLayout names = ui.column();
        names.addView(ui.text(a.label, 16, ui.ink, false));
        names.addView(ui.text("No icon yet" + (store.shared.contains(a.component) ? " · sent before" : ""), 13, ui.faint, false));
        r.addView(names, ui.share(14));
        CheckBox box = new CheckBox(this);
        box.setChecked(!skipped.contains(a.component) && !store.shared.contains(a.component));
        if (!box.isChecked()) skipped.add(a.component);
        box.setMinWidth(ui.dp(48)); box.setMinHeight(ui.dp(48)); box.setContentDescription("Include " + a.label + " in the request");
        box.setButtonTintList(android.content.res.ColorStateList.valueOf(ui.night ? 0xFFC9BDFB : ui.accent));
        box.setOnCheckedChangeListener((v, on) -> { if (on) { skipped.remove(a.component); if (store.shared.remove(a.component)) store.save(); } else skipped.add(a.component); });
        r.addView(box);
        ui.tap(r, box::toggle);
        card.addView(r);
      }
      l.addView(card, ui.wide(14));
    }
    LinearLayout better = ui.card();
    better.addView(ui.title("Icons to redraw"));
    better.addView(ui.note(store.redraw.isEmpty() ? "Most icons are made automatically. Pick the ones that should be drawn for Sorbet." : "Icons stay on this list until they've been redrawn."), ui.wide(4));
    int shown = 0;
    for (String k : store.redraw) {
      if (++shown > 8) { better.addView(ui.note("And " + (store.redraw.size() - 8) + " more"), ui.wide(8)); break; }
      LinearLayout r = ui.row();
      r.setMinimumHeight(ui.dp(56));
      r.addView(ui.image(new IconDrawable(cat.styled(store, k)), 40));
      r.addView(ui.text(cat.name(k), 16, ui.ink, false), ui.share(14));
      TextView x = ui.text("Remove", 14, ui.night ? 0xFFC9BDFB : 0xFF5F49B8, true);
      x.setGravity(Gravity.CENTER); x.setMinHeight(ui.dp(48)); x.setPadding(ui.dp(10), 0, 0, 0); x.setContentDescription("Remove " + cat.name(k));
      ui.tap(x, () -> { store.redraw(k, false); show(); });
      r.addView(x);
      better.addView(r);
    }
    better.addView(ui.button(store.redraw.isEmpty() ? "Pick icons" : "Pick more icons", false, () -> pick(true)), ui.wide(12));
    if (store.redraw.size() > 1) better.addView(ui.button("Clear list", false, () -> { store.redraw.clear(); store.save(); show(); }), ui.wide(8));
    l.addView(better, ui.wide(18));
    if (!store.notes.isEmpty()) {
      LinearLayout mine = ui.card();
      mine.addView(ui.title("Your notes"));
      for (Map.Entry<String, String> e : new ArrayList<>(store.notes.entrySet())) {
        String k = e.getKey();
        if (!cat.has(k)) continue;
        LinearLayout r = ui.row();
        r.setMinimumHeight(ui.dp(60));
        r.addView(ui.image(new IconDrawable(cat.styled(store, k)), 40));
        LinearLayout words = ui.column();
        words.addView(ui.text(cat.name(k), 16, ui.ink, false)); words.addView(ui.text(e.getValue(), 13, ui.faint, false));
        ui.tap(words, () -> edit(k));
        r.addView(words, ui.share(14));
        TextView x = ui.text("Remove", 14, ui.night ? 0xFFC9BDFB : 0xFF5F49B8, true);
        x.setGravity(Gravity.CENTER); x.setMinHeight(ui.dp(48)); x.setPadding(ui.dp(10), 0, 0, 0); x.setContentDescription("Remove the note on " + cat.name(k));
        ui.tap(x, () -> { store.notes.remove(k); store.save(); show(); });
        r.addView(x);
        mine.addView(r, ui.wide(4));
      }
      if (store.notes.size() > 1) mine.addView(ui.button("Clear all notes", false, () -> { store.clearNotes(); show(); }), ui.wide(12));
      l.addView(mine, ui.wide(18));
    }
    LinearLayout send = ui.card();
    send.addView(ui.title("Send a request"));
    int notes = store.notes.size();
    send.addView(ui.note("Includes " + (store.redraw.isEmpty() ? "the ticked apps" : none.isEmpty() ? "the icons to redraw" : "the ticked apps and the icons to redraw") + (notes > 0 ? ", plus " + notes + (notes == 1 ? " note" : " notes") : "") + "."), ui.wide(4));
    send.addView(ui.button("Post on GitHub", true, this::post), ui.wide(12));
    send.addView(ui.note("Opens GitHub with the request filled in, ready to post. Requests are public and need a GitHub account."), ui.wide(8));
    if (android.os.Build.VERSION.SDK_INT >= 29) {
      send.addView(ui.button("Save picture", false, () -> {
        if (noPicture()) return;
        try { toast(Request.save(this, apps, picked()) > 1 ? "Pictures saved in your gallery" : "Picture saved in your gallery"); }
        catch (Exception e) { toast("The picture couldn't be saved"); }
      }), ui.wide(12));
      send.addView(ui.note("Optional. Shows the original logos, to attach to the request on GitHub."), ui.wide(8));
    }
    int old = store.oldNotes().size();
    if (notes > 0) send.addView(ui.note("Notes are cleared after posting."), ui.wide(8));
    else if (old > 0) send.addView(ui.button(old == 1 ? "Restore 1 note" : "Restore " + old + " notes", false, () -> { store.restoreNotes(); show(); }), ui.wide(12));
    l.addView(send, ui.wide(18));
    if (!otherNames.isEmpty()) {
      LinearLayout fix = ui.card();
      Set<String> keys = new TreeSet<>();
      for (String k : otherNames.values()) keys.add(cat.name(k));
      fix.addView(ui.title("Apps that may show their old icon"));
      fix.addView(ui.note(String.join(", ", keys) + " can also open under a name the pack doesn't know yet. The request includes it."), ui.wide(4));
      l.addView(fix, ui.wide(18));
    }
    return scroll(l);
  }

  private List<Apps.App> picked() { List<Apps.App> p = new ArrayList<>(); for (Apps.App a : missing()) if (!skipped.contains(a.component)) p.add(a); return p; }

  private boolean nothing() {
    if (!picked().isEmpty() || !store.redraw.isEmpty() || !store.notes.isEmpty() || !otherNames.isEmpty()) return false;
    toast("Tick an app or pick an icon first");
    return true;
  }

  /** The request is on its way, so its notes are done. */
  private void sent() { store.clearNotes(); show(); }

  private boolean noPicture() {
    if (!picked().isEmpty() || !store.redraw.isEmpty() || !store.notes.isEmpty()) return false;
    toast("Tick an app or pick an icon first");
    return true;
  }

  private void copy(String s) { getSystemService(ClipboardManager.class).setPrimaryClip(ClipData.newPlainText("Sorbet Icons", s)); toast("Copied"); }

  private List<String> posting; // the apps in the request that's open on GitHub

  private void post() {
    if (nothing()) return;
    List<Apps.App> p = picked();
    android.net.Uri u = Request.issue(this, apps, p, otherNames, true);
    boolean cut = u.toString().length() > Request.LONGEST;
    if (cut) { u = Request.issue(this, apps, p, otherNames, false); getSystemService(ClipboardManager.class).setPrimaryClip(ClipData.newPlainText("Sorbet Icons request", Request.text(this, apps, p, otherNames))); }
    List<String> ids = new ArrayList<>();
    for (Apps.App a : p) ids.add(a.component);
    try { startActivity(new Intent(Intent.ACTION_VIEW, u)); posting = ids; if (cut) toast("The request is long. Paste it on GitHub."); }
    catch (android.content.ActivityNotFoundException e) { toast("No browser found"); }
  }

  /** Back from GitHub: only the person knows if it was posted. */
  private void posted() {
    List<String> ids = posting;
    posting = null;
    if (ids == null) return;
    ui.dialog().setTitle("Did you post the request?").setMessage("Yes marks the apps as sent and clears your notes.")
      .setPositiveButton("Yes", (d, w) -> { store.shared.addAll(ids); store.save(); skipped.addAll(ids); sent(); }).setNegativeButton("No", null).show();
  }

  // ---- Style

  private View style() {
    LinearLayout l = page("Style");
    LinearLayout card = ui.card();
    List<String> sample = new ArrayList<>();
    for (String k : new String[] {"berichtenbox", "whatsapp", "gmail", "spotify", "calendar", "instagram", "youtube", "settings"}) if (cat.icons.containsKey(k)) sample.add(k);
    LinearLayout[] rows = {ui.row(), ui.row()};
    for (int i = 0; i < sample.size(); i++) {
      FrameLayout f = new FrameLayout(this);
      ImageView v = new ImageView(this); v.setImageDrawable(new IconDrawable(cat.styled(store, sample.get(i))));
      f.addView(v, new FrameLayout.LayoutParams(ui.dp(58), ui.dp(58), Gravity.CENTER));
      rows[i / 4].addView(f, new LinearLayout.LayoutParams(0, ui.dp(72), 1));
    }
    card.addView(rows[0]); card.addView(rows[1]);
    l.addView(card, ui.wide(14));

    LinearLayout set = ui.card();
    set.addView(ui.title("Theme"));
    set.addView(ui.choices(new String[] {"Sorbet", "Soft gradient"}, store.gradient ? 1 : 0, i -> { store.gradient = i == 1; store.save(); show(); }), ui.wide(8));
    if (!store.gradient) set.addView(ui.note("Flat colours. Choose Sorbet Icons in the launcher's icon settings."), ui.wide(12));
    else {
      boolean there = MyPack.installed(this);
      set.addView(ui.note("Soft gradient is a separate icon pack called Sorbet Gradient. It's made on this phone, without a download."), ui.wide(12));
      if (busy) set.addView(ui.note("Making Sorbet Gradient…"), ui.wide(12));
      else if (!there) set.addView(ui.button("Install Sorbet Gradient", true, this::update), ui.wide(12));
      else if (MyPack.waiting(this)) { set.addView(ui.note("Sorbet Gradient is older than this app."), ui.wide(12)); set.addView(ui.button("Update Sorbet Gradient", true, this::update), ui.wide(12)); }
      else set.addView(ui.note("✓ Installed. Choose Sorbet Gradient in the launcher's icon settings. After an app update, it has to be updated here too."), ui.wide(12));
    }
    l.addView(set, ui.wide(14));

    LinearLayout up = ui.card();
    up.addView(ui.title("Updates"));
    up.addView(ui.note("Version " + Request.version(this) + ". Updates come from GitHub. Nothing about you or your apps is sent."), ui.wide(4));
    CheckBox auto = new CheckBox(this);
    auto.setText("Check when the app opens"); auto.setTextSize(15); auto.setTextColor(ui.ink); auto.setMinHeight(ui.dp(48)); auto.setChecked(store.autoUpdate());
    auto.setButtonTintList(android.content.res.ColorStateList.valueOf(ui.night ? 0xFFC9BDFB : ui.accent));
    auto.setOnCheckedChangeListener((v, on) -> store.autoUpdate(on));
    up.addView(auto, ui.wide(8));
    LinearLayout two = ui.row();
    two.addView(ui.button("Check now", false, () -> lookForUpdate(true)), ui.share(0));
    two.addView(ui.button("Changelog", false, () -> startActivity(new Intent(this, ChangelogActivity.class))), ui.share(10));
    up.addView(two, ui.wide(8));
    l.addView(up, ui.wide(18));
    l.addView(ui.button("Credits and licences", false, () -> {
      String t = "";
      try (java.io.InputStream in = getAssets().open("credits.txt")) { t = new String(PackBuilder.read(in), java.nio.charset.StandardCharsets.UTF_8); } catch (java.io.IOException e) { /* always there */ }
      ui.dialog().setTitle("Credits and licences").setMessage(t).setPositiveButton("Close", null).show();
    }), ui.wide(14));
    return scroll(l);
  }

  // ---- Building and installing

  private void update() {
    if (busy) return;
    if (!getPackageManager().canRequestPackageInstalls()) {
      allow("Allow installing", "Turn on the switch in Android's settings, then come back and try again. This is only needed once.");
      return;
    }
    busy = true; show(); news();
    new Thread(() -> {
      String error = null;
      try { MyPack.install(getApplicationContext()); } catch (Exception e) { android.util.Log.e("Sorbet", "build", e); error = String.valueOf(e.getMessage()); }
      String x = error;
      runOnUiThread(() -> { busy = false; if (!isDestroyed()) { show(); news(); } if (x != null) failed(x); });
    }).start();
  }

  private void installResult(boolean update, int status, String message) {
    if (update) { // when it works, Android closes the app instead
      percent = -1; news();
      if (!isFinishing() && status != PackageInstaller.STATUS_SUCCESS && status != PackageInstaller.STATUS_FAILURE_ABORTED) notUpdated(message);
      return;
    }
    busy = false;
    if (isFinishing()) return;
    show(); news();
    if (status == PackageInstaller.STATUS_SUCCESS) {
      ui.dialog().setTitle("Sorbet Gradient is ready").setMessage("Choose Sorbet Gradient in the launcher's icon settings. If it's already chosen and the icons look old, switch to another pack and back.").setPositiveButton("OK", null).show();
    } else if (status == PackageInstaller.STATUS_FAILURE_CONFLICT || status == PackageInstaller.STATUS_FAILURE_INCOMPATIBLE) {
      ui.dialog().setTitle("Remove the old version first").setMessage("This Sorbet Gradient was made by an earlier install of the app, so Android won't replace it. Remove it, then try again.")
          .setPositiveButton("Remove", (d, w) -> startActivity(new Intent(Intent.ACTION_DELETE, Uri.parse("package:" + MyPack.PACKAGE)))).setNegativeButton("Cancel", null).show();
    } else if (status != PackageInstaller.STATUS_FAILURE_ABORTED) failed(message);
  }

  private void failed(String why) { ui.dialog().setTitle("Sorbet Gradient wasn't installed").setMessage("Nothing was changed.\n\nDetails: " + why).setPositiveButton("OK", null).setNeutralButton("Copy details", (d, w) -> copy("Sorbet " + Request.version(this) + ": " + why)).show(); }

  // ---- Small parts

  private LinearLayout page(String title) {
    LinearLayout l = ui.column();
    l.setPadding(ui.dp(20), ui.dp(18), ui.dp(20), ui.dp(24));
    TextView h = ui.text(title, 28, ui.ink, true); Ui.heading(h);
    l.addView(h);
    return l;
  }
  private View scroll(View v) { ScrollView s = new ScrollView(this); s.addView(v); int y = scroll; s.post(() -> s.scrollTo(0, y)); return s; }
  private EditText field(String hint, String value, boolean mail) { return field(this, ui, hint, value, mail ? InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_VARIATION_EMAIL_ADDRESS : InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS); }
  static EditText field(Activity a, Ui ui, String hint, String value, int type) {
    EditText e = new EditText(a);
    e.setHint(hint); e.setText(value); e.setInputType(type); e.setTextSize(16); e.setTextColor(ui.ink); e.setHintTextColor(ui.faint);
    e.setMinHeight(ui.dp(48)); e.setPadding(ui.dp(16), ui.dp(10), ui.dp(16), ui.dp(10)); e.setSaveEnabled(false);
    android.graphics.drawable.GradientDrawable g = ui.round(ui.card, 16); g.setStroke(ui.dp(1), ui.line); e.setBackground(g);
    return e;
  }
  static TextWatcher watch(java.util.function.Consumer<String> go) {
    return new TextWatcher() {
      @Override public void beforeTextChanged(CharSequence s, int a, int b, int c) {}
      @Override public void onTextChanged(CharSequence s, int a, int b, int c) {}
      @Override public void afterTextChanged(Editable s) { go.accept(s.toString()); }
    };
  }
  private void toast(String s) { Toast.makeText(this, s, Toast.LENGTH_SHORT).show(); }
}
