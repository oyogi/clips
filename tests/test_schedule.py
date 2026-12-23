"""Check the plan before submitting any jobs, without a network or account."""

import unittest
from types import SimpleNamespace
from unittest.mock import patch

from clipper.models import ClipsError
from clipper.publishing.automatic import Automatic
from clipper.publishing.workflow import posting_interval, posting_times


class ScheduleTests(unittest.TestCase):
    def test_short_intervals_after_now(self) -> None:
        for hours in (0.01, 0.1):
            with self.subTest(hours=hours), self.assertRaisesRegex(ClipsError, "10 minutes"):
                posting_times(0, hours, 2)

    def test_now_without_a_future_clip(self) -> None:
        self.assertEqual(posting_times(0, 0, 3), [0, 0, 0])
        self.assertEqual(posting_times(0, 0.01, 1), [0])

    def test_first_scheduled_clip_ten_minutes_ahead(self) -> None:
        with patch("clipper.publishing.workflow.time.time", return_value=1800000000):
            self.assertEqual(posting_times(0, 1 / 6, 2), [0, 1800000600])

    def test_short_interval_allowed_if_both_are_in_the_future(self) -> None:
        self.assertEqual(posting_times(2100000000, 0.01, 2), [2100000000, 2100000036])

    def test_prompt_retries_without_changing_a_short_interval_to_zero(self) -> None:
        with (
            patch("clipper.publishing.workflow.FloatPrompt.ask", side_effect=[0.01, 0.5]),
            patch("clipper.publishing.workflow.console.print"),
        ):
            self.assertEqual(posting_interval(start_now=True), 0.5)

    def test_saved_schedule_explains_how_to_fix_the_interval(self) -> None:
        with patch("clipper.publishing.automatic.account", return_value=SimpleNamespace(id="test")):
            with self.assertRaisesRegex(ClipsError, "auto-setup"):
                Automatic("test", 0, 0.01).validate()
            Automatic("test", 10, 0.01).validate()

    def test_invalid_intervals(self) -> None:
        for hours in (-1, float("nan"), float("inf")):
            with self.subTest(hours=hours), self.assertRaises(ClipsError):
                posting_times(0, hours, 2)
