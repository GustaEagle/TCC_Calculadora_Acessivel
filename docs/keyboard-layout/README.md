# Layout de teclado (Keyboard Layout Editor)

Este diretório contém os ficheiros do layout visual do teclado:

| Ficheiro | O que é |
| -------- | ------- |
| [mapa-keycaps.jpg](mapa-keycaps.jpg) | **Mapa das keycaps** (JPG): grade 6×7 com coluna/linha, GPIO, pino J8 e `SW#`. L5 = `Ctrl` · `Shift` · `M`. A tecla C5L4 é `.`. |
| [mapa-teclado.html](mapa-teclado.html) | **Mapa interativo das 38 teclas** — abre por duplo-clique no navegador. Grade 6×7 com seletor de camada (sozinha / `Ctrl` / `Shift`), clique numa tecla para ver `SW#`, coordenada `C#L#`, as três funções e o nome que a **voz** anuncia. A linha L5 segue `Ctrl`, `Shift`, `M` (`M` = RAD/DEG). |
| [keyboard-layout.json](keyboard-layout.json) | Layout **visual** no formato do [Keyboard Layout Editor](https://www.keyboard-layout-editor.com/) (KLE), para desenhar/imprimir a disposição física. |

> O `mapa-teclado.html` reúne as posições de
> [`keypad_pinout.py`](../../software/hw_platform/keypad_pinout.py) e as funções de
> [`keypad.py`](../../software/ui/shared/keypad.py). As legendas seguem o layout de
> produto (`Ctrl`, `Shift`, `M` e a tecla `.`), não os nomes antigos ainda gravados
> no código (`exp`, `Shift` e `,`). Os dados estão no array `KEYS` no fim do
> ficheiro. A referência em texto é
> [`docs/guias/teclado-matriz.md`](../guias/teclado-matriz.md).

---

## Sobre o ficheiro KLE

### Como abrir ou editar

1. Abra [keyboard-layout-editor.com](https://www.keyboard-layout-editor.com/).
2. Menu **Raw data** (painel lateral) ou **Upload JSON** / importação equivalente.
3. Carregue o ficheiro `keyboard-layout.json` desta pasta.
4. Para guardar alterações: **Download JSON** no KLE e substitua o ficheiro no repositório (ou guarde com novo nome e atualize este README).

### Formato

O KLE usa um **array de linhas**; cada linha é um array de teclas. Cada tecla pode ser:

- uma **cadeia de texto** (legenda visível), ou
- um **objeto** com propriedades como `w` (largura em unidades de tecla), `h` (altura), `x` / `y` (posição em grelha), etc.

Documentação informal da sintaxe: painel **Raw data** do próprio site e [repositório do projeto no GitHub](https://github.com/ijprest/keyboard-layout-editor) (licença e código).

### Pinagem (GPIO)

A ligação da matriz **6×7** aos pinos do Raspberry Pi está em [raspberry-pi-4b/pinout.md §6](../raspberry-pi-4b/pinout.md#6-matriz-do-teclado-67--atribuição-de-gpio) (linhas, colunas, cor de fio e conflitos de periférico), com a fonte em código em [`software/hw_platform/keypad_pinout.py`](../../software/hw_platform/keypad_pinout.py). Este layout KLE descreve as **legendas**; o pinout descreve os **fios**.

## Relação com o projeto

Este layout descreve a **grelha de teclas da calculadora científica** (funções tipo `sen`, `cos`, `tan`, `log`, `π`, `Ans`, `Shift`, etc.) para:

- documentação visual do teclado;
- ferramentas que importem JSON do KLE (por exemplo fluxos **KiCad** com plugins que aceitem este formato — confirme sempre o caminho do ficheiro nas preferências do plugin).

## Ficheiros

| Ficheiro | Descrição |
| -------- | ----------- |
| `mapa-keycaps.jpg` | Mapa estático keycap ↔ GPIO (layout de produto atualizado). |
| `mapa-teclado.html` | Mapa interativo das 38 teclas e das suas funções. |
| `keyboard-layout.json` | Dados crus do layout (export KLE). |
