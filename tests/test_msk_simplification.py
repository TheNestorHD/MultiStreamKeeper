"""MSK preview cadence, palette and retired feature entry points."""
import configparser
import unittest
from unittest.mock import Mock
from msr.config import Config
from msr.preview_strip import preview_interval_ms
from msr.channel_panel import ADD_PLATFORMS, channel_display
from msr.control import ControlError, roster_add, validate_setting
from msr import themes
from msr.poller import PollCoordinator


class MskSimplificationTests(unittest.TestCase):
    def test_preview_default_and_choices(self):
        config = configparser.ConfigParser()
        config.read_dict(Config.DEFAULT_CONFIG)
        self.assertEqual(preview_interval_ms(config), 1000)
        for seconds in (0, 1, 2, 5, 10):
            config.set("GUI", "preview_interval_seconds", str(seconds))
            self.assertEqual(preview_interval_ms(config), seconds * 1000)
            self.assertEqual(validate_setting("GUI", "preview_interval_seconds", seconds), str(seconds))
        config.set("GUI", "preview_interval_seconds", "invalid")
        self.assertEqual(preview_interval_ms(config), 1000)

    def test_retired_platform_is_not_addable_but_archive_labels_survive(self):
        self.assertNotIn("fishtank", ADD_PLATFORMS)
        self.assertEqual(channel_display("fishtank:counter"), ("counter", "Fishtank"))
        with self.assertRaises(ControlError):
            roster_add([], "counter", "fishtank")

    def test_poll_coordinator_refuses_legacy_fishtank_entry(self):
        config = configparser.ConfigParser()
        config.read_dict(Config.DEFAULT_CONFIG)
        coordinator = PollCoordinator(config, {}, Mock(), Mock())
        self.assertFalse(coordinator.add_channel("fishtank:counter"))
        self.assertFalse(coordinator.has_idle_channel("fishtank:counter"))

    def test_twitch_does_not_use_push_floor(self):
        config = configparser.ConfigParser()
        config.read_dict(Config.DEFAULT_CONFIG)
        coordinator = PollCoordinator(config, {"twitch_push:twitch:alice": True}, Mock(), Mock())
        slot = Mock(platform="twitch", key="twitch:alice")
        self.assertFalse(coordinator._push_active(slot))

    def test_fluent_dark_contrast(self):
        theme = themes.find("Fluent Dark")
        self.assertIsNotNone(theme)
        self.assertTrue(theme.dark)
        text, graphic = themes.audit(theme)
        self.assertGreaterEqual(text, 4.5)
        self.assertGreaterEqual(graphic, 3.0)
