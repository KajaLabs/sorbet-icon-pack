package com.sorbet.iconpack;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageInstaller;

/** Hears from Android how the installation went. */
public class InstallReceiver extends BroadcastReceiver {
  /** Set while the main screen is open. status: 0 done, otherwise PackageInstaller's code. */
  interface Listener { void onResult(boolean update, int status, String message); }
  static Listener listener;

  @Override public void onReceive(Context c, Intent i) {
    int status = i.getIntExtra(PackageInstaller.EXTRA_STATUS, PackageInstaller.STATUS_FAILURE);
    if (status == PackageInstaller.STATUS_PENDING_USER_ACTION) {
      Intent ask = i.getParcelableExtra(Intent.EXTRA_INTENT);
      if (ask != null) c.startActivity(ask.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
      return;
    }
    boolean update = "update".equals(i.getAction()); // of this app itself, not of Sorbet Gradient
    if (status == PackageInstaller.STATUS_SUCCESS && !update) Store.get(c).installed();
    if (listener != null) listener.onResult(update, status, i.getStringExtra(PackageInstaller.EXTRA_STATUS_MESSAGE));
  }
}
