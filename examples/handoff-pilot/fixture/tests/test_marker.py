import unittest

print('PILOT_TEST_IMPORTED')


class TestMarker(unittest.TestCase):
    def test_fixture_is_imported_only_for_matching_versions(self):
        self.assertTrue(True)
