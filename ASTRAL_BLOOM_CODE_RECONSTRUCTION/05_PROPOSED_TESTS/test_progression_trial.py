import unittest
from progression_trial import ProgressionTrialRunner, TransitionResult, TrialContractError

class ProgressionTrialTests(unittest.TestCase):
    def test_prediction_cannot_mutate_execution_state(self):
        calls = []
        def predict(state, action):
            state["n"] = 999
            return {"n": 3}
        def transition(state, action, index):
            calls.append(index)
            state["n"] += action["increment"]
            return TransitionResult(state, {"step": index}, state["n"] >= 3)
        result = ProgressionTrialRunner(transition=transition, predictor=predict, execution_mode="deterministic").run(
            trial_id="t1", initial_state={"n": 0}, intervention={"increment": 1}, max_steps=9)
        self.assertEqual(result.initial_state, {"n": 0})
        self.assertEqual(result.final_state, {"n": 3})
        self.assertEqual(calls, [0, 1, 2])
        self.assertTrue(result.prediction_matches_final_state)

    def test_trace_records_before_and_after(self):
        runner = ProgressionTrialRunner(
            transition=lambda s, a, i: TransitionResult(s + 1, {"i": i}),
            predictor=lambda s, a: 2)
        result = runner.run(trial_id="trace", initial_state=0, intervention=None, max_steps=2)
        self.assertEqual([x.state_after for x in result.steps], [1, 2])
        self.assertEqual(result.steps[1].state_before, 1)

    def test_done_stops_early(self):
        runner = ProgressionTrialRunner(
            transition=lambda s, a, i: TransitionResult(s + 1, None, True),
            predictor=lambda s, a: 1)
        result = runner.run(trial_id="done", initial_state=0, intervention=None, max_steps=8)
        self.assertEqual(len(result.steps), 1)

    def test_mode_and_seed_are_metadata(self):
        runner = ProgressionTrialRunner(
            transition=lambda s, a, i: TransitionResult(s + 1, None, True),
            predictor=lambda s, a: 1, execution_mode="stochastic")
        result = runner.run(trial_id="seeded", initial_state=0, intervention=None, max_steps=1, seed=42)
        self.assertEqual((result.execution_mode, result.seed), ("stochastic", 42))

    def test_rejects_bad_transition_output(self):
        runner = ProgressionTrialRunner(transition=lambda *a: {}, predictor=lambda s, a: s)
        with self.assertRaises(TrialContractError):
            runner.run(trial_id="bad", initial_state=0, intervention=None, max_steps=1)

    def test_rejects_non_json_state(self):
        runner = ProgressionTrialRunner(
            transition=lambda s, a, i: TransitionResult(s, None, True),
            predictor=lambda s, a: s)
        with self.assertRaises(TrialContractError):
            runner.run(trial_id="bad", initial_state=object(), intervention=None, max_steps=1)

    def test_rejects_invalid_configuration(self):
        with self.assertRaises(TrialContractError):
            ProgressionTrialRunner(transition=lambda: None, predictor=lambda: None, execution_mode="unknown")
        runner = ProgressionTrialRunner(transition=lambda: None, predictor=lambda: None)
        with self.assertRaises(TrialContractError):
            runner.run(trial_id="bad", initial_state=0, intervention=None, max_steps=0)

if __name__ == "__main__":
    unittest.main()
