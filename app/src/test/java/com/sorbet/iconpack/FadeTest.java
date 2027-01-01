package com.sorbet.iconpack;

import org.junit.Test;
import org.junit.runner.RunWith;
import org.robolectric.RobolectricTestRunner;

/** Apart from PackTest so both can run at the same time. */
@RunWith(RobolectricTestRunner.class)
public class FadeTest {
  @Test public void noLogoDisappears() throws Exception { PackTest.noLogoDisappears(); }
}
