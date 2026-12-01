"""VolumeController: ajusta o mixer ALSA via amixer, com limites e parsing."""

import subprocess
import unittest
from unittest import mock

from software.hw_platform.volume import VolumeController


class _FakeAmixer:
    """Simula o `amixer`: guarda o nível e devolve a saída no formato real."""

    def __init__(self, level: int = 50, *, fail: bool = False) -> None:
        self.level = level
        self.fail = fail
        self.calls: list[list[str]] = []

    def __call__(self, cmd, capture_output, text, check):
        self.calls.append(cmd)
        if self.fail:
            raise FileNotFoundError("amixer ausente")
        # cmd = [amixer, -M, set/get, Control, [NN%]]
        action = cmd[2]
        if action == "set":
            percent = int(cmd[4].rstrip("%"))
            self.level = max(0, min(100, percent))
        out = f"  Mono: Playback 128 [{self.level}%] [on]\n"
        return subprocess.CompletedProcess(cmd, 0, stdout=out, stderr="")


class _FakeCard:
    """Placa com um conjunto fixo de controles, como o `amixer` real a vê.

    `controls` mapeia nome -> nível; None é um controle sem volume (só a chave
    de mudo), que o `amixer` mostra sem percentagem. Um nome fora do mapa falha
    com a mesma mensagem e o mesmo código de saída do binário real.
    """

    def __init__(self, controls: dict[str, int | None]) -> None:
        self.controls = controls
        self.calls: list[list[str]] = []

    def __call__(self, cmd, capture_output, text, check):
        self.calls.append(cmd)
        action, name = cmd[2], cmd[3]
        if name not in self.controls:
            raise subprocess.CalledProcessError(
                1, cmd, stderr=f"amixer: Unable to find simple control '{name}',0\n"
            )
        if action == "set":
            self.controls[name] = int(cmd[4].rstrip("%"))
        level = self.controls[name]
        out = "  Mono: Playback [on]\n" if level is None else f"  Mono: Playback [{level}%] [on]\n"
        return subprocess.CompletedProcess(cmd, 0, stdout=out, stderr="")


class MixerControlDetectionTest(unittest.TestCase):
    """Regressão do Pi: o jack (snd-bcm2835) não tem "Master", só "PCM".

    Com "Master" fixo, Ctrl + "+"/"-" respondia "Volume indisponível" no
    aparelho, embora funcionasse no PC.
    """

    def setUp(self) -> None:
        # Um CALC_MIXER_CONTROL no ambiente de quem testa desligaria a detecção.
        patcher = mock.patch("software.hw_platform.volume._FORCED_CONTROL", "")
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_raspberry_jack_without_master_uses_pcm(self) -> None:
        card = _FakeCard({"PCM": 86})
        vol = VolumeController(step=10, runner=card)
        self.assertEqual(vol.decrease(), 76)
        self.assertEqual(vol.increase(), 86)
        self.assertEqual(card.controls, {"PCM": 86})

    def test_older_raspberry_kernels_use_headphone(self) -> None:
        vol = VolumeController(step=10, runner=_FakeCard({"Headphone": 50}))
        self.assertEqual(vol.increase(), 60)

    def test_master_wins_when_the_card_has_both(self) -> None:
        card = _FakeCard({"PCM": 100, "Master": 40})
        vol = VolumeController(step=10, runner=card)
        self.assertEqual(vol.increase(), 50)
        self.assertEqual(card.controls, {"PCM": 100, "Master": 50})

    def test_a_control_without_volume_is_skipped(self) -> None:
        card = _FakeCard({"Master": None, "PCM": 30})
        vol = VolumeController(step=10, runner=card)
        self.assertEqual(vol.increase(), 40)
        self.assertIsNone(card.controls["Master"])

    def test_the_control_is_looked_up_only_once(self) -> None:
        card = _FakeCard({"PCM": 50})
        vol = VolumeController(step=10, runner=card)
        vol.increase()
        vol.increase()
        probes = [cmd for cmd in card.calls if cmd[3] == "Master"]
        self.assertEqual(len(probes), 1)

    def test_a_card_that_appears_later_is_found(self) -> None:
        card = _FakeCard({})
        vol = VolumeController(step=10, runner=card)
        self.assertIsNone(vol.increase())
        card.controls["PCM"] = 50
        self.assertEqual(vol.increase(), 60)

    def test_a_forced_control_disables_the_detection(self) -> None:
        card = _FakeCard({"PCM": 50})
        self.assertIsNone(VolumeController(control="Digital", runner=card).increase())
        self.assertEqual({cmd[3] for cmd in card.calls}, {"Digital"})

    def test_the_log_carries_the_reason_given_by_amixer(self) -> None:
        with self.assertLogs("software.hw_platform.volume", "WARNING") as logs:
            VolumeController(runner=_FakeCard({})).current()
        self.assertIn("Unable to find simple control 'Master'", "\n".join(logs.output))


class VolumeControllerTest(unittest.TestCase):
    def test_current_parses_percentage(self) -> None:
        amixer = _FakeAmixer(level=37)
        vol = VolumeController(runner=amixer)
        self.assertEqual(vol.current(), 37)

    def test_increase_and_decrease_use_a_fixed_step(self) -> None:
        amixer = _FakeAmixer(level=50)
        vol = VolumeController(step=10, runner=amixer)
        self.assertEqual(vol.increase(), 60)
        self.assertEqual(vol.decrease(), 50)

    def test_does_not_exceed_maximum(self) -> None:
        amixer = _FakeAmixer(level=95)
        vol = VolumeController(step=10, runner=amixer)
        self.assertEqual(vol.increase(), 100)
        self.assertEqual(vol.increase(), 100)

    def test_does_not_drop_below_minimum(self) -> None:
        amixer = _FakeAmixer(level=5)
        vol = VolumeController(step=10, runner=amixer)
        self.assertEqual(vol.decrease(), 0)
        self.assertEqual(vol.decrease(), 0)

    def test_unavailable_mixer_returns_none(self) -> None:
        amixer = _FakeAmixer(fail=True)
        vol = VolumeController(runner=amixer)
        self.assertIsNone(vol.current())
        self.assertIsNone(vol.increase())
        self.assertIsNone(vol.decrease())

    def test_uses_mapped_scale_and_configured_control(self) -> None:
        amixer = _FakeAmixer(level=50)
        vol = VolumeController(control="PCM", runner=amixer)
        vol.increase()
        first = amixer.calls[0]
        self.assertIn("-M", first)       # escala mapeada (percepção linear)
        self.assertIn("PCM", first)      # controle configurável


if __name__ == "__main__":
    unittest.main()
