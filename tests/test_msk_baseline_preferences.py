"""Fork defaults: keep upstream recording and preview safety mechanisms."""
import unittest

from msr.config import Config
from msr.bottom_bar import BottomBar
from msr.preview_strip import PreviewStrip
from msr.yt_live_start import effective_limit_minutes


class ForkPreferencesTests(unittest.TestCase):
    def test_new_configs_use_thirty_second_polling(self):
        self.assertEqual(float(Config.DEFAULT_CONFIG["Timeouts"]["poll_interval_minutes"]), 0.5)
        self.assertEqual(BottomBar.POLL_PRESETS["30 sec"], 0.5)

    def test_dvr_has_no_age_cutoff_by_default(self):
        self.assertEqual(float(Config.DEFAULT_CONFIG["YouTube"]["live_from_start_max_minutes"]), 0.0)
        self.assertEqual(effective_limit_minutes(0, 0.5, 20), 0.0)

    def test_preview_target_interval(self):
        self.assertEqual(PreviewStrip.PREVIEW_MS, 1000)
