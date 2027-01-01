package com.sorbet.iconpack;

import static org.junit.Assert.*;

import android.app.Application;
import android.content.Intent;
import android.view.View;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.robolectric.Robolectric;
import org.robolectric.RobolectricTestRunner;
import org.robolectric.Shadows;
import org.robolectric.android.controller.ActivityController;
import org.robolectric.annotation.Config;

@RunWith(RobolectricTestRunner.class)
public class ScreenTest {
  /** Types in the search field and gives the names it finds. */
  private static String search(MainActivity a, String text) {
    java.util.ArrayDeque<View> todo = new java.util.ArrayDeque<>(); todo.add(a.findViewById(android.R.id.content));
    while (!todo.isEmpty()) {
      View v = todo.poll();
      if (v instanceof android.widget.EditText) { ((android.widget.EditText) v).setText(text); break; }
      if (v instanceof android.view.ViewGroup) for (int i = 0; i < ((android.view.ViewGroup) v).getChildCount(); i++) todo.add(((android.view.ViewGroup) v).getChildAt(i));
    }
    java.util.StringJoiner out = new java.util.StringJoiner(",");
    android.widget.GridView g = a.findViewById(android.R.id.list);
    for (Ui.Cell x : ((Ui.Cells) g.getAdapter()).items) out.add(Catalog.get(a).name(x.key));
    return out.toString();
  }
  private static boolean tap(View v, String text) {
    if (v instanceof android.widget.TextView && text.contentEquals(((android.widget.TextView) v).getText())) return v.performClick();
    if (v instanceof android.view.ViewGroup) for (int i = 0; i < ((android.view.ViewGroup) v).getChildCount(); i++) if (tap(((android.view.ViewGroup) v).getChildAt(i), text)) return true;
    return false;
  }
  private static boolean says(View v, String text) { java.util.ArrayList<View> f = new java.util.ArrayList<>(); v.findViewsWithText(f, text, View.FIND_VIEWS_WITH_TEXT); return !f.isEmpty(); }
  private void all(String tag) throws Exception {
    Application c = T.phone(); Store s = Store.get(c);
    s.opened(BuildConfig.VERSION_CODE); s.notes.put("steam", "bolder"); s.save();
    s.autoUpdate(false); // no internet in tests
    ActivityController<MainActivity> m = Robolectric.buildActivity(MainActivity.class).setup();
    for (int i = 0; i < 50; i++) { Thread.sleep(40); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle(); }
    View root = m.get().findViewById(android.R.id.content);
    for (int t = 0; t < 3; t++) { m.get().open(t); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle(); T.shot(root, tag + "-tab" + t); }
    android.widget.ScrollView st = (android.widget.ScrollView) ((android.view.ViewGroup) ((android.view.ViewGroup) ((android.view.ViewGroup) root).getChildAt(0)).getChildAt(1)).getChildAt(0);
    st.scrollTo(0, 5000); T.shot(root, tag + "-style-end");
    // Search stays inside the chosen tab. The pretend phone has Steam but not Steam Link, and only Steam has a note.
    m.get().open(0); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle();
    java.util.ArrayList<View> field = new java.util.ArrayList<>();
    assertEquals("Steam", search(m.get(), "steam")); assertEquals("", search(m.get(), "duck"));
    Shadows.shadowOf(android.os.Looper.getMainLooper()).idle(); T.shot(root, tag + "-search");
    root.findViewsWithText(field, "No icons here for", View.FIND_VIEWS_WITH_TEXT); assertEquals(1, field.size());
    search(m.get(), "steam link"); field.clear(); root.findViewsWithText(field, "Look under Other apps.", View.FIND_VIEWS_WITH_TEXT); assertEquals(1, field.size());
    assertTrue(tap(root, "Notes (1)")); assertEquals("Steam", search(m.get(), "steam")); assertEquals("", search(m.get(), "reddit"));
    search(m.get(), ""); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle(); T.shot(root, tag + "-changed"); assertTrue(tap(root, "Close")); s.notes.clear(); s.save();
    // Other apps leaves out the apps on the phone; Automatic has the whole library and none of the drawn icons.
    assertTrue(tap(root, "Other apps"));
    java.util.Set<String> phone = new java.util.HashSet<>(); for (Apps.App x : Apps.scan(c)) phone.add(x.pkg());
    for (Ui.Cell x : ((Ui.Cells) ((android.widget.GridView) m.get().findViewById(android.R.id.list)).getAdapter()).items) for (String n : Catalog.get(c).icons.get(x.key).apps) assertFalse(n, phone.contains(n.split("/")[0]));
    assertEquals("Steam Link", search(m.get(), "steam")); assertEquals("", search(m.get(), "airbnb"));
    search(m.get(), ""); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle(); T.shot(root, tag + "-drawn");
    assertTrue(tap(root, "Automatic")); assertEquals("", search(m.get(), "steam link")); assertTrue(search(m.get(), "airbnb").contains("Airbnb"));
    search(m.get(), ""); assertEquals(Catalog.get(c).simple(), ((android.widget.GridView) m.get().findViewById(android.R.id.list)).getAdapter().getCount());
    Shadows.shadowOf(android.os.Looper.getMainLooper()).idle(); T.shot(root, tag + "-automatic"); assertTrue(tap(root, "My apps"));
    m.get().pick(true); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle();
    android.widget.GridView g = m.get().findViewById(android.R.id.list);
    assertEquals(2, g.getAdapter().getCount()); // Airbnb and Strava: only simple icons, only for apps on the phone
    g.performItemClick(null, 1, 1); assertEquals(1, s.redraw.size());
    Shadows.shadowOf(android.os.Looper.getMainLooper()).idle(); T.shot(root, tag + "-pick");
    m.get().onBackPressed(); assertFalse(m.get().picking); assertFalse(m.get().isFinishing());
    m.get().open(1); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle(); T.shot(root, tag + "-requests"); m.get().open(2);
    s.notes.put("reddit", "mouth looks odd"); s.save(); m.get().open(1); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle();
    s.notes.put("youtube", "The triangle is too big and this is a longer note that needs more than one line"); s.save(); m.get().open(1);
    Shadows.shadowOf(android.os.Looper.getMainLooper()).idle();
    android.widget.ScrollView rq = (android.widget.ScrollView) ((android.view.ViewGroup) ((android.view.ViewGroup) ((android.view.ViewGroup) root).getChildAt(0)).getChildAt(1)).getChildAt(0);
    rq.scrollTo(0, 1250); T.shot(root, tag + "-notes");
    assertTrue(tap(root, "Clear all notes")); assertTrue(s.notes.isEmpty()); assertTrue(tap(root, "Restore 2 notes")); assertEquals(2, s.notes.size());
    s.notes.remove("youtube"); s.save(); m.get().open(1);
    s.notes.clear(); s.notes.put("reddit", "mouth looks odd"); s.save(); m.get().open(1);
    // A request opens as a filled-in issue. The note goes only once the person says it was posted.
    for (boolean yes : new boolean[] {false, true}) {
      m.get().open(1); assertTrue(tap(root, "Post on GitHub"));
      android.net.Uri u = Shadows.shadowOf(m.get()).getNextStartedActivity().getData();
      assertTrue(u.toString(), u.toString().startsWith("https://github.com/KajaLabs/sorbet-icon-pack/issues/new?title=Icon%20request"));
      assertTrue(u.getQueryParameter("body").contains("org.example.garden/org.example.garden.Main")); assertTrue(u.getQueryParameter("body").contains("mouth looks odd"));
      m.pause().stop().start().resume(); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle();
      android.app.AlertDialog d = (android.app.AlertDialog) org.robolectric.shadows.ShadowDialog.getLatestDialog(); assertTrue(d.isShowing());
      d.getButton(yes ? -1 : -2).performClick(); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle();
      assertEquals(yes, s.notes.isEmpty()); assertEquals(yes, s.shared.contains("org.example.garden/org.example.garden.Main"));
    }
    android.widget.ScrollView end = (android.widget.ScrollView) ((android.view.ViewGroup) ((android.view.ViewGroup) ((android.view.ViewGroup) root).getChildAt(0)).getChildAt(1)).getChildAt(0);
    end.scrollTo(0, 900); T.shot(root, tag + "-post"); s.shared.clear(); s.save();
    m.get().open(2);
    for (String x : new String[] {"airbnb", "berichtenbox"}) {
      EditActivity a = Robolectric.buildActivity(EditActivity.class, new Intent().putExtra("icon", x)).setup().get();
      Shadows.shadowOf(android.os.Looper.getMainLooper()).idle();
      assertFalse(a.isFinishing());
      android.widget.ScrollView v = (android.widget.ScrollView) ((android.view.ViewGroup) a.findViewById(android.R.id.content)).getChildAt(0);
      if (x.equals("airbnb")) v.scrollTo(0, 5000);
      T.shot(a.findViewById(android.R.id.content), tag + "-edit-" + (x.equals("airbnb") ? "simple" : "icon"));
    }
    // Soft gradient says it is a version of its own: not there yet, there but old, and up to date.
    m.get().open(2); assertFalse(says(root, "separate icon pack")); assertTrue(tap(root, "Soft gradient")); assertTrue(s.gradient); assertTrue(says(root, "separate icon pack")); assertTrue(says(root, "Install Sorbet Gradient"));
    Shadows.shadowOf(android.os.Looper.getMainLooper()).idle(); T.shot(root, tag + "-fade");
    T.gradient(c); m.get().open(2); assertTrue(says(root, "Update Sorbet Gradient")); assertFalse(says(root, "Install Sorbet Gradient")); T.shot(root, tag + "-fade-old");
    m.pause().stop().start().resume(); m.get().open(0); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle(); assertTrue(says(root, "Sorbet Gradient needs an update")); T.shot(root, tag + "-behind"); m.get().open(2);
    s.pending(MyPack.state(c)); s.installed(); m.get().open(2); assertTrue(says(root, "✓ Installed")); m.pause().stop().start().resume(); assertFalse(says(root, "Sorbet Gradient needs an update")); assertFalse(says(root, "Update Sorbet Gradient")); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle(); T.shot(root, tag + "-fade-there");
    assertTrue(tap(root, "Sorbet")); assertFalse(s.gradient); assertFalse(says(root, "Background")); assertFalse(says(root, "Logo size"));
    m.get().open(2); assertTrue(tap(root, "Changelog"));
    assertEquals(ChangelogActivity.class.getName(), Shadows.shadowOf(m.get()).getNextStartedActivity().getComponent().getClassName());
    ChangelogActivity log = Robolectric.buildActivity(ChangelogActivity.class).setup().get();
    java.util.ArrayList<View> found = new java.util.ArrayList<>();
    log.findViewById(android.R.id.content).findViewsWithText(found, "Version " + BuildConfig.VERSION_NAME + " · yours", View.FIND_VIEWS_WITH_TEXT); assertEquals(1, found.size());
    T.shot(log.findViewById(android.R.id.content), tag + "-changelog");
    m.recreate(); // rotation keeps the tab
    assertEquals(2, m.get().tab);
  }
  @Test @Config(sdk = 26) public void oldAndroid() throws Exception { all("old"); }
  @Test public void light() throws Exception { all("light"); }
  @Test @Config(qualifiers = "w360dp-h740dp-night-xhdpi") public void dark() throws Exception { all("dark"); }
  @Test @Config(qualifiers = "w360dp-h740dp-xhdpi", fontScale = 1.5f) public void bigText() throws Exception { all("big"); }

