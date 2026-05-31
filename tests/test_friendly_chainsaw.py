import unittest

from friendly_chainsaw import DEFAULT_GOALS, build_plan, normalize_steps


class FriendlyChainsawTests(unittest.TestCase):
    def test_normalize_steps_uses_defaults_when_empty(self):
        self.assertEqual(normalize_steps(["", "   "]), DEFAULT_GOALS)

    def test_build_plan_trims_goal_and_steps(self):
        plan = build_plan("  Ship a tiny feature  ", ["  Write a test  "], seed=1)

        self.assertEqual(plan.goal, "Ship a tiny feature")
        self.assertEqual(plan.steps, ("Write a test",))
        self.assertIn("Write a test", plan.render())

    def test_blank_goal_gets_kind_default(self):
        plan = build_plan("   ", seed=2)

        self.assertEqual(plan.goal, "Make something better")


if __name__ == "__main__":
    unittest.main()
