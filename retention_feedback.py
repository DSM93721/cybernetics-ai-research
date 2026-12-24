"""Retention-feedback controller prototype (pure state machine, no model dependency).

The controller is the operator validated in H94-H95: begin in a plastic mode
(only shared-representation EWC protection), periodically observe validation
accuracy on the old task, and latch into the stable mode once retention drops
strictly below the threshold.  The caller decides what each mode maps to; the
controller itself has no training-loop or tensor-library dependency.
"""

from __future__ import annotations

import math
from typing import Optional
from dataclasses import dataclass, field


@dataclass
class RetentionFeedbackController:
    """Two-mode, one-way threshold controller for stability/plasticity schedules.

    Parameters
    ----------
    threshold:
        Retention accuracy in [0, 1]. A check triggers when accuracy is strictly
        below this value (matching the hysteresis-free trigger used in H94/H95).
    check_every:
        Observation period in optimizer steps. Non-multiple steps are ignored.
    start_mode, stable_mode:
        Opaque mode labels for the caller. The validated prototype uses
        ``"hidden"`` (plastic: W1/b1 EWC) and ``"all"`` (stable: full EWC).
    """

    threshold: float = 0.80
    check_every: int = 10
    start_mode: str = "hidden"
    stable_mode: str = "all"
    _mode: str = field(init=False, repr=False)
    _switch_step: Optional[int] = field(init=False, default=None, repr=False)

    def __post_init__(self) -> None:
        if isinstance(self.threshold, bool) or not isinstance(self.threshold, (int, float)):
            raise TypeError("threshold must be a number in [0, 1]")
        if not math.isfinite(self.threshold) or not (0.0 <= self.threshold <= 1.0):
            raise ValueError("threshold must be finite and in [0, 1]")
        if isinstance(self.check_every, bool) or not isinstance(self.check_every, int) or self.check_every < 1:
            raise ValueError("check_every must be a positive integer")
        if not isinstance(self.start_mode, str) or not isinstance(self.stable_mode, str):
            raise TypeError("mode labels must be strings")
        if not self.start_mode or not self.stable_mode:
            raise ValueError("mode labels must be non-empty")
        if self.start_mode == self.stable_mode:
            raise ValueError("start_mode and stable_mode must differ")
        self._mode = self.start_mode

    @property
    def mode(self) -> str:
        """Current mode label (starts at ``start_mode``)."""
        return self._mode

    @property
    def switch_step(self) -> Optional[int]:
        """Step at which stable_mode latched, or None if not yet triggered."""
        return self._switch_step

    @property
    def triggered(self) -> bool:
        return self._switch_step is not None

    def observe(self, step: int, retention_accuracy: float) -> str:
        """Observe one step and return the mode for the next update.

        ``step`` is 1-based (the validated training loops check after step 10,
        20, ...). This method is idempotent once the controller has latched.
        """
        if isinstance(step, bool) or not isinstance(step, int) or step < 0:
            raise ValueError("step must be a non-negative integer")
        if isinstance(retention_accuracy, bool) or not isinstance(retention_accuracy, (int, float)):
            raise TypeError("retention_accuracy must be a number in [0, 1]")
        if not math.isfinite(retention_accuracy) or not (0.0 <= retention_accuracy <= 1.0):
            raise ValueError("retention_accuracy must be finite and in [0, 1]")
        if self.triggered:
            return self._mode
        if step > 0 and step % self.check_every == 0 and retention_accuracy < self.threshold:
            self._switch_step = step
            self._mode = self.stable_mode
        return self._mode

    def snapshot(self) -> dict:
        """JSON-serializable state for experiment logs."""
        return {
            "mode": self._mode,
            "switch_step": self._switch_step,
            "threshold": self.threshold,
            "check_every": self.check_every,
            "start_mode": self.start_mode,
            "stable_mode": self.stable_mode,
        }
