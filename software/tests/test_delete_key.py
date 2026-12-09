"""DEL apaga uma TECLA por vez: tokens de várias letras saem inteiros."""

import unittest

from software.core import CalculatorState


class DeleteKeyTest(unittest.TestCase):
    def _typed(self, *tokens: str) -> CalculatorState:
        state = CalculatorState()
        for token in tokens:
            state.press(token)
        return state

    def test_ans_is_deleted_as_a_whole(self) -> None:
        state = self._typed("Ans")
        state.press("DEL")
        self.assertEqual(state.expression, "")

    def test_ans_after_an_operator_leaves_the_operator(self) -> None:
        state = self._typed("2", "+", "Ans")
        state.press("DEL")
        self.assertEqual(state.expression, "2+")

    def test_chained_ans_is_deleted_as_a_whole(self) -> None:
        """Depois de um resultado, um operador continua de "Ans" (fronts)."""
        state = self._typed("Ans", "*")
        state.press("DEL")
        state.press("DEL")
        self.assertEqual(state.expression, "")

    def test_single_characters_still_go_one_at_a_time(self) -> None:
        state = self._typed("1", "2")
        state.press("DEL")
        self.assertEqual(state.expression, "1")

    def test_functions_still_go_as_a_whole(self) -> None:
        state = self._typed("sen(")
        state.press("DEL")
        self.assertEqual(state.expression, "")


if __name__ == "__main__":
    unittest.main()
