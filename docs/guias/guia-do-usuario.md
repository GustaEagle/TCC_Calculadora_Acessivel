# Guia do usuário — Calculadora científica acessível

Como usar a calculadora no dia a dia. Esta é a versão em texto do [manual ilustrado em PNG](manual-de-uso.png), também disponível em [SVG vetorial](manual-de-uso.svg).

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

1. Ligue o aparelho e aguarde a interface aparecer no LCD integrado ou no monitor HDMI, que tem prioridade quando conectado.
2. Confira o modo angular antes de usar funções como seno ou conversões de coordenadas: **DEG** (graus) ou **RAD** (radianos). Pressione `M` para alternar; a voz confirma o modo selecionado.
3. Se não souber o que uma tecla faz, use a tecla **`?`** (ver §6).

---

## 3. Como digitar (Ctrl e Shift)

Pressione uma tecla de cada vez. A função principal sai ao pressionar a tecla sozinha. Use `Ctrl` para a função secundária ou `Shift` para a terciária, quando a tecla tiver essa alternativa:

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
  L4     ?     nCr       √       0       ·       .       +
  L5  Ctrl    Shift      M     Ans       =      AC     Del
```

- **`M`** — tecla dedicada para alternar graus ↔ radianos.
- **`/`** — pressionada sozinha, insere o operador de divisão.
- Tecla **`.`** — sozinha insere o **ponto decimal**; com `Shift`, a **vírgula** que separa argumentos.

As quatro posições marcadas com `·` não têm tecla. As funções científicas ficam principalmente à esquerda; números e operadores básicos, à direita. Se o teclado tiver as legendas antigas `exp` e `Shift` nas duas posições logo após `Ctrl`, siga as posições do mapa: a primeira é `Shift` e a segunda é `M`.

Mapa de montagem com cores dos fios: [mapa-keycaps.jpg](../keyboard-layout/mapa-keycaps.jpg).

---

## 5. Operações do dia a dia

| Quero | Faço |
| ----- | ---- |
| Somar, subtrair, multiplicar, dividir | Digite os números e `+` `-` `*` `/`, depois `=` |
| Potência | `2` `^` `3` `=` |
| Seno / cosseno / tangente | `sen` / `cos` / `tan`, o ângulo, `)` se precisar, `=` |
| Arco-seno (e similares) | `Ctrl`, depois `sen` (idem para `cos` / `tan`) |
| Log decimal / natural / em outra base | `log` · `Ctrl` e depois `log` para `ln` · `Shift` e depois `log` para escolher a base |
| Raiz | `√`, o número, `=` |
| Inverso (1/x) | `x⁻¹` |
| Pi ou Euler | `Pi` insere π; `e` ou `Ctrl` e depois `Pi` insere o número de Euler |
| Notação científica (×10ˣ) | número, `Ctrl`, `e`, expoente, `)` e `=` — ex.: `3` `Ctrl` `e` `8` `)` `=` |
| Combinar / permutar | `5` `nCr` `2` `=` · ou `Ctrl` + `nCr` para `nPr` |
| Polar / retangular | `Pol` … · ou `Ctrl` + `Pol` para `Rec`; use `Shift` + `.` entre os dois valores |
| Limpar a expressão e o resultado exibido | `AC` |
| Apagar o último item | `Del` |
| Usar a resposta anterior | `Ans` |
| Ver / ouvir o histórico | `Ctrl`, depois `Ans` |
| Relê o último resultado | `Ctrl` (ou `Shift`), depois `=` |
| Ler a expressão atual | `Shift`, depois `Ans` |
| Volume da voz | `Ctrl` + `+` ou `Ctrl` + `-` |
| Apagar / religar as telas | `Ctrl`, depois `AC` |

Depois de um `=` bem-sucedido: um **operador** continua a conta a partir do resultado; um **dígito ou função** começa uma expressão nova.

### Seis contas para experimentar

Comece cada exemplo com `AC`. Pressione e solte cada tecla na ordem indicada.

1. **Soma com decimal:** `1` → `.` → `5` → `+` → `2` → `=`. Resultado: **3,5** (a tela usa ponto para o decimal).
2. **Seno de 30 graus:** confira se o modo é **DEG**. Pressione `sen` → `3` → `0` → `)` → `=`. Resultado: **0,5**.
3. **Logaritmo de 8 na base 2:** `Shift` → `log` → `2` → `Shift` → `.` → `8` → `)` → `=`. Resultado: **3**.
4. **Combinação de 5, dois a dois:** `5` → `nCr` → `2` → `=`. Resultado: **10**.
5. **Notação científica (3 × 10⁸):** `3` → `Ctrl` → `e` → `8` → `)` → `=`. Resultado: **300 000 000**.
6. **Conversão de (3, 4) para polar:** confira se o modo é **DEG**. Pressione `Pol` → `3` → `Shift` → `.` → `4` → `)` → `=`. Resultado: **raio 5 e ângulo de aproximadamente 53,13°**.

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
- Pressione `Ctrl` e depois `AC` para apagar **todas** as telas. O teclado e a voz continuam ativos, e a expressão é preservada. Repita o atalho para religar as telas sem limpar a expressão.
- Se as telas estiverem apagadas, **`AC` sozinho** religa e depois limpa a expressão.

---

## 8. Dicas rápidas

- Decimais: a tecla `.` sozinha insere o ponto decimal na expressão; a voz diz «vírgula».
- Para separar argumentos de `Pol`, `Rec` ou do logaritmo em outra base, pressione `Shift` e depois `.`. A voz chama essa vírgula de «ponto e vírgula» para distingui-la do decimal.
- Funções com `(` anunciam «abre parênteses»; feche com `)` quando fizer sentido.
- `nCr` / `nPr` ficam **entre** os números (`5 nCr 2`), sem vírgula.
- A voz avisa quando a bateria está baixa e anuncia os erros de cálculo (ex.: `ERR-001`). Use `Del` ou `AC` para corrigir a entrada.

---

## 9. Onde aprofundar

| Preciso de… | Documento |
| ----------- | --------- |
| Catálogo completo das 38 teclas | [teclado-matriz.md](teclado-matriz.md) |
| Folha de consulta | [teclas-resumo.md](teclas-resumo.md) |
| Visão do projeto / repositório | [guia-do-projeto.md](guia-do-projeto.md) |
| Layout visual (KLE) | [../keyboard-layout/README.md](../keyboard-layout/README.md) |
