import unittest

from retention_feedback import RetentionFeedbackController


class RetentionFeedbackTests(unittest.TestCase):
    def test_starts_plastic_and_ignores_non_checkpoints(self):
        c = RetentionFeedbackController()
        self.assertEqual(c.mode, "hidden")
        self.assertFalse(c.triggered)
        self.assertEqual(c.observe(1, 0.01), "hidden")
        self.assertEqual(c.observe(9, 0.01), "hidden")
        self.assertIsNone(c.switch_step)

    def test_switches_strictly_below_threshold_and_latches(self):
        c = RetentionFeedbackController()
        self.assertEqual(c.observe(10, 0.80), "hidden")
        self.assertFalse(c.triggered)
        self.assertEqual(c.observe(20, 0.7999), "all")
        self.assertEqual(c.switch_step, 20)
        self.assertTrue(c.triggered)
        self.assertEqual(c.observe(30, 0.99), "all")
        self.assertEqual(c.switch_step, 20)

    def test_custom_threshold_and_period(self):
        c = RetentionFeedbackController(threshold=0.75, check_every=5)
        self.assertEqual(c.observe(5, 0.76), "hidden")
        self.assertEqual(c.observe(10, 0.74), "all")
        self.assertEqual(c.switch_step, 10)

    def test_snapshot_and_independent_instances(self):
        a = RetentionFeedbackController()
        b = RetentionFeedbackController()
        a.observe(10, 0.79)
        self.assertEqual(a.mode, "all")
        self.assertEqual(b.mode, "hidden")
        snap = a.snapshot()
        self.assertEqual(snap["mode"], "all")
        self.assertEqual(snap["switch_step"], 10)
        self.assertEqual(snap["threshold"], 0.80)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            RetentionFeedbackController(threshold=1.1)
        with self.assertRaises(ValueError):
            RetentionFeedbackController(check_every=0)
        with self.assertRaises(ValueError):
            RetentionFeedbackController(start_mode="x", stable_mode="x")
        c = RetentionFeedbackController()
        for acc in (-0.01, 1.01, float("nan")):
            with self.assertRaises(ValueError):
                c.observe(10, acc)
        with self.assertRaises(ValueError):
            c.observe(-1, 0.5)
        with self.assertRaises(TypeError):
            c.observe(10, True)


if __name__ == "__main__":
    unittest.main()
