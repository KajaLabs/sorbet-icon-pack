package com.sorbet.iconpack;

import java.util.ArrayList;
import java.util.List;

/** One drawing: flat shapes on a 108x108 canvas, of which a launcher shows about the middle 72. */
final class Icon {
  static final class Shape {
    final String path; final int color; final float stroke; // stroke 0 = filled
    final int[] fade; // colours of a gradient from the top left to the bottom right of the icon, or null
    Shape(String path, int color, float stroke) { this(path, color, stroke, null); }
    Shape(String path, int color, float stroke, int[] fade) { this.path = path; this.color = color; this.stroke = stroke; this.fade = fade; }
  }

  String key, name;
  final List<Shape> back = new ArrayList<>(), front = new ArrayList<>();
  final List<String> apps = new ArrayList<>();
  /** Where every gradient starts and ends: x, y, x, y. */
  static final float[] FADE = {26, 18, 82, 90};
  /** The brand's own gradient, or null. Used for the background when soft gradients are on. */
  int[] fade;

  int tile() { return back.get(0).color; }
}
