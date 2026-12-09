"""Indicador visual do volume nos dois fronts (Ctrl + "+"/"-").

O ajuste de volume já era anunciado por voz; quem enxerga parcialmente também
precisa VER o nível. Ao ajustar, um cartão aparece por cima do display com o
nível em texto grande e numa barra, e some sozinho pouco depois do ÚLTIMO
ajuste - como o aviso de volume de uma TV. Ajustes seguidos mantêm o cartão
aceso e só atualizam o nível.

O cartão é filho da janela (não do display) e é criado depois do layout: assim
fica por cima de tudo, inclusive do histórico do LCD, que troca de lugar com o
display por tkraise. Ele só é POSICIONADO sobre a área indicada (`over`).
"""

from __future__ import annotations

import tkinter as tk

import ttkbootstrap as ttk

from software.ui.shared.palette import VOLUME_CARD, VOLUME_CARD_UNAVAILABLE, VOLUME_TROUGH

# Quanto tempo o cartão fica na tela depois do último ajuste (ms): o bastante
# para ler o número, curto o bastante para não esconder a conta.
HIDE_AFTER_MS = 2500

UNAVAILABLE_TEXT = "Volume indisponível"

# Largura mínima do texto, em caracteres: o cartão não encolhe nem cresce a
# cada toque ao passar de "Volume 100%" para "Volume 90%".
_MIN_TEXT_CHARS = len("Volume 100%")

_BORDER_PX = 3


def volume_indicator_text(level: int | None) -> str:
    """Texto do cartão para um nível (0-100) ou None (mixer indisponível)."""
    if level is None:
        return UNAVAILABLE_TEXT
    return f"Volume {level}%"


class VolumeIndicator:
    """Cartão temporário com o nível de volume, centrado sobre `over`."""

    def __init__(self, root, over, font_size: int, *, hide_after_ms: int = HIDE_AFTER_MS) -> None:
        self.root = root
        self.over = over
        self.hide_after_ms = hide_after_ms
        self._hide_job: str | None = None
        self.style = ttk.Style()

        # Moldura branca fina: separa o cartão do display escuro por baixo.
        self.style.configure("VolumeBorder.TFrame", background=VOLUME_CARD.foreground)
        # Um estilo por estado, criados aqui UMA vez: o show() só troca o estilo
        # do widget. Reconfigurar estilos a cada toque faria o ttk refazer o
        # tema (<<ThemeChanged>>) sem necessidade.
        for name, colors in (("Volume", VOLUME_CARD), ("VolumeOff", VOLUME_CARD_UNAVAILABLE)):
            self.style.configure(f"{name}Card.TFrame", background=colors.background)
            self.style.configure(
                f"{name}Text.TLabel", font=("Segoe UI", font_size, "bold"),
                background=colors.background, foreground=colors.foreground,
            )
        self.style.configure("VolumeTrough.TFrame", background=VOLUME_TROUGH)
        self.style.configure("VolumeFill.TFrame", background=VOLUME_CARD.foreground)

        self.border = ttk.Frame(root, style="VolumeBorder.TFrame", padding=_BORDER_PX)
        self.card = ttk.Frame(
            self.border, style="VolumeCard.TFrame", padding=(font_size // 2, font_size // 3),
        )
        self.card.pack(fill="both", expand=True)
        self.card.columnconfigure(0, weight=1)

        self.label = ttk.Label(
            self.card, style="VolumeText.TLabel", anchor="center", width=-_MIN_TEXT_CHARS,
        )
        self.label.grid(row=0, column=0, sticky="ew")

        # Barra feita de dois frames (fundo + preenchimento por `place`): cores
        # exatas da paleta, sem depender do estilo de Progressbar do tema.
        self.trough = ttk.Frame(
            self.card, style="VolumeTrough.TFrame", height=max(12, font_size * 2 // 3),
        )
        self.trough.grid(row=1, column=0, sticky="ew", pady=(font_size // 4, 0))
        self.fill = ttk.Frame(self.trough, style="VolumeFill.TFrame")

        self.level: int | None = None

    @property
    def visible(self) -> bool:
        return bool(self.border.place_info())

    @property
    def text(self) -> str:
        return str(self.label.cget("text"))

    def show(self, level: int | None) -> None:
        """Mostra (ou atualiza) o cartão e reinicia o tempo para escondê-lo."""
        self.level = level
        self.label.configure(text=volume_indicator_text(level))
        if level is None:
            self._paint("VolumeOff")
            self.trough.grid_remove()
        else:
            self._paint("Volume")
            self.trough.grid()
            if level > 0:
                self.fill.place(x=0, y=0, relheight=1, relwidth=level / 100)
            else:
                self.fill.place_forget()

        self.border.place(in_=self.over, relx=0.5, rely=0.5, anchor="center")
        self.border.lift()
        self._cancel()
        self._hide_job = self.root.after(self.hide_after_ms, self.hide)

    def hide(self) -> None:
        self._hide_job = None
        self.border.place_forget()

    def stop(self) -> None:
        """Cancela o esconder pendente: a janela está a ser destruída (RF-09)."""
        self._cancel()

    def _cancel(self) -> None:
        if self._hide_job is None:
            return
        try:
            self.root.after_cancel(self._hide_job)
        except tk.TclError:
            pass  # janela já destruída: não há o que cancelar
        self._hide_job = None

    def _paint(self, name: str) -> None:
        self.card.configure(style=f"{name}Card.TFrame")
        self.label.configure(style=f"{name}Text.TLabel")
