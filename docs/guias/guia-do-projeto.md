# Guia do projeto — Calculadora científica acessível (TCC)

Visão geral para quem entra no repositório: o que é o produto, como a documentação e o código se organizam, e por onde começar.

Normativo de requisitos: [PRD.md](../produto/PRD.md).  
Uso diário do aparelho: [guia-do-usuario.md](guia-do-usuario.md).

---

## 1. O produto em uma frase

Calculadora científica **acessível** (voz + teclado físico), em **Raspberry Pi 4B**, com LCD Waveshare 4,3", UPS HAT, monitor HDMI opcional e matriz de teclado 6×7 ligada direto ao GPIO.

Equipe: Gustavo, João, Yuri.

---

## 2. Objetivos e personas

- Operar sem depender só da tela (RF de acessibilidade / áudio contínuo).
- Manter um catálogo científico definido no TCC/PRD (trigono, logs, potências, combinações, conversões polar/retangular, etc.).
- Uma lógica de cálculo partilhada; interfaces (LCD, HDMI, áudio) só consomem estado.

Personas resumidas: cegueira total, visão parcial, professores/familiares no monitor, uso com bateria UPS.

---

## 3. Arquitetura (camadas)

| Camada | Pasta | Papel |
| ------ | ----- | ----- |
| Entrada | `software/app.py` | Escolhe LCD / HDMI / só áudio |
| Motor | `software/core/` | Expressão, avaliação, histórico, modo DEG/RAD |
| UI | `software/ui/lcd`, `hdmi`, `shared/` | Telas Tk e catálogo de teclas |
| Acessibilidade | `software/accessibility/` | TTS (Piper), alertas de bateria |
| Hardware | `software/hw_platform/` | Matriz GPIO, UPS, vídeo |
| Sistema | `system/` | Imagem SO / arranque kiosk |
| PCB | `hardware/pcb/` | KiCad da matriz e placa |
| Docs | `docs/` | PRD, guias, pinout, layout |

Contrato do teclado físico:

- Posições / keycaps / GPIO → `software/hw_platform/keypad_pinout.py`
- Funções principal / Ctrl / Shift → `software/ui/shared/keypad.py`
- Referência humana → [teclado-matriz.md](teclado-matriz.md)

---

## 4. Documentação por pergunta

| Pergunta | Pasta / documento |
| -------- | ----------------- |
| O que o produto deve fazer? | [produto/PRD.md](../produto/PRD.md) |
| Como o usuário opera? | [guia-do-usuario.md](guia-do-usuario.md), [teclado-matriz.md](teclado-matriz.md) |
| Como a equipe trabalha? | [desenvolvimento/](../desenvolvimento/) |
| Como montar / arrancar no Pi? | [build-img-linux.md](build-img-linux.md), [waveshare/](../waveshare/) |
| Qual GPIO é qual? | [raspberry-pi-4b/pinout.md](../raspberry-pi-4b/pinout.md) |
| Como é o layout visual? | [keyboard-layout/](../keyboard-layout/) |
| O que já foi testado? | [testes/](../testes/) |

Índice completo: [docs/README.md](../README.md).

---

## 5. Teclado — decisões de produto (resumo)

- Matriz **6×7**, 38 switches, 4 posições vazias (`C2L1`, `C2L2`, `C2L3`, `C4L4`).
- Linha L5 física: **`Ctrl` · `Shift` · `M` · `Ans` · `=` · `AC` · `Del`**.
- **`M`** = RAD ↔ DEG; **`/`** só divide.
- Tecla `.` (C5L4): sozinha insere o ponto decimal; `Shift` insere `,` (separador de argumentos).
- `Ctrl` / `Shift` / `?` são **toggles** (não se seguram duas teclas).
- `EXP` (×10ˣ) = `Ctrl` + `e`; não há tecla `exp` na L5.

Mapa colorido keycap ↔ GPIO: [mapa-keycaps.jpg](../keyboard-layout/mapa-keycaps.jpg).  
Export KLE: [keyboard-layout.json](../keyboard-layout/keyboard-layout.json).

> A documentação de produto descreve este layout. Se o código ainda divergir, alinhar `keypad_pinout.py` / `keypad.py` ao documento — não o contrário sem decisão explícita.

---

## 6. Como começar a desenvolver

1. Ler [PRD.md](../produto/PRD.md) §1 e §5 (escopo).
2. Ver [CONTEXT.md](../desenvolvimento/CONTEXT.md) e [Sprints.md](../desenvolvimento/Sprints.md).
3. Seguir [GITHUB_WORKFLOW.md](../desenvolvimento/GITHUB_WORKFLOW.md) (branches / PRs).
4. Instalar e correr:

```bash
python -m pip install -r software/requirements.txt
python software/app.py
# ou: --force-mode hdmi | lcd | audio
```

5. Testes: `make check` ou `python -m unittest discover -s software/tests -t .`.
6. Bring-up do teclado no Pi: `python3 software/tools/keypad_bringup.py`.

Teclado de PC (só desenvolvimento): [comandos-teclado.md](comandos-teclado.md).

---

## 7. Regras práticas da equipe

- Commits em inglês (Conventional Commits); **sem** `Co-Authored-By` de ferramentas de IA.
- Commit / push / PR **só quando pedidos**.
- Mudança de escopo: primeiro PRD (e cronograma se couber), depois código.
- Não apagar o repositório.

---

## 8. Mapa rápido do repositório

```
software/     motor, UI, acessibilidade, GPIO, testes
hardware/     PCB KiCad
system/       imagem e arranque
docs/         produto, guias, desenvolvimento, hardware ref.
cronograma/   linha do tempo académica
openspec/     propostas e specs de mudança
```

Detalhe: [REPO_STRUCTURE.md](../desenvolvimento/REPO_STRUCTURE.md).
