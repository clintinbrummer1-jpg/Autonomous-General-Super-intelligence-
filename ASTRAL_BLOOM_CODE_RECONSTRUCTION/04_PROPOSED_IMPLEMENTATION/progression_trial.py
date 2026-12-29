"""Isolated progression-trial harness separating prediction from execution."""
from __future__ import annotations
from copy import deepcopy
from dataclasses import dataclass
import json
from typing import Any, Callable, Optional

class TrialContractError(ValueError):
    """Invalid trial input or transition output."""

def _snapshot(value: Any, field: str) -> Any:
    try:
        return json.loads(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False))
    except (TypeError, ValueError) as exc:
        raise TrialContractError(f"{field} must be finite JSON-compatible data") from exc

@dataclass(frozen=True)
class TransitionResult:
    next_state: Any
    observation: Any
    done: bool = False
    def __post_init__(self):
        if not isinstance(self.done, bool):
            raise TrialContractError("done must be a boolean")
        _snapshot(self.next_state, "next_state")
        _snapshot(self.observation, "observation")

@dataclass(frozen=True)
class TrialStep:
    index: int
    state_before: Any
    intervention: Any
    observation: Any
    state_after: Any
    done: bool

@dataclass(frozen=True)
class ProgressionTrialResult:
    trial_id: str
    execution_mode: str
    seed: Optional[int]
    predicted_outcome: Any
    initial_state: Any
    final_state: Any
    steps: tuple[TrialStep, ...]
    prediction_matches_final_state: bool

class ProgressionTrialRunner:
    """Predict on copies, then independently execute and record state transitions."""
    VALID_MODES = {"deterministic", "stochastic", "unspecified"}

    def __init__(self, *, transition: Callable, predictor: Callable, execution_mode="unspecified"):
        if not callable(transition) or not callable(predictor):
            raise TrialContractError("transition and predictor must be callable")
        if execution_mode not in self.VALID_MODES:
            raise TrialContractError("unsupported execution_mode")
        self._transition = transition
        self._predictor = predictor
        self.execution_mode = execution_mode

    def run(self, *, trial_id, initial_state, intervention, max_steps, seed=None):
        if not isinstance(trial_id, str) or not trial_id.strip():
            raise TrialContractError("trial_id must be a non-empty string")
        if isinstance(max_steps, bool) or not isinstance(max_steps, int) or max_steps < 1:
            raise TrialContractError("max_steps must be a positive integer")
        if seed is not None and (isinstance(seed, bool) or not isinstance(seed, int)):
            raise TrialContractError("seed must be an integer or None")
        initial = _snapshot(initial_state, "initial_state")
        action = _snapshot(intervention, "intervention")
        predicted = _snapshot(self._predictor(deepcopy(initial), deepcopy(action)), "predicted_outcome")
        state = deepcopy(initial)
        steps = []
        for index in range(max_steps):
            before = _snapshot(state, "state_before")
            outcome = self._transition(deepcopy(before), deepcopy(action), index)
            if not isinstance(outcome, TransitionResult):
                raise TrialContractError("transition must return a TransitionResult")
            after = _snapshot(outcome.next_state, "next_state")
            observation = _snapshot(outcome.observation, "observation")
            steps.append(TrialStep(index, before, deepcopy(action), observation, after, outcome.done))
            state = after
            if outcome.done:
                break
        final = _snapshot(state, "final_state")
        return ProgressionTrialResult(
            trial_id, self.execution_mode, seed, predicted, initial, final,
            tuple(steps), predicted == final,
        )
