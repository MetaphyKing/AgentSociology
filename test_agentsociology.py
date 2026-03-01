#!/usr/bin/env python3
"""
Comprehensive test suite for AgentSociology v1.0.

Tests cover:
- Core functionality (SubgroupManager, NormTracker, ArchetypeRegistry, CollectiveMemory)
- AgentSociology API
- Error handling and edge cases
- CLI interface
- Integration scenarios

Run: python test_agentsociology.py
"""

import json
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

# Add parent for imports
sys.path.insert(0, str(Path(__file__).parent))

import unittest

from agentsociology import (
    ARCHETYPES,
    AgentSociology,
    ArchetypeRegistry,
    CollectiveMemory,
    NormTracker,
    SubgroupManager,
    main as cli_main,
)


class TestSubgroupManager(unittest.TestCase):
    """Test SubgroupManager."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.data_dir = Path(self.tmp)
        self.mgr = SubgroupManager(self.data_dir)

    def test_create_subgroup(self):
        g = self.mgr.create("Philosophy Circle", "FORGE")
        self.assertIsNotNone(g)
        self.assertEqual(g["name"], "Philosophy Circle")
        self.assertIn("FORGE", g["agents"])
        self.assertIn("id", g)
        self.assertIn("created_at", g)

    def test_create_empty_name_raises(self):
        with self.assertRaises(ValueError):
            self.mgr.create("", "FORGE")
        with self.assertRaises(ValueError):
            self.mgr.create("   ", "FORGE")

    def test_add_agent(self):
        g = self.mgr.create("Test Group", "FORGE")
        g2 = self.mgr.add_agent(g["id"], "ATLAS")
        self.assertIn("ATLAS", g2["agents"])
        self.assertIn("FORGE", g2["agents"])

    def test_add_agent_duplicate(self):
        g = self.mgr.create("Test", "FORGE")
        g2 = self.mgr.add_agent(g["id"], "FORGE")
        self.assertEqual(g2["agents"].count("FORGE"), 1)

    def test_list_subgroups(self):
        self.mgr.create("G1", "FORGE")
        self.mgr.create("G2", "ATLAS")
        groups = self.mgr.list_subgroups()
        self.assertEqual(len(groups), 2)

    def test_disband(self):
        g = self.mgr.create("ToDisband", "FORGE")
        ok = self.mgr.disband(g["id"])
        self.assertTrue(ok)
        self.assertEqual(len(self.mgr.list_subgroups()), 0)

    def test_disband_nonexistent(self):
        ok = self.mgr.disband("nonexistent")
        self.assertFalse(ok)


class TestNormTracker(unittest.TestCase):
    """Test NormTracker."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.tracker = NormTracker(Path(self.tmp))

    def test_record_norm(self):
        n = self.tracker.record("consensus_style", "vote_before_act", 0.9)
        self.assertEqual(n["key"], "consensus_style")
        self.assertEqual(n["value"], "vote_before_act")
        self.assertEqual(n["strength"], 0.9)
        self.assertIn("timestamp", n)

    def test_record_empty_key_raises(self):
        with self.assertRaises(ValueError):
            self.tracker.record("", "value")

    def test_get_norms(self):
        self.tracker.record("k1", "v1")
        self.tracker.record("k2", "v2")
        norms = self.tracker.get_norms()
        self.assertEqual(len(norms), 2)

    def test_get_norms_filtered(self):
        self.tracker.record("k1", "v1")
        self.tracker.record("k1", "v2")
        self.tracker.record("k2", "v3")
        norms = self.tracker.get_norms(key="k1")
        self.assertEqual(len(norms), 2)


