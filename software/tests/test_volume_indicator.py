"""Nível do volume na tela ao ajustar (Ctrl + "+"/"-"), nos dois fronts.

Constrói as janelas reais (Xvfb no CI), uma de cada vez, como os outros
testes de front: o ttkbootstrap não aceita duas janelas vivas no processo.
"""

from __future__ import annotations

import contextlib
import time
import unittest
from unittest import mock

from software.ui.shared.volume_indicator import UNAVAILABLE_TEXT, volume_indicator_text

FRONTS = ("lcd", "hdmi")


class IndicatorTextTest(unittest.TestCase):
    def test_level(self) -> None:
        self.assertEqual(volume_indicator_text(70), "Volume 70%")
        self.assertEqual(volume_indicator_text(0), "Volume 0%")

    def test_unavailable(self) -> None:
        self.assertEqual(volume_indicator_text(None), UNAVAILABLE_TEXT)


class VolumeIndicatorInFrontsTest(unittest.TestCase):
    @contextlib.contextmanager
    def _app(self, front: str, *levels):
        module = __import__(f"software.ui.{front}.app", fromlist=["CalculatorApp"])
        app = module.CalculatorApp(speech=mock.MagicMock())
        app.volume = mock.MagicMock()
        app.volume.increase.side_effect = list(levels)
        app.volume.decrease.side_effect = list(levels)
        try:
            yield app
        finally:
            app.volume_indicator.stop()
            app.root.destroy()

    def _ctrl(self, app, key: str) -> None:
        app._handle_token("Ctrl", None, None)
        app._handle_token(key, None, None)

    def test_hidden_until_the_volume_changes(self) -> None:
        for front in FRONTS:
            with self.subTest(front=front), self._app(front) as app:
                self.assertFalse(app.volume_indicator.visible)

    def test_ctrl_plus_shows_the_new_level(self) -> None:
        for front in FRONTS:
            with self.subTest(front=front), self._app(front, 70) as app:
                self._ctrl(app, "+")
                self.assertTrue(app.volume_indicator.visible)
                self.assertEqual(app.volume_indicator.text, "Volume 70%")
                self.assertEqual(app.state.expression, "", "o '+' não pode ir para a conta")

    def test_the_bar_follows_the_level(self) -> None:
        for front in FRONTS:
            with self.subTest(front=front), self._app(front, 60, 0) as app:
                self._ctrl(app, "-")
                self.assertAlmostEqual(float(app.volume_indicator.fill.place_info()["relwidth"]), 0.6)
                self._ctrl(app, "-")
                self.assertEqual(app.volume_indicator.text, "Volume 0%")
                self.assertEqual(app.volume_indicator.fill.place_info(), {}, "0% = barra vazia")

    def test_unavailable_volume_is_shown_without_a_bar(self) -> None:
        for front in FRONTS:
            with self.subTest(front=front), self._app(front, None) as app:
                self._ctrl(app, "+")
                self.assertEqual(app.volume_indicator.text, UNAVAILABLE_TEXT)
                self.assertEqual(app.volume_indicator.trough.grid_info(), {})

    def test_it_hides_by_itself_after_the_last_change(self) -> None:
        for front in FRONTS:
            with self.subTest(front=front), self._app(front, 70, 80) as app:
                app.volume_indicator.hide_after_ms = 50
                self._ctrl(app, "+")
                self._pump(app, 0.03)
                self._ctrl(app, "+")  # reinicia o tempo
                self._pump(app, 0.03)
                self.assertTrue(app.volume_indicator.visible, "o 2º ajuste tinha de o manter aceso")
                self.assertEqual(app.volume_indicator.text, "Volume 80%")
                self._pump(app, 0.2)
                self.assertFalse(app.volume_indicator.visible)

    @staticmethod
    def _pump(app, seconds: float) -> None:
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            app.root.update()
            time.sleep(0.005)


if __name__ == "__main__":
    unittest.main()
