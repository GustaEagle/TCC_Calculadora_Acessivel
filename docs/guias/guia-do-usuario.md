# Guia do usuário — Calculadora científica acessível

Como usar a calculadora no dia a dia. Linguagem direta, sem detalhes de hardware ou código.

Para o mapa completo de cada tecla (posição elétrica, GPIO, diagnóstico), use [teclado-matriz.md](teclado-matriz.md). Para consulta rápida das teclas: [teclas-resumo.md](teclas-resumo.md).

---

## 1. O que é este aparelho

É uma **calculadora científica** pensada para quem precisa de **voz** e de um **teclado físico** claro. Ela:

- anuncia teclas, expressão e resultado por áudio;
- funciona com o painel LCD integrado ou com um monitor HDMI;
- permite **apagar as telas** e continuar calculando só com a voz;
- avisa quando a bateria (UPS) está baixa.

A entrada oficial é o **teclado físico** da calculadora (não um teclado de PC).

---

## 2. Antes de calcular

1. Ligue o aparelho e aguarde a interface (LCD ou monitor).
2. Confirme o modo angular no topo da tela: **DEG** (graus) ou **RAD** (radianos).
3. Se não souber o que uma tecla faz, use a tecla **`?`** (ver §6).

---

## 3. Como digitar (Ctrl e Shift)

`Ctrl` e `Shift` **não se seguram**. São interruptor:

1. Pressione `Ctrl` (ou `Shift`) — a voz confirma e o indicador acende.
2. Solte e pressione a tecla seguinte — sai a função alternativa.
3. O modificador desliga sozinho depois de usado.

Pressionar o mesmo modificador de novo cancela. Se a tecla seguinte **não tiver** função para aquele modificador, ela age normalmente e o modificador **continua ligado**.

---

## 4. Layout do teclado

```
        C0      C1      C2      C3      C4      C5      C6
  L0   Pol      x!      Pi       (       )       %       e
  L1   sen     cos       ·       7       8       9       /
  L2   tan     log       ·       4       5       6       *
  L3  x⁻¹       ^        ·       1       2       3       -
  L4     ?     nCr       √       0       ·       ,       +
  L5  Ctrl    Shift      M     Ans       =      AC     Del
```

- **`M`** — alterna graus ↔ radianos (única tecla para isso).
- **`/`** — só divisão.
- Tecla **`,`** — sozinha insere o **ponto decimal** (`.`); com `Shift`, a **vírgula** que separa argumentos.

Mapa visual com cores de fio e GPIO: [mapa-keycaps.png](../keyboard-layout/mapa-keycaps.png).

---

## 5. Operações do dia a dia

| Quero | Faço |
| ----- | ---- |
| Somar, subtrair, multiplicar, dividir | Digite os números e `+` `-` `*` `/`, depois `=` |
| Potência | `2` `^` `3` `=` |
| Seno / cosseno / tangente | `sen` / `cos` / `tan`, o ângulo, `)` se precisar, `=` |
| Arco-seno (e similares) | `Ctrl`, depois `sen` (idem para `cos` / `tan`) |
| Log decimal / natural | `log` · ou `Ctrl` + `log` para `ln` |
| Raiz | `√`, o número, `=` |
| Inverso (1/x) | `x⁻¹` |
| Pi ou Euler | `Pi` · ou `e` |
| Notação científica (×10ˣ) | número, `Ctrl`, `e`, expoente — ex.: `3` `Ctrl` `e` `8` |
| Combinar / permutar | `5` `nCr` `2` `=` · ou `Ctrl` + `nCr` para `nPr` |
| Polar / retangular | `Pol` … · ou `Ctrl` + `Pol` para `Rec`; use `Shift` + `,` entre os dois valores |
| Limpar tudo | `AC` |
| Apagar o último item | `Del` |
| Usar a resposta anterior | `Ans` |
| Ver / ouvir o histórico | `Ctrl`, depois `Ans` |
| Relê o último resultado | `Ctrl` (ou `Shift`), depois `=` |
| Ler a expressão atual | `Shift`, depois `Ans` |
| Volume da voz | `Ctrl` + `+` ou `Ctrl` + `-` |
| Apagar / religar as telas | `Ctrl`, depois `AC` |

Depois de um `=` bem-sucedido: um **operador** continua a conta a partir do resultado; um **dígito ou função** começa uma expressão nova.

---

## 6. A tecla `?` (consulta)

1. Pressione `?` — a voz diz «Ajuda. Pressione uma tecla.»
2. Pressione qualquer tecla — a voz descreve as três funções dela **sem executar**.
3. O modo desliga sozinho. `?` de novo cancela.

Use isto para descobrir atalhos sem olhar para a tela.

---

## 7. Telas e áudio

- Com monitor HDMI ligado, a interface grande tem prioridade; senão, usa-se o LCD.
- A **voz** continua ativa em qualquer modo de vídeo.
- `Ctrl` + `AC` apaga **todas** as telas (economiza bateria e privacidade). A calculadora segue funcionando.
- Se as telas estiverem apagadas, **`AC` sozinho** religa e depois limpa a expressão.

---

## 8. Dicas rápidas

- Decimais: a tecla `,` sozinha = ponto decimal na expressão; a voz diz «vírgula».
- Separar argumentos de `Pol` / `Rec`: `Shift` + `,`.
- Funções com `(` anunciam «abre parênteses»; feche com `)` quando fizer sentido.
- `nCr` / `nPr` ficam **entre** os números (`5 nCr 2`), sem vírgula.
- Erros e avisos têm código (ex.: `ERR-001`) e são falados em voz alta.

---

## 9. Onde aprofundar

| Preciso de… | Documento |
| ----------- | --------- |
| Catálogo completo das 38 teclas | [teclado-matriz.md](teclado-matriz.md) |
| Folha de consulta | [teclas-resumo.md](teclas-resumo.md) |
| Visão do projeto / repositório | [guia-do-projeto.md](guia-do-projeto.md) |
| Layout visual (KLE) | [../keyboard-layout/README.md](../keyboard-layout/README.md) |
