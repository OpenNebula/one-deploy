import unittest

from ansible_collections.opennebula.deploy.plugins.module_utils import main


class TestRanges(unittest.TestCase):
    def test_explode_ranges_includes_both_endpoints(self):
        self.assertEqual(main.explode_ranges("2-4,8,10-11"), "2,3,4,8,10,11")

    def test_explode_ranges_can_return_a_list(self):
        self.assertEqual(main.explode_ranges("4-5 9", split=True), ["4", "5", "9"])

    def test_explode_ranges_handles_empty_input(self):
        self.assertEqual(main.explode_ranges(""), "")
        self.assertEqual(main.explode_ranges("", split=True), [])

    def test_implode_ranges_combines_consecutive_indices(self):
        self.assertEqual(main.implode_ranges("2,3,4,8,10,11"), "2-4,8,10-11")

    def test_implode_ranges_accepts_a_list_of_strings(self):
        self.assertEqual(
            main.implode_ranges(["2", "3", "8"], split=True),
            ["2-3", "8"],
        )

    def test_implode_ranges_handles_empty_input(self):
        self.assertEqual(main.implode_ranges(""), "")
        self.assertEqual(main.implode_ranges([], split=True), [])


class TestBitmasks(unittest.TestCase):
    def test_explode_bitmask_numbers_bits_from_the_least_significant_bit(self):
        for mask in ("0x13", "0b1_0011", "19"):
            with self.subTest(mask=mask):
                self.assertEqual(main.explode_bitmask(mask), "0,1,4")
        self.assertEqual(main.explode_bitmask("0x13", split=True), ["0", "1", "4"])

    def test_explode_bitmask_zero_has_no_set_bits(self):
        self.assertEqual(main.explode_bitmask("0"), "")
        self.assertEqual(main.explode_bitmask("0", split=True), [])

    def test_implode_bitmask_accepts_unordered_ranges_and_deduplicates(self):
        self.assertEqual(main.implode_bitmask("4,0-1,1"), "0x13")

    def test_implode_bitmask_formats_supported_bases(self):
        for base, expected in ((2, "0b10011"), (8, "0o23"), (10, "19"), (16, "0x13")):
            with self.subTest(base=base):
                self.assertEqual(main.implode_bitmask([0, 1, 4], base=base), expected)

    def test_implode_bitmask_empty_input_produces_zero(self):
        self.assertEqual(main.implode_bitmask(""), "0x0")


class TestAddresses(unittest.TestCase):
    def test_ipv4_mac_encodes_octets_in_hex(self):
        self.assertEqual(main.ipv4_mac("192.0.2.255"), "02:01:c0:00:02:ff")

    def test_ipv4_mac_uses_the_supplied_format(self):
        self.assertEqual(
            main.ipv4_mac("192.0.2.255", fmt="02:ab:%02X:%02X:%02X:%02X"),
            "02:ab:C0:00:02:FF",
        )

    def test_ipv4_mac_rejects_invalid_octets(self):
        with self.assertRaises(ValueError):
            main.ipv4_mac("192.0.2.256")

    def test_match_address_supports_a_whole_string_glob(self):
        self.assertTrue(main.match_address("node-07", "node-??"))
        self.assertFalse(main.match_address("node-007", "node-??"))

    def test_match_address_globs_each_segment(self):
        pattern = "0000:0*:00.[01]"
        self.assertTrue(main.match_address("0000:0a:00.1", pattern, sep=r"[:.]"))
        self.assertFalse(main.match_address("0000:0a:00.2", pattern, sep=r"[:.]"))

    def test_match_address_requires_matching_separators(self):
        self.assertFalse(main.match_address("0000:0a:00.1", "*.*:*:*", sep=r"[:.]"))


class TestConfigConversions(unittest.TestCase):
    def test_to_actions_preserves_falsey_values_and_handles_drops(self):
        self.assertEqual(
            main.to_actions({"V/COUNT": 0, "V/FLAG": False, "V/OLD": None, "LEGACY": None}),
            [
                {"put": {"path": ["V", "COUNT"], "value": 0}},
                {"put": {"path": ["V", "FLAG"], "value": False}},
                {"drop": {"path": ["V", "OLD"]}},
                {"drop": {"path": ["LEGACY"]}},
                {"drop": {"path": ["LEGACY", "*"]}},
            ],
        )

    def test_to_actions_empty_config_returns_no_actions(self):
        self.assertEqual(main.to_actions({}), [])

    def test_to_one_sorts_keys_escapes_quotes_and_skips_none(self):
        config = {"Z": None, "NAME": 'say "hi"', "COUNT": 0}
        self.assertEqual(main.to_one(config), 'COUNT="0"\nNAME="say \\"hi\\""')

    def test_to_one_renders_a_vector_and_repeated_vectors(self):
        config = {
            "CPU": {"MODEL": "host", "CORES": 2, "OMIT": None},
            "DISK": [{"IMAGE": "primary"}, {"IMAGE": "backup"}],
        }
        self.assertEqual(
            main.to_one(config),
            'CPU=[CORES="2",MODEL="host"]\n'
            'DISK=[IMAGE="primary"]\n'
            'DISK=[IMAGE="backup"]',
        )

    def test_to_one_empty_template_returns_an_empty_string(self):
        self.assertEqual(main.to_one({}), "")