  /** A note is only a draft until it is added, and going back never loses or sends it unasked. */
  @Test public void noteNeedsConfirming() throws Exception {
    Application c = T.phone(); Store s = Store.get(c); s.autoUpdate(false);
    ActivityController<EditActivity> x = Robolectric.buildActivity(EditActivity.class, new Intent().putExtra("icon", "reddit")).setup();
    View root = x.get().findViewById(android.R.id.content);
    box(root).setText("ears too big"); assertTrue(s.notes.isEmpty());
    T.shot(root, "note-1-typed");
    x.recreate(); root = x.get().findViewById(android.R.id.content); // rotating keeps the draft
    assertEquals("ears too big", box(root).getText().toString()); assertTrue(s.notes.isEmpty());
    x.get().onBackPressed(); assertFalse(x.get().isFinishing());
    android.app.AlertDialog d = (android.app.AlertDialog) org.robolectric.shadows.ShadowDialog.getLatestDialog();
    d.getButton(android.app.AlertDialog.BUTTON_NEUTRAL).performClick(); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle();
    assertFalse(x.get().isFinishing()); assertTrue(s.notes.isEmpty());
    assertTrue(tap(root, "Add to requests")); assertEquals("ears too big", s.notes.get("reddit")); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle(); T.shot(root, "note-2-added");
    box(root).setText("ears a bit big"); assertEquals("ears too big", s.notes.get("reddit")); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle(); T.shot(root, "note-3-edited");
    assertTrue(tap(root, "Save")); assertEquals("ears a bit big", s.notes.get("reddit"));
    assertTrue(tap(root, "Remove from requests")); assertTrue(s.notes.isEmpty()); assertEquals("", box(root).getText().toString());
    x.get().onBackPressed(); assertTrue(x.get().isFinishing()); // nothing typed, nothing to ask
    x = Robolectric.buildActivity(EditActivity.class, new Intent().putExtra("icon", "steam")).setup();
    box(x.get().findViewById(android.R.id.content)).setText("no"); x.get().onBackPressed();
    ((android.app.AlertDialog) org.robolectric.shadows.ShadowDialog.getLatestDialog()).getButton(android.app.AlertDialog.BUTTON_NEGATIVE).performClick(); Shadows.shadowOf(android.os.Looper.getMainLooper()).idle();
    assertTrue(x.get().isFinishing()); assertTrue(s.notes.isEmpty());
  }
  private static android.widget.EditText box(View v) {
    if (v instanceof android.widget.EditText) return (android.widget.EditText) v;
    if (v instanceof android.view.ViewGroup) for (int i = 0; i < ((android.view.ViewGroup) v).getChildCount(); i++) { android.widget.EditText e = box(((android.view.ViewGroup) v).getChildAt(i)); if (e != null) return e; }
    return null;
  }
}
