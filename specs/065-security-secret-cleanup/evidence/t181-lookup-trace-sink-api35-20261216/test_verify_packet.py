import unittest
from verify_packet import parse_event_log

BASE = "12-16 09:49:30.895 3121 3136 I ChimaliT062: "
GOOD = "event=lookup_mapping process_session=synthetic-sink-privacy-probe operation_cookie=840199 lookup_trace_cookie=1 accepted=true"

class EventSchemaTests(unittest.TestCase):
    def test_rejects_unknown_or_sensitive_field(self):
        with self.assertRaisesRegex(ValueError, "unexpected field schema"):
            parse_event_log(BASE + GOOD + " credential_id=synthetic-secret")

    def test_rejects_duplicate_field(self):
        with self.assertRaisesRegex(ValueError, "duplicate event field"):
            parse_event_log(BASE + GOOD + " operation_cookie=7")

    def test_rejects_incomplete_event_set(self):
        with self.assertRaisesRegex(ValueError, "event counts differ"):
            parse_event_log(BASE + GOOD)

if __name__ == "__main__":
    unittest.main()
