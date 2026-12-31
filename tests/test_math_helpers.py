import math
import unittest

from math_helpers import BallPredictor, PID, clamp, normalized_or
from util.vec import Vec3


class MathTests(unittest.TestCase):
    def test_clamp(self):
        self.assertEqual(clamp(-2.0, -1.0, 1.0), -1.0)
        self.assertEqual(clamp(0.5, -1.0, 1.0), 0.5)
        self.assertEqual(clamp(2.0, -1.0, 1.0), 1.0)

    def test_normalize_zero_vector_returns_fallback(self):
        fallback = Vec3(0, 1, 0)
        self.assertIs(normalized_or(Vec3(), fallback), fallback)
        self.assertAlmostEqual(normalized_or(Vec3(3, 4, 0), fallback).length(), 1.0)

    def test_pid_clamps_output(self):
        pid = PID(2.0, 0.0, 0.0)
        self.assertEqual(pid.step(1.0, 0.1), 1.0)
        self.assertEqual(pid.step(-1.0, 0.1), -1.0)

    def test_pid_reset_clears_integral_and_previous_error(self):
        pid = PID(0.0, 1.0, 0.0, integral_limit=0.5)
        pid.step(3.0, 1.0)
        self.assertEqual(pid.integral, 0.5)
        pid.reset()
        self.assertEqual(pid.integral, 0.0)
        self.assertIsNone(pid.previous_error)

    def test_pid_wraps_angular_delta(self):
        pid = PID(0.0, 0.0, 1.0)
        self.assertEqual(pid.step(math.pi - 0.1, 1.0, angular=True), 0.0)
        self.assertAlmostEqual(pid.step(-math.pi + 0.1, 1.0, angular=True), 0.2)

    def test_pid_nonpositive_step_does_not_change_state(self):
        pid = PID(0.5, 0.0, 0.0)
        self.assertEqual(pid.step(0.5, 0.0), 0.25)
        self.assertIsNone(pid.previous_error)

    def test_no_prediction_returns_none(self):
        self.assertIsNone(BallPredictor().find_intercept(None, 0.0, Vec3(), 0.0))


if __name__ == "__main__":
    unittest.main()