class TestArchetypeRegistry(unittest.TestCase):
    """Test ArchetypeRegistry."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.reg = ArchetypeRegistry(Path(self.tmp))

    def test_assign(self):
        self.reg.assign("ATLAS", "Builder")
        self.assertEqual(self.reg.get_role("ATLAS"), "Builder")

    def test_invalid_role_raises(self):
        with self.assertRaises(ValueError):
            self.reg.assign("ATLAS", "InvalidRole")

    def test_list_assignments(self):
        self.reg.assign("ATLAS", "Builder")
        self.reg.assign("FORGE", "Seeker")
        a = self.reg.list_assignments()
        self.assertEqual(a["ATLAS"], "Builder")
        self.assertEqual(a["FORGE"], "Seeker")


class TestCollectiveMemory(unittest.TestCase):
    """Test CollectiveMemory."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.mem = CollectiveMemory(Path(self.tmp))

    def test_append(self):
        evt = self.mem.append("subgroup_created", {"id": "x", "name": "Test"})
        self.assertEqual(evt["event_type"], "subgroup_created")
        self.assertIn("timestamp", evt)

    def test_get_recent(self):
        self.mem.append("e1", {})
        self.mem.append("e2", {})
        events = self.mem.get_recent(10)
        self.assertEqual(len(events), 2)


class TestAgentSociology(unittest.TestCase):
    """Test full AgentSociology API."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.soc = AgentSociology(Path(self.tmp))

    def test_create_subgroup(self):
        g = self.soc.create_subgroup("Philosophy Circle", "FORGE")
        self.assertIsNotNone(g)
        self.assertEqual(g["name"], "Philosophy Circle")

    def test_memory_logged_on_create(self):
        self.soc.create_subgroup("Test", "FORGE")
        events = self.soc.get_memory(10)
        self.assertTrue(any(e["event_type"] == "subgroup_created" for e in events))

    def test_record_norm_logged(self):
        self.soc.record_norm("k", "v")
        events = self.soc.get_memory(10)
        self.assertTrue(any(e["event_type"] == "norm_recorded" for e in events))


class TestEdgeCases(unittest.TestCase):
    """Edge case tests."""

    def test_subgroup_max_size(self):
        tmp = tempfile.mkdtemp()
        mgr = SubgroupManager(Path(tmp))
        g = mgr.create("Big", "A1")
        for i in range(2, 21):
            mgr.add_agent(g["id"], f"A{i}")
        with self.assertRaises(ValueError):
            mgr.add_agent(g["id"], "A21")


class TestCLI(unittest.TestCase):
    """CLI integration tests."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def test_subgroup_create_list(self):
        with patch("sys.argv", ["agentsociology", "--data-dir", self.tmp, "subgroup", "create", "TestGrp", "--creator", "FORGE"]):
            code = cli_main()
        self.assertEqual(code, 0)
        with patch("sys.argv", ["agentsociology", "--data-dir", self.tmp, "subgroup", "list"]):
            code = cli_main()
        self.assertEqual(code, 0)

    def test_norm_record_list(self):
        with patch("sys.argv", ["agentsociology", "--data-dir", self.tmp, "norm", "record", "k", "v"]):
            code = cli_main()
        self.assertEqual(code, 0)
        with patch("sys.argv", ["agentsociology", "--data-dir", self.tmp, "norm", "list"]):
            code = cli_main()
        self.assertEqual(code, 0)

    def test_archetype_assign_list(self):
        with patch("sys.argv", ["agentsociology", "--data-dir", self.tmp, "archetype", "assign", "ATLAS", "Builder"]):
            code = cli_main()
        self.assertEqual(code, 0)
        with patch("sys.argv", ["agentsociology", "--data-dir", self.tmp, "archetype", "list"]):
            code = cli_main()
        self.assertEqual(code, 0)

    def test_version(self):
        with patch("sys.argv", ["agentsociology", "--version"]):
            with self.assertRaises(SystemExit) as cm:
                cli_main()
            self.assertEqual(cm.exception.code, 0)


def run_tests():
    """Run all tests."""
    print("=" * 70)
    print("TESTING: AgentSociology v1.0")
    print("=" * 70)
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    for cls in [
        TestSubgroupManager,
        TestNormTracker,
        TestArchetypeRegistry,
        TestCollectiveMemory,
        TestAgentSociology,
        TestEdgeCases,
        TestCLI,
    ]:
        suite.addTests(loader.loadTestsFromTestCase(cls))
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    print("\n" + "=" * 70)
    passed = result.testsRun - len(result.failures) - len(result.errors)
    print(f"RESULTS: {result.testsRun} tests, {passed} passed")
    if result.failures:
        print(f"[X] Failed: {len(result.failures)}")
    if result.errors:
        print(f"[X] Errors: {len(result.errors)}")
    print("=" * 70)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(run_tests())
