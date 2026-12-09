# Mapeamento de Teclas — Calculadora Científica Acessível

> [!NOTE]
> Documento gerado a partir dos arquivos-fonte atualizados em 21/10/2026.
> Fontes: [`keypad_pinout.py`](file:///c:/Users/Administrator/TCC_Calculadora_Acessivel/software/hw_platform/keypad_pinout.py),
> [`keypad.py`](file:///c:/Users/Administrator/TCC_Calculadora_Acessivel/software/ui/shared/keypad.py),
> [`keypad_matrix.py`](file:///c:/Users/Administrator/TCC_Calculadora_Acessivel/software/hw_platform/keypad_matrix.py),
> [`app.py (HDMI)`](file:///c:/Users/Administrator/TCC_Calculadora_Acessivel/software/ui/hdmi/app.py).

---

## 1. Visão Geral da Matriz

A calculadora usa um teclado físico em **matriz 6 linhas × 7 colunas** (42 posições), conectado diretamente aos GPIOs do Raspberry Pi 4B (sem microcontrolador intermediário). Das 42 posições, **38 têm switch montado** e **4 estão vazias** (sem switch na PCB).

### Modificadores

| Modificador | Comportamento | Desativação |
|---|---|---|
| **Ctrl** | Toggle — ativa/desativa a cada pressão. Enquanto ativo, a próxima tecla dispara a **função Ctrl** (secundária). | Desativa automaticamente ao acionar qualquer tecla seguinte. |
| **Shift** | Toggle — ativa/desativa a cada pressão. Enquanto ativo, a próxima tecla dispara a **função Shift** (alternativa). | Desativa automaticamente ao acionar qualquer tecla seguinte. |
| **Ctrl + Shift** (ambos ativos) | Modo de **consulta**: ao pressionar uma tecla, a calculadora *anuncia por voz* as três funções (principal, Ctrl e Shift) sem executar nenhuma delas. | Nenhuma ação é executada; os modificadores permanecem ativos. |

---

## 2. Mapa Completo da Matriz (6×7)

A tabela abaixo mostra cada posição da grade com o switch (SW), coordenada (C#L#), keycap (texto impresso na tecla física) e as três funções possíveis.

### Linha 0 (L0) — Row0

| Coluna | SW | Coord | Keycap | Função Principal | Ctrl (Secundária) | Shift (Alternativa) | Anúncio por Voz |
|---|---|---|---|---|---|---|---|
| C0 | SW0 | C0L0 | `Pol` | `polar(` — Polar para retangular | `rect(` — Retangular para polar | — | "polar para retangular" / "retangular para polar" |
| C1 | SW1 | C1L0 | `x!` | `!` — Fatorial | — | — | "fatorial" |
| C2 | SW2 | C2L0 | `Pi` | `π` — Constante Pi | `e` — Número de Euler | — | "pi" / "é" |
| C3 | SW3 | C3L0 | `(` | `(` — Abre parênteses | — | — | "abre parênteses" |
| C4 | SW4 | C4L0 | `)` | `)` — Fecha parênteses | — | — | "fecha parênteses" |
| C5 | SW5 | C5L0 | `%` | `%` — Porcentagem | — | — | "porcento" |
| C6 | SW6 | C6L0 | `e` | `e` — Notação científica / Euler | — | — | "é" |

### Linha 1 (L1) — Row1

| Coluna | SW | Coord | Keycap | Função Principal | Ctrl (Secundária) | Shift (Alternativa) | Anúncio por Voz |
|---|---|---|---|---|---|---|---|
| C0 | SW7 | C0L1 | `sen` | `sen(` — Seno | `asin(` — Arco seno | — | "seno" / "arco seno" |
| C1 | SW8 | C1L1 | `cos` | `cos(` — Cosseno | `acos(` — Arco cosseno | — | "cosseno" / "arco cosseno" |
| C2 | — | C2L1 | *(vazia)* | *(sem switch)* | — | — | — |
| C3 | SW9 | C3L1 | `7` | `7` | — | — | "7" |
| C4 | SW10 | C4L1 | `8` | `8` | — | — | "8" |
| C5 | SW11 | C5L1 | `9` | `9` | — | — | "9" |
| C6 | SW12 | C6L1 | `/` | `/` — Divisão | — | — | "dividido por" |

### Linha 2 (L2) — Row2

| Coluna | SW | Coord | Keycap | Função Principal | Ctrl (Secundária) | Shift (Alternativa) | Anúncio por Voz |
|---|---|---|---|---|---|---|---|
| C0 | SW13 | C0L2 | `tan` | `tan(` — Tangente | `atan(` — Arco tangente | — | "tangente" / "arco tangente" |
| C1 | SW14 | C1L2 | `log` | `log(` — Logaritmo decimal | `ln(` — Logaritmo natural | `logbase(` — Log na base x | "logaritmo decimal" / "logaritmo natural" / "logaritmo na base x" |
| C2 | — | C2L2 | *(vazia)* | *(sem switch)* | — | — | — |
| C3 | SW15 | C3L2 | `4` | `4` | — | — | "4" |
| C4 | SW16 | C4L2 | `5` | `5` | — | — | "5" |
| C5 | SW17 | C5L2 | `6` | `6` | — | — | "6" |
| C6 | SW18 | C6L2 | `*` | `*` — Multiplicação | — | — | "vezes" |

### Linha 3 (L3) — Row3

| Coluna | SW | Coord | Keycap | Função Principal | Ctrl (Secundária) | Shift (Alternativa) | Anúncio por Voz |
|---|---|---|---|---|---|---|---|
| C0 | SW19 | C0L3 | `x^-1` | `inv(` — Inverso (1/x) | — | — | "inverso" |
| C1 | SW20 | C1L3 | `^` | `^` — Potência | — | — | "elevado a" |
| C2 | — | C2L3 | *(vazia)* | *(sem switch)* | — | — | — |
| C3 | SW21 | C3L3 | `1` | `1` | — | — | "1" |
| C4 | SW22 | C4L3 | `2` | `2` | — | — | "2" |
| C5 | SW23 | C5L3 | `3` | `3` | — | — | "3" |
| C6 | SW24 | C6L3 | `-` | `-` — Subtração | `VOL_DOWN` — Diminuir volume | — | "menos" / "diminuir volume" |

### Linha 4 (L4) — Row4

| Coluna | SW | Coord | Keycap | Função Principal | Ctrl (Secundária) | Shift (Alternativa) | Anúncio por Voz |
|---|---|---|---|---|---|---|---|
| C0 | SW25 | C0L4 | `?` | *(sem função)* | — | — | "Tecla sem função" |
| C1 | SW26 | C1L4 | `nCr` | `nCr(` — Combinação | `nPr(` — Permutação | — | "combinação" / "permutação" |
| C2 | SW27 | C2L4 | `√` | `sqrt(` — Raiz quadrada | — | — | "raiz quadrada" |
| C3 | SW28 | C3L4 | `0` | `0` | — | — | "0" |
| C4 | — | C4L4 | *(vazia)* | *(sem switch)* | — | — | — |
| C5 | SW29 | C5L4 | `,` | `.` — Ponto decimal ¹ | — | `,` — Vírgula (separador de argumentos) | "vírgula" / "ponto e vírgula" |
| C6 | SW30 | C6L4 | `+` | `+` — Adição | `VOL_UP` — Aumentar volume | — | "mais" / "aumentar volume" |

> ¹ O keycap da tecla física é `,` mas a função principal é `.` (ponto decimal). Com `Shift`, a tecla insere `,` para separar argumentos (ex.: `Pol(3,4)`).

### Linha 5 (L5) — Row5

| Coluna | SW | Coord | Keycap | Função Principal | Ctrl (Secundária) | Shift (Alternativa) | Anúncio por Voz |
|---|---|---|---|---|---|---|---|
| C0 | SW31 | C0L5 | `Ctrl` | Ctrl — Modificador | — | — | "controle ativo" / "controle desativado" |
| C1 | SW32 | C1L5 | `Shift` | Shift — Modificador | — | — | "shift ativo" / "shift desativado" |
| C2 | SW33 | C2L5 | `M` | `RAD/DEG` — Alterna graus/radianos | — | — | "alternância entre graus e radianos" |
| C3 | SW34 | C3L5 | `Ans` | `Ans` — Resposta anterior | `HISTORY` — Abre histórico | `SPEAK_EXPR` — Lê expressão atual | "resposta anterior" / "histórico" / "ler a expressão atual" |
| C4 | SW35 | C4L5 | `=` | `=` — Calcular | `RECALL` — Re-anuncia último resultado | `RECALL` — Re-anuncia último resultado | — |
| C5 | SW36 | C5L5 | `AC` | `AC` — Limpar tudo ² | `BLACKOUT` — Desligar/religar telas | — | "limpar tudo" / "desligar ou religar as telas" |
| C6 | SW37 | C6L5 | `Del` | `DEL` — Apagar último caractere | — | — | "apagar" |

> ² `AC` sozinho também **religa as telas** se estiverem apagadas pelo blackout (design D5), além de limpar a expressão. A notação científica `EXP` (×10ˣ) fica em **`Ctrl` + `e`** (SW6), não na linha L5.

---

## 3. Posições Vazias (sem switch na PCB)

| Coordenada | Posição na Grade |
|---|---|
| C2L1 | Coluna 2, Linha 1 |
| C2L2 | Coluna 2, Linha 2 |
| C2L3 | Coluna 2, Linha 3 |
| C4L4 | Coluna 4, Linha 4 |

> [!WARNING]
> Sinal detectado nestas coordenadas durante a varredura indica **curto-circuito ou ponte de solda** — nunca uma tecla válida.

---

## 4. Resumo dos Atalhos de Sistema

| Atalho | Teclas | Ação | Token |
|---|---|---|---|
| **Histórico** | Ctrl + Ans | Anuncia o histórico de operações por voz | `HISTORY` |
| **Ler expressão** | Shift + Ans | Lê em voz alta a expressão na linha de cálculo | `SPEAK_EXPR` |
| **Última resposta** | Ctrl + `=` / Shift + `=` | Re-anuncia o último resultado sem recalcular | `RECALL` |
| **Volume +** | Ctrl + `+` | Aumenta o volume do sistema (ALSA) em 10% | `VOL_UP` |
| **Volume −** | Ctrl + `-` | Diminui o volume do sistema (ALSA) em 10% | `VOL_DOWN` |
| **Blackout** | Ctrl + AC | Liga/desliga todas as telas | `BLACKOUT` |
| **Religar telas** | AC (sozinho, com telas apagadas) | Religa as telas e limpa a expressão | — |
| **DEG/RAD** | tecla `M` | Alterna modo graus/radianos | `RAD/DEG` |

---

## 5. Diagrama Visual da Matriz

```
        C0          C1          C2          C3       C4       C5       C6
       ─────────────────────────────────────────────────────────────────────
  L0 │  Pol        x!          Pi         (        )        %        e    │
       │  SW0        SW1         SW2        SW3      SW4      SW5      SW6  │
       ─────────────────────────────────────────────────────────────────────
  L1 │  sen        cos        [VAZIA]     7        8        9        /    │
       │  SW7        SW8                    SW9      SW10     SW11     SW12 │
       ─────────────────────────────────────────────────────────────────────
  L2 │  tan        log        [VAZIA]     4        5        6        *    │
       │  SW13       SW14                   SW15     SW16     SW17     SW18 │
       ─────────────────────────────────────────────────────────────────────
  L3 │  x⁻¹        ^          [VAZIA]     1        2        3        -    │
       │  SW19       SW20                   SW21     SW22     SW23     SW24 │
       ─────────────────────────────────────────────────────────────────────
  L4 │  ?          nCr         √          0       [VAZIA]   ,        +    │
       │  SW25       SW26        SW27       SW28              SW29     SW30 │
       ─────────────────────────────────────────────────────────────────────
  L5 │  Ctrl       Shift       M          Ans      =        AC       DEL  │
       │  SW31       SW32        SW33       SW34     SW35     SW36     SW37 │
       ─────────────────────────────────────────────────────────────────────
```

---

## 6. Pinagem GPIO (Raspberry Pi 4B — header J8)

### Colunas (saídas, ativas em HIGH uma por vez)

| Linha Lógica | Net (KiCad) | GPIO BCM | Pino J8 | Cor do Fio |
|---|---|---|---|---|
| C0 | Col0 | 26 | 37 | Laranja |
| C1 | Col1 | 19 | 35 | Roxo |
| C2 | Col2 | 13 | 33 | Azul |
| C3 | Col3 | 21 | 40 | Preto c/ final azul |
| C4 | Col4 | 20 | 38 | Vermelho |
| C5 | Col5 | 15 | 10 | Marrom |
| C6 | Col6 | 14 | 8 | Laranja |

### Linhas (entradas com pull-down)

| Linha Lógica | Net (KiCad) | GPIO BCM | Pino J8 | Cor do Fio |
|---|---|---|---|---|
| L0 | Row0 | 10 | 19 | Verde |
| L1 | Row1 | 9 | 21 | Branco |
| L2 | Row2 | 11 | 23 | Roxo |
| L3 | Row3 | 17 | 11 | Roxo |
| L4 | Row4 | 27 | 13 | Amarelo |
| L5 | Row5 | 22 | 15 | Verde |

> [!IMPORTANT]
> GPIO2/GPIO3 (pinos 3/5) estão **fora da matriz de propósito** — são o I2C1 reservado ao UPS HAT (endereço 0x42), e possuem pull-ups de 1,8 kΩ soldados na placa que não podem ser desligados por software.

### Conflitos com Periféricos

Os GPIOs a seguir são compartilhados com funções alternativas do SoC. Enquanto as interfaces correspondentes estiverem **desligadas** no boot (via `usercfg.txt`), funcionam como GPIO normal:

| GPIO BCM | Função Alternativa |
|---|---|
| 14 | UART0 TXD |
| 15 | UART0 RXD |
| 11 | SPI0 SCLK |
| 9 | SPI0 MISO |
| 10 | SPI0 MOSI |
| 17 | SPI1 CE1 (ALT) |

---

## 7. Mapeamento Keycap ↔ Rótulo na Tela

Algumas teclas físicas diferem do rótulo exibido no software:

| Keycap (tecla física) | Rótulo na Tela | Motivo |
|---|---|---|
| `x^-1` | `x⁻¹` | Superscript Unicode para legibilidade |
| `Del` | `DEL` | Padronização em caixa alta |
| `,` | `.` | Função principal é `.` (decimal); `,` é a função Shift (separador de argumentos) |
| `M` | `DR` / RAD/DEG | Tecla dedicada à alternância graus/radianos |

---

## 8. Correspondência Teclado PC (Desenvolvimento)

Para testes sem o hardware, o teclado do PC mapeia as seguintes teclas:

| Tecla PC | Token da Calculadora |
|---|---|
| `0`–`9` | Dígitos diretos |
| `a` / `A` | `Ans` |
| `x` / `X` / `*` | `*` (multiplicação) |
| `/` | `/` (divisão) |
| `+` | `+` (adição) |
| `-` | `-` (subtração) |
| `^` | `^` (potência) |
| `.` | `.` (ponto decimal) |
| `,` | `,` (vírgula) |
| `(` | `(` (abre parênteses) |
| `)` | `)` (fecha parênteses) |
| `Enter` | `=` (calcular) |
| `Backspace` | `DEL` (apagar) |
| `Escape` | `AC` (limpar) |
| `Ctrl_L` / `Ctrl_R` | `Ctrl` (modificador) |
| `Shift_L` / `Shift_R` | `Shift` (modificador) |

---

## 9. Parâmetros da Varredura

| Parâmetro | Valor | Descrição |
|---|---|---|
| `SETTLE_S` | 1 ms | Espera após ativar coluna, antes de ler linhas |
| `DEBOUNCE_S` | 20 ms | Tempo que um estado novo deve durar para contar |
| `SWEEP_PAUSE_S` | 2 ms | Pausa entre varreduras (~100 varreduras/s) |
| `POLL_INTERVAL_MS` | 10 ms | Intervalo de drenagem da fila no Tk |

> [!TIP]
> A polaridade da varredura é: coluna ativa em **HIGH**, linhas com **pull-down**. Um diodo 1N4148 em série com cada switch previne ghosting em pressionamentos simultâneos.
