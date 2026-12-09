"""Controle de volume do áudio do sistema (ALSA), partilhado pelos fronts.

O som da calculadora sai pelo `aplay` sobre o ALSA (ver
`software/accessibility/speech.py`); o volume é o do próprio mixer ALSA, ajustado
pelo `amixer` (pacote `alsa-utils`, já presente na imagem — ver
`system/rpi-os/alpine/packages`). Mexer no mixer do sistema, em vez de aplicar um
ganho próprio no caminho do áudio, mantém UM único gerenciador de áudio: o mesmo
nível vale para a voz neural (Piper) e para o fallback espeak-ng, sem um segundo
sistema paralelo.

O binário, o controle do mixer e o passo são sobrescritíveis por ambiente, para o
limite/incremento ser fácil de mudar depois e para os testes usarem um `amixer`
falso no PATH (mesmo princípio do `CALC_APLAY`).
"""

from __future__ import annotations

import logging
import os
import re
import subprocess

logger = logging.getLogger(__name__)

# Binário e controle do mixer (sobrescritíveis — teste e hardware variam).
_AMIXER = os.environ.get("CALC_AMIXER", "amixer")
# Força um controle específico, sem detecção. Vazio = descobrir sozinho.
_FORCED_CONTROL = os.environ.get("CALC_MIXER_CONTROL", "")
# O nome do controle depende da PLACA, por isso é descoberto e não fixo: o PC
# costuma ter "Master", mas o jack do Pi (snd-bcm2835, a saída do produto) só
# tem "PCM" - "Headphone" em kernels antigos. Com "Master" fixo, o atalho de
# volume respondia sempre "Volume indisponível" no aparelho. "Master" vem
# primeiro porque, nas placas que têm os dois, é ele o volume geral.
_CONTROL_CANDIDATES = ("Master", "PCM", "Headphone")

# Passo de cada aumento/diminuição, em pontos percentuais. Ajustável por ambiente.
_DEFAULT_STEP = int(os.environ.get("CALC_VOLUME_STEP", "10"))

_MIN_PERCENT = 0
_MAX_PERCENT = 100

# `amixer` imprime o nível por canal como "... [75%] [on]"; pegamos o primeiro.
_PERCENT_RE = re.compile(r"\[(\d{1,3})%\]")


def _clamp(percent: int) -> int:
    return max(_MIN_PERCENT, min(_MAX_PERCENT, percent))


class VolumeController:
    """Ajusta o volume do mixer ALSA por incrementos fixos e seguros.

    Todos os métodos devolvem o novo nível (0–100) ou `None` quando o mixer não
    está disponível (sem `amixer`, sem placa, controle inexistente): nesse caso
    quem chama anuncia "volume indisponível" em vez de inventar um número.
    """

    def __init__(
        self,
        control: str | None = None,
        step: int = _DEFAULT_STEP,
        *,
        runner=subprocess.run,
    ) -> None:
        forced = control or _FORCED_CONTROL
        self._candidates = (forced,) if forced else _CONTROL_CANDIDATES
        self._control: str | None = None  # descoberto no primeiro uso
        self._step = max(1, step)
        self._run = runner  # injetável para teste

    def current(self) -> int | None:
        """Nível atual do mixer (0–100), ou None se não der para ler."""
        control = self._find_control()
        if control is None:
            return None
        return self._parse_percent(self._amixer("get", control))

    def set_percent(self, percent: int) -> int | None:
        """Define o nível, limitado a [0, 100]. Devolve o nível efetivo."""
        control = self._find_control()
        if control is None:
            return None
        target = _clamp(percent)
        out = self._amixer("set", control, f"{target}%")
        if out is None:
            return None
        # Preferimos o valor relatado pelo próprio amixer; se não vier, o alvo.
        reported = self._parse_percent(out)
        return reported if reported is not None else target

    def increase(self) -> int | None:
        return self._step_from_current(+self._step)

    def decrease(self) -> int | None:
        return self._step_from_current(-self._step)

    # ------------------------------------------------------------------

    def _step_from_current(self, delta: int) -> int | None:
        current = self.current()
        if current is None:
            return None
        return self.set_percent(current + delta)

    def _find_control(self) -> str | None:
        """Primeiro controle candidato que existe na placa e tem volume.

        Só o sucesso é guardado: se a placa ainda não estiver pronta, o próximo
        toque tenta de novo. Exigir a percentagem descarta controles que só têm
        a chave de mudo.
        """
        if self._control is None:
            for name in self._candidates:
                if self._parse_percent(self._amixer("get", name)) is not None:
                    self._control = name
                    logger.info("volume: usando o controle %r do mixer", name)
                    break
            else:
                logger.warning(
                    "volume indisponível: nenhum controle utilizável entre %s",
                    ", ".join(self._candidates),
                )
        return self._control

    def _amixer(self, *args: str) -> str | None:
        """Roda `amixer -M <args>` e devolve a stdout, ou None em falha.

        `-M` usa a escala mapeada (percepção mais linear do volume). Qualquer
        erro (binário ausente, controle inexistente) vira None, nunca exceção:
        um volume que não ajusta não pode derrubar a entrada da calculadora.
        """
        cmd = [_AMIXER, "-M", *args]
        try:
            proc = self._run(cmd, capture_output=True, text=True, check=True)
        except (OSError, subprocess.CalledProcessError) as exc:
            # O motivo real ("Unable to find simple control...") vem na stderr.
            reason = (getattr(exc, "stderr", None) or str(exc)).strip()
            logger.warning("amixer %s falhou: %s", " ".join(args), reason)
            return None
        return proc.stdout

    @staticmethod
    def _parse_percent(output: str | None) -> int | None:
        if not output:
            return None
        match = _PERCENT_RE.search(output)
        if match is None:
            return None
        return _clamp(int(match.group(1)))
