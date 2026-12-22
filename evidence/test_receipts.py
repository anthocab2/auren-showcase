"""Independent checks on illustrative observations for a one-item reservation."""

import unittest


def valid_receipts(requests, flags):
    """The first requester must hold the only receipt in these two-ID cases."""
    return tuple(flags) == tuple(i == requests[0] for i in (0, 1))


class ReceiptChecks(unittest.TestCase):
    def test_each_customer_can_be_first(self):
        for requests, flags in (
            ([0, 0, 1], [True, False]),
            ([1, 1, 0], [False, True]),
        ):
            with self.subTest(requests=requests):
                self.assertTrue(valid_receipts(requests, flags))

    def test_same_output_can_hide_wrong_owner(self):
        # Synthetic observations use (printed values, receipt flags).
        expected = ((True, True, False, 0), (False, True))
        faulty = ((True, True, False, 0), (True, False))
        self.assertEqual(expected[0], faulty[0])
        self.assertFalse(valid_receipts([1, 1, 0], faulty[1]))

    def test_missing_and_duplicate_receipts_are_invalid(self):
        for flags in ([False, False], [True, True]):
            with self.subTest(flags=flags):
                self.assertFalse(valid_receipts([0, 0, 1], flags))


if __name__ == "__main__":
    unittest.main()
