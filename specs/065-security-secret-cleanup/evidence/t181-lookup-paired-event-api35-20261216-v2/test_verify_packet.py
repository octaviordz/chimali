from __future__ import annotations

import unittest
from pathlib import Path

from verify_packet import parse_event_log


class LookupLogValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.log = (Path(__file__).parent / "lookup-tag-logcat.txt").read_text(encoding="utf-8-sig")

    def test_accepts_captured_complete_paired_log(self) -> None:
        self.assertEqual(10, len(parse_event_log(self.log)))

    def test_rejects_unexpected_sensitive_field(self) -> None:
        tampered = self.log.replace("accepted=true", "accepted=true password=synthetic", 1)
        with self.assertRaisesRegex(ValueError, "unexpected field schema"):
            parse_event_log(tampered)

    def test_rejects_duplicate_field(self) -> None:
        tampered = self.log.replace("accepted=true", "accepted=true accepted=false", 1)
        with self.assertRaisesRegex(ValueError, "duplicate event field"):
            parse_event_log(tampered)

    def test_rejects_missing_event_category(self) -> None:
        lines = [line for line in self.log.splitlines() if "event=lookup_terminal" not in line]
        with self.assertRaisesRegex(ValueError, "category counts"):
            parse_event_log("\n".join(lines))

    def test_rejects_unpaired_coroutine_cookie(self) -> None:
        lines = self.log.splitlines()
        for index, line in enumerate(lines):
            if "event=coroutine_suspend" in line:
                lines[index] = line.replace("segment_cookie=2", "segment_cookie=999")
                break
        with self.assertRaisesRegex(ValueError, "not paired"):
            parse_event_log("\n".join(lines))


if __name__ == "__main__":
    unittest.main()
