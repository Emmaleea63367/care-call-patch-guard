"""核对各资料源约定的基础引用和编码。"""
import hashlib
import json
import unittest

from peer import ROOT, load_fixture


class SourceContractTest(unittest.TestCase):
    def setUp(self):
        self.events = load_fixture(ROOT / "data" / "exchange.json")["events"]

    def stream(self, name):
        return [record["body"] for record in self.events if record["stream"] == name]

    def test_station_reference_scope(self):
        boots = {(r["box"], r["boot"]) for r in self.stream("boxes")}
        self.assertTrue(all((r["box"], r["boot"]) in boots for r in self.stream("calls")))
        self.assertEqual({p["board"] for p in self.stream("patches")}, {"H1", "H2"})
        self.assertIn("south", set.intersection(*[set(r["zones"]) for r in self.stream("boxes")
                                                   if r["box"] in ("box-11", "box-14")]))
