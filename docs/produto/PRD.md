# Documento de requisitos de produto (PRD)

**Projeto:** calculadora científica acessível (hardware + software embarcado)  
**Versão do documento:** 1.9
**Status:** rascunho iterativo — evoluir junto ao TCC e à implementação  
**Referências:** `TCC.txt` (texto legado de materiais/métodos e escopo de funções); `prompt-prd-raspberry.md` (briefing original, não versionado); planejamento temporal em [cronograma/cronograma.md](../../cronograma/cronograma.md); fluxo Git e equipe em [desenvolvimento/GITHUB_WORKFLOW.md](../desenvolvimento/GITHUB_WORKFLOW.md); backlog operacional em [desenvolvimento/Sprints.md](../desenvolvimento/Sprints.md); memória de sessão em [desenvolvimento/CONTEXT.md](../desenvolvimento/CONTEXT.md); índice de documentação em [docs/README.md](../README.md); mapa de pastas do repositório em [desenvolvimento/REPO_STRUCTURE.md](../desenvolvimento/REPO_STRUCTURE.md); Waveshare (notas + CAD) em [waveshare/README.md](../waveshare/README.md); GPIO do Pi 4 em [raspberry-pi-4b/README.md](../raspberry-pi-4b/README.md).

---

## 1. Resumo executivo

O produto é uma **calculadora científica** com ênfase em **acessibilidade** (feedback por voz e operação sem dependência exclusiva da tela), executada em um **Raspberry Pi 4B** integrado a teclado físico, alimentação com **UPS HAT**, **painel LCD 4,3" Waveshare** e suporte a **monitor externo via HDMI**. O núcleo de **operações matemáticas** permanece o já definido no projeto acadêmico (catálogo na seção 5).

---

## 2. Relação com o material legado (`TCC.txt`)

O arquivo `TCC.txt` acompanha o trabalho acadêmico (incluindo **materiais, métodos** e o **catálogo de funções** da seção 2.5), mas **não descreve mais a arquitetura vigente** do produto. Este PRD trata apenas da calculadora baseada em **Raspberry Pi 4B**, **periféricos Waveshare** (UPS HAT + LCD 4,3"), **segunda saída HDMI** para monitor, **switches hotswap**, **PCI em fenolite dupla face 15×15 cm** (KiCad + percloreto de ferro) e do **comportamento de software** previsto aqui. A redação formal do TCC (normas, figuras, metodologia) evolui em paralelo.

---

## 3. Objetivos e modos de uso

### 3.1 Objetivos

- Fixar **baseline de hardware** e **escopo de funções** da calculadora (seção 5).
- Orientar o desenvolvimento de **software** em camadas (lógica de cálculo, interfaces visuais, áudio) sem fechar, nesta versão, cada detalhe de implementação.

### Modos de uso (visão do produto)

1. **LCD integrado** — quando apenas o painel HDMI do LCD for o contexto de saída previsto (ver seção 7), a interface adequada ao LCD é exibida nele.
2. **Monitor HDMI** — quando um monitor externo estiver disponível e reconhecido pelo sistema, a interface pensada para **maior tela** é usada no monitor (prioridade sobre o LCD quando ambos estão presentes).
3. **Áudio em paralelo** — o **áudio de feedback** (entradas na calculadora e respostas) deve permanecer **ativo de forma contínua** em segundo plano, alinhado às ações do usuário e aos resultados, para apoiar **acessibilidade** e uso com fone, **independentemente** de qual saída de vídeo estiver ativa no momento.

---

## 4. Personas e casos de uso (resumo)

| Persona / situação | Necessidade principal |
| ------------------ | --------------------- |
| **Usuários com cegueira total (100%)** | Operar com **áudio claro e contínuo** (teclas, expressão e resultado); vídeo é opcional ou indisponível conforme o contexto. |
| **Usuários com visão parcial (ex.: ~50%)** | Combinar **contraste e layout** na tela ativa (LCD ou monitor) com **reforço por voz** para reduzir erro de leitura. |
| **Professores** que acompanham alunos | Enxergar a mesma saída visual em **monitor** quando conectado, para orientar aula ou avaliação sem depender só do LCD do dispositivo. |
| **Familiares** que apoiam o uso em casa | Idem: **monitor HDMI** facilita ver o que está sendo digitado e o resultado, ao lado do feedback auditivo. |
| Uso com variação de energia | **UPS HAT** para continuidade elétrica; **avisos** (ex.: TTS com bateria baixa) quando a leitura da HAT estiver integrada; **sem** persistência obrigatória de sessão após encerramento. |

---

## 5. Escopo matemático (catálogo de funções)

Conforme a seção **2.5 — Recursos disponíveis** de `TCC.txt`, o produto deve suportar pelo menos:

### Funções trigonométricas

- **Seno** (`sen`)
  - **Arco-seno** (`sen⁻¹`)

- **Cosseno** (`cos`)
  - **Arco-cosseno** (`cos⁻¹`)

- **Tangente** (`tan`)
  - **Arco-tangente** (`tan⁻¹`)

---

### Funções logarítmicas

- **Logaritmo decimal** (`log`)
  - **Logaritmo natural** (`ln`)
- **Logaritmo em outra base** (`logbase`), alternativa de `Shift` da tecla `log`

---

### Constantes matemáticas

- Constante de Euler (`e`)
- Constante pi (`π`)

---

### Operações algébricas

- Exponenciação (`xʸ` ou `^`)
- Raiz quadrada (`√`)
- Inversão de valor (`x⁻¹`)
- Fatorial (`x!`)

---

### Operações combinatórias

- **Combinação** (`nCr`)
  - **Permutação** (`nPr`)

---

### Conversões de coordenadas

- Conversão coordenada **retangular → polar** (`Pol(x, y)` → `(r, ângulo)`)
  - Conversão coordenada **polar → retangular** (`Rec(r, ângulo)` → `(x, y)`)

> **Sentido de cada tecla** (convenção das calculadoras científicas): o nome diz
> o **destino** da conversão. Ambas devolvem **os dois valores**, exibidos em
> duas linhas. Registado aqui porque a ambiguidade do sentido produziu
> resultados errados no teste em hardware.

> **Números complexos (avaliação da T08):** o catálogo lista apenas as
> **conversões** de coordenadas, já implementadas. Aritmética complexa (o literal
> `i`, soma e produto de complexos, módulo, argumento, conjugado) seria um
> conjunto de **funções novas**, e fica fora do escopo. Só deve abrir-se uma
> mudança para ela se o TCC rever esta seção.

> **Nota sobre a tecla `EXP`:** é entrada de **notação científica**
> (`3 EXP 8` = 3×10⁸), ou seja notação de entrada de número, e **não** uma
> função nova do catálogo. A exponencial de base *e* continua a ser a
> exponenciação já listada acima (`e` `^` `x`).

---

### Controle e manipulação de entrada

- Operador deletar (`DEL`)
- Limpar / retornar ao valor anterior (`AC`)
- Resposta anterior (`Ans`)

---

### Estrutura de expressão

- Parênteses de agrupamento:
  - `(`
  - `)`

- Separadores numéricos, ambos na tecla `.` (C5L4):
  - Ponto decimal (`.`), função principal
  - Vírgula (`,`), função de `Shift`, para separar argumentos

---

### Operações aritméticas básicas

- Soma (`+`)
- Subtração (`−`)
- Multiplicação (`×`)
- Divisão (`÷`)
- Porcentagem (`%`). A tecla faz parte do produto. O resultado de uma porcentagem depois de soma ou subtração (`50+10%`, hoje 50,1) permanece em aberto até a equipe fixar a calculadora de referência.

---

**Requisito:** a **lógica de cálculo** do sistema deve produzir resultados **consistentes** com esse catálogo; regras de precedência, formato numérico e tratamento de erros seguem a **seção 13** (códigos e feedback). Definições formais de cada função (domínio no plano real, convenções de ângulo graus/radianos se aplicável) permanecem **alinhadas ao texto acadêmico** em `TCC.txt` §2.5 — não é necessário repetir no PRD uma especificação matemática longa, desde que o comportamento implementado seja o mesmo.

Funções descritas em níveis aninhados são a alternativa de `Ctrl` da mesma tecla. A alternativa de `Shift`, quando existe, está nomeada no próprio item.
### 5.1 Quanto detalhar a seção 5 (sem fugir do escopo)

| Abordagem | Quando usar |
| --------- | ----------- |
| **Manter o catálogo como lista** (estado atual) | Suficiente para o PRD orientar produto e RF; o TCC continua a ser a referência normativa das funções. |
| **Notas curtas só onde há ambiguidade** | Ex.: ordem de operações, separador decimal, modo **graus vs radianos** se o `TCC.txt` já fixar — copiar **uma frase** ou remeter ao parágrafo do TCC, **sem** acrescentar operações novas. |
| **Documento técnico à parte** (opcional) | Tabela “função → domínio → erro padrão” para implementação e testes — continua **subconjunto** do catálogo §5, não expansão de escopo. |

**Regra:** qualquer detalhe novo no PRD deve ser **restrito a clareza e testabilidade**; **não** introduzir funções ou modos de cálculo que não estejam no TCC §2.5 salvo revisão explícita do trabalho acadêmico.

---

## 6. Arquitetura de hardware (alto nível)

| Componente | Papel |
| ---------- | ----- |
| Raspberry Pi 4B | SBC principal: SO, aplicação, áudio, vídeo. |
| Waveshare UPS HAT | Continuidade elétrica; leitura de carga por **I2C** (ver [waveshare/UPS_HAT.md](../waveshare/UPS_HAT.md)); **avisos** (ex.: **TTS** com bateria baixa) quando implementado; **sem** exigência de persistência de sessão após encerramento. |
| LCD Waveshare **4,3" HDMI (B)** | Painel local; **modelo, cablagem e `config.txt`** em [waveshare/4.3inch_HDMI_LCD_B.md](../waveshare/4.3inch_HDMI_LCD_B.md). **Interruptor físico** no encapsulamento (com **Braille** no exterior) desliga a **saída HDMI** para o LCD; o painel entra em **standby** conforme o circuito. |
| Monitor HDMI externo | Segunda saída HDMI; quando em uso, torna-se a saída visual principal com **front dedicado**. |
| Teclado físico | **Huano Brown** (tátil, haste MX, **hotswap**); trilhas na **fenolite**; **barra de pinos** + **cabo flat** até aos **GPIO** do Pi para matriz **6×7**. GPIO, fios e posições em [pinout.md §6](../raspberry-pi-4b/pinout.md). |
| Identificação **Braille** | Peças em **PLA** (impressão **Bambu Lab A1**); notação **Braille português (BR)** segundo **normas oficiais** (rótulos no interruptor / teclas conforme desenho). |
| PCI | **Fenolite**, **dupla face**, **15×15 cm**; esquemático e layout no **KiCad**; produção por corrosão com **percloreto de ferro**. |

**Cablagem de vídeo (decidida):** o **HDMI0** do Raspberry Pi 4B (a porta junto ao conector de alimentação USB-C) liga **sempre** ao **LCD 4,3"**; o **HDMI1** liga **sempre** ao **monitor externo**. O mapeamento é fixo por montagem e fica registado no **esquemático**; a detecção pelo SO identifica cada painel pela **porta**, não pelo EDID. Os nomes de conector correspondentes no Linux (`HDMI-A-1` para HDMI0, `HDMI-A-2` para HDMI1, sob `vc4-kms-v3d`) devem ser **confirmados no hardware** antes de serem fixados em código (ver §11).

---

## 7. Saída de vídeo e áudio (requisitos centrais)

Não há uma única “imagem principal” fixa: a saída visível depende do que o Raspberry **reconhece** nas portas HDMI e do estado do **interruptor físico** do LCD.

### 7.0 Interruptor físico do LCD

- O **interruptor** corta a **saída HDMI** destinada ao LCD; o painel permanece em **standby** (comportamento elétrico conforme desenho).
- O **lado exterior** do encapsulamento junto ao interruptor inclui **Braille** para identificação tátil.
- Para efeitos de **RF-04** (modo somente áudio), com o LCD neste estado o sistema trata como **ausência de vídeo utilizável no LCD**, mantendo o **áudio** e o **catálogo** de operações.

### 7.1 Apenas o HDMI do LCD reconhecido

- A interface visual adequada ao **LCD 4,3"** é exibida **somente** nesse painel (front-end do LCD).

### 7.2 HDMI do LCD e HDMI do monitor reconhecidos ao mesmo tempo

- A interface visual é exibida **apenas no monitor externo** (front-end do monitor), que é a saída **preferencial**.
- O LCD **não** deve apresentar a mesma interface principal (desligar backlight, desativar saída ou equivalente — detalhe de implementação).

### 7.3 Áudio em paralelo (sempre)

- Em **qualquer** combinação de saídas de vídeo acima, o **áudio de feedback** continua **ativo em paralelo**, anunciando entradas e resultados de forma alinhada à calculadora (fone de ouvido).
- Se **não** houver saída visual utilizável, a operação permanece possível **apoiada no áudio**, mantendo o mesmo requisito de clareza (ver seção 8).

### 7.4 Fluxo lógico (referência)

```mermaid
flowchart TD
  start[Inicio]
  both{LCD_e_monitor_HDMI_reconhecidos}
  start --> both
  both -->|"sim"| uiHdmi[Front_apenas_no_monitor]
  both -->|"nao"| lcdOnly{LCD_HDMI_reconhecido}
  lcdOnly -->|"sim"| uiLcd[Front_no_LCD]
  lcdOnly -->|"nao"| noVideo[Sem_video_utilizavel]
  uiHdmi --> audio[Audio_paralelo_sempre]
  uiLcd --> audio
  noVideo --> audio
```

---

## 8. Software (alto nível)

- **Motor de cálculo:** a **lógica matemática** da secção 5 (parser, precedência, funções, erros) será implementada preferencialmente em **Python**; é **uma** base de regras partilhada e as **interfaces** apenas consomem o estado (expressão, resultado, mensagens), **sem** o núcleo depender da stack de UI dos fronts.

- **Dois front-ends visuais distintos:** um projeto para as **restrições do LCD** (tamanho, legibilidade, toque/teclas físicas) e outro para o **monitor HDMI** (maior área, layout mais rico). Apenas **um** deles exibe a UI principal por vez, conforme a seção 7.

- **Áudio:** deve ser **funcional e compreensível** — o usuário precisa **entender claramente** o que é falado (teclas, confirmações, resultados). A escolha da solução (motor TTS, voz, velocidade, pausas, eventual uso de sons curtos de apoio) deve priorizar **inteligibilidade** e uso **offline**, dentro do que o Raspberry Pi 4B suportar bem. **Idioma da voz:** **português (Brasil)**.

**Detecção de HDMI:** depende de SO e driver; detalhes técnicos permanecem em **itens em aberto** até testes no hardware.

**Organização de código:** mantém-se a ideia de módulos separados (equivalente conceitual a `core`, interfaces e `accessibility` citados em `TCC.txt`, seção 2.6), **sem** amarrar o PRD a frameworks legados do texto acadêmico.

---

## 9. Requisitos funcionais

| ID | Requisito |
| -- | --------- |
| RF-01 | Executar localmente no Raspberry Pi 4B todas as operações listadas na seção 5. |
| RF-02 | Alternar automaticamente entre **UI no LCD** e **UI no monitor HDMI** quando o monitor externo for conectado ou removido (política de debounce e detecção a especificar). O **interruptor físico** do LCD (§7.0) coloca o painel em **standby** e implica **ausência de vídeo utilizável** nesse painel. |
| RF-03 | Ao usar monitor HDMI como saída principal, **não** exigir o LCD como superfície obrigatória (LCD desligado ou ocioso conforme RF-02). |
| RF-04 | Operar em **modo somente áudio** quando o display estiver desligado ou indisponível, anunciando entradas e resultados por TTS. |
| RF-05 | Aceitar entrada exclusivamente pelo **teclado físico** do produto (mapeamento de teclas documentado). |
| RF-06 | Integrar **UPS HAT**: quando a leitura de carga estiver disponível (**I2C** / documentação Waveshare), **avisar por TTS** se a **bateria estiver baixa** (limiar a calibrar). **Não** há persistência obrigatória de sessão nem de trabalho do utilizador após **encerramento**; perda súbita de rede elétrica não exige recuperação de ficheiros de utilizador. |
| RF-07 | Comunicar falhas e **erros de domínio** da calculadora de forma **coerente** na **UI ativa** e no **áudio**, segundo **códigos, prioridade e modelos de mensagem** da **seção 13** (o texto exato do TTS pode variar desde que preserve o **mesmo código** e significado). |
| RF-08 | A **entrada por teclado** não pode ficar **bloqueada de forma prolongada** enquanto o TTS falar; deve existir política de **fila** ou **interrupção** resumida dos anúncios (detalhes deixados à implementação e à §12 quando necessário). |
| RF-09 | Após **reconexão** de HDMI ou mudança equivalente no estado de vídeo, o modo de **UI principal** deve **restabelecer-se** sem exigir **reinício manual** da aplicação (sujeito a limites do SO e drivers em §12). |
| RF-10 | Em **modo somente áudio**, manter o **mesmo conjunto de operações** da secção 5 que em modo com vídeo, **sem** reduzir o catálogo matemático. |
| RF-11 | O teclado físico deve aplicar **debounce** (ou mecanismo equivalente) para **reduzir** entradas **duplicadas** não intencionais (tempos a calibrar com o hardware). |
| RF-12 | Quando houver **vídeo ativo**, a UI deve oferecer **contraste** e **tamanho mínimo de tipografia** adequados a pessoas com **visão parcial** (métricas concretas em §12 ou guia de UI). |
| RF-13 | **Ans** e **último resultado** aplicam-se à **sessão de uso em curso**; **sem** persistência obrigatória entre **encerramentos** do dispositivo (alinhado ao RF-06). |
| RF-14 | Quando os dados estiverem **disponíveis** via **UPS HAT**, informar **alimentação externa** versus **bateria** por canal **visual e/ou áudio** (inclui aviso de **carga baixa** em coerência com o RF-06). |

---

## 10. Requisitos não funcionais

| ID | Requisito |
| -- | --------- |
| RNF-01 | **Desempenho:** resposta perceptível ao usuário em até ~500 ms para operações típicas após soltar tecla (ajustar após medição). |
| RNF-02 | **Áudio:** latência de TTS aceitável para uso interativo; funcionamento **offline** (sem dependência de nuvem para voz). |
| RNF-03 | **Confiabilidade:** recuperação razoável após hotplug de HDMI (sem travar o aplicativo de forma permanente). |
| RNF-04 | **Manutenção:** código versionado (ex.: Git/GitHub) e estrutura modular (core / UI / accessibility). |
| RNF-05 | **Persistência opcional:** se no futuro existir guardação local de estado, ficheiros inválidos ou corrompidos devem permitir **degradação segura** (ex.: arranque com estado limpo) **sem** impedir o uso do dispositivo — **não** integra a baseline atual (ver RF-13). |
| RNF-06 | **Arranque:** minimizar o **tempo até o sistema estar utilizável** após alimentação (requisito de produto); SO e stack (§12) escolhidos devem suportar esse objetivo — **meta numérica** após medição no hardware. |

---

## 11. Riscos e dependências

- **Hotplug HDMI no Linux:** eventos de conexão e nomes de saídas (`HDMI-A-1`, `HDMI-A-2`) variam conforme kernel/driver; pode exigir `udev`, `libdrm` ou camadas do compositor. Como o papel de cada painel vem da **porta física** (§6: HDMI0 = LCD, HDMI1 = monitor), é a **correspondência porta ↔ nome de conector** que precisa de ser verificada no hardware; trocar os cabos de porta inverte os fronts.
- **Driver e modo do LCD Waveshare:** seguir [waveshare/4.3inch_HDMI_LCD_B.md](../waveshare/4.3inch_HDMI_LCD_B.md); alterações de SO podem exigir revisão de `config.txt` / firmware.
- **Sincronização UI + áudio:** evitar anúncios duplicados ou fora de ordem ao trocar de modo.
- **Fabricação em fenolite:** tolerâncias e corrosão caseira afetam confiabilidade da PCI; revisão de largura de trilha/isolamento no KiCad.
- **Bateria e UPS:** autonomia limitada; **avisos** por TTS conforme RF-06; **sem** política de backup de sessão na baseline.

---

## 12. Itens em aberto / perguntas ao autor

- **SO e arranque:** as vias de imagem estão em [build-img-linux.md](../guias/build-img-linux.md) (Pi OS Lite, Alpine e Buildroot). O tempo de boot continua por medir.
- **Front-ends:** LCD e monitor HDMI usam Tkinter (`ttkbootstrap`), em `software/ui/`. O kiosk documentado usa X11.
- **Mapeamento GPIO da matriz 6×7:** o mapa vigente está em [pinout.md §6](../raspberry-pi-4b/pinout.md).
- **UPS HAT:** Utiliza barramento **I2C** (SDA/SCL padrão do Raspberry Pi).
- **Limiares** de software: percentagem ou tensão mínima para **“bateria baixa”** (TTS) e tempos de **debounce** do teclado — calibrar com hardware real.

**Decisões já registadas (não reabrir aqui):** modelo LCD **4,3" HDMI (B)** Waveshare em `docs/waveshare/`; **interruptor físico** do LCD com **Braille** no encapsulamento; **Braille PT-BR** em **PLA** (Bambu Lab A1); teclado **Huano Brown** (tátil, haste MX) + **hotswap** + **flat** para GPIO **sem** MCU intermédio; **HDMI0 = LCD** e **HDMI1 = monitor externo**; **motor de cálculo em Python**; **TTS em português (Brasil)** pela voz neural **`cadu` (Piper)**, offline, com o **`espeak-ng`** como fonemizador e **fallback** (WRN-011); UPS com **aviso de carga**, **sem** persistência obrigatória de sessão.

---

## 13. Erros, códigos e feedback (visual + TTS)

Esta seção **padroniza** como o aplicativo classifica falhas e como as comunica na **UI ativa** (LCD ou monitor) e no **TTS**, em coerência com **RF-07**, **RF-04** e **RF-06**.

### 13.1 Convenções gerais

| Elemento | Regra |
| -------- | ----- |
| **Código** | Identificador estável `ERR-xxx` ou `WRN-xxx` (três dígitos). Útil para testes, logs e documentação. |
| **Prioridade** | **P1** — bloqueia resultado até o usuário corrigir ou limpar; **P2** — aviso; operação pode continuar após o anúncio. |
| **Visual (com vídeo)** | **Faixa ou toast** com **código curto** + **mensagem em português**; **contraste** mínimo alinhado a **RF-12**; para **P1**, realçar estado de **erro** (ex.: contorno ou ícone de alerta — detalhe de implementação). |
| **TTS** | **Sempre** que o erro afetar o resultado ou a ação atual (P1), e **recomendado** para P2 quando houver áudio ativo. Em **modo só áudio** (**RF-04**), o TTS é o canal **principal** para P1 e P2. |
| **Modelo de frase (TTS)** | `[Código]. [Descrição breve]. [Sugestão de correção opcional].` — voz **pt-BR**; evitar mensagens excessivamente longas (ver **RF-08**). |
| **Fila / interrupção** | Erros **P1** devem poder **interromper ou preceder** anúncios de menor prioridade na fila de TTS, para não atrasar o feedback crítico. |
| **Consistência** | O **mesmo** `ERR-xxx` deve produzir a **mesma** categoria visual (tipo de alerta) e o **mesmo** significado no TTS, em LCD e em monitor. |

### 13.2 Tabela de erros e avisos (baseline)

Categorias abrangem **cálculo**, **entrada**, **sistema** e **energia**. Textos TTS são **modelo** — podem ser ligeiramente reformulados desde que mantenham código e sentido.

| Código | Origem | Prioridade | Feedback visual (se houver vídeo) | Modelo TTS (pt-BR) |
| ------ | ------ | ---------- | ----------------------------------- | ------------------- |
| **ERR-001** | Divisão por zero ou expressão equivalente | P1 | Faixa/área de erro: código + «Divisão por zero» | «Erro 001. Divisão por zero. Limpe ou altere a expressão.» |
| **ERR-002** | Argumento fora do domínio (ex.: raiz par de número negativo, log ou ln de valor não positivo) | P1 | «Argumento inválido para a função» + código | «Erro 002. Argumento inválido para esta função. Verifique o sinal e o domínio.» |
| **ERR-003** | Função inversa / trig. com valor fora do intervalo (ex.: arco-seno ou arco-cosseno) | P1 | «Valor fora do domínio» + código | «Erro 003. Valor fora do domínio da função.» |
| **ERR-004** | **nCr** / **nPr** com *n* < *r*, negativos ou não inteiros (conforme regra do motor) | P1 | «Combinação ou permutação inválida» + código | «Erro 004. Parâmetros inválidos para combinação ou permutação.» |
| **ERR-005** | Fatorial com argumento inválido (negativo ou não inteiro, conforme regra do motor) | P1 | «Fatorial inválido» + código | «Erro 005. Fatorial não definido para este valor.» |
| **ERR-006** | Overflow / resultado não representável | P1 | «Resultado muito grande» (ou equivalente) + código | «Erro 006. Resultado muito grande ou não representável.» |
| **ERR-007** | Expressão **sintaticamente** inválida (parênteses, operadores, vírgulas) | P1 | «Expressão inválida» + código | «Erro 007. Expressão inválida. Verifique parênteses e operadores.» |
| **ERR-008** | Entrada incompleta ao pedir avaliação (= ou equivalente) | P2 | Indicador discreto «Expressão incompleta» | «Aviso 008. Expressão incompleta.» |
| **ERR-009** | Conversão polar ↔ rectangular com dados insuficientes ou inválidos | P1 | «Erro na conversão» + código | «Erro 009. Dados insuficientes ou inválidos para a conversão.» |
| **WRN-010** | **Ans** indisponível (ex.: primeira operação da sessão) | P2 | Mensagem curta «Sem resposta anterior» | «Aviso 010. Não há resposta anterior.» |
| **WRN-011** | Motor TTS indisponível ou falha pontual | P2 | Ícone ou texto «Áudio indisponível» | *Silêncio ou beep opcional*; log do sistema; **não** bloquear entrada (ver **RF-08**). |
| **WRN-012** | HDMI / vídeo: mudança de estado ou ausência temporária | P2 | *N/A* se só áudio | «Aviso 012. Saída de vídeo alterada.» — apenas se política de produto exigir anúncio. |
| **WRN-013** | Vídeo: **telas desligadas/religadas por comando** do utilizador (`Ctrl` + `AC` na matriz; `Ctrl` e depois `Esc` no PC; `AC` sozinho religa) — preferência da sessão, **não** é ausência de vídeo (§7.4) | P2 | *N/A* com as telas apagadas; ao religar, a UI volta no painel escolhido pela prioridade da §7.2 | Apagar: «Aviso 013. Telas desligadas. Para religar, pressione AC.» Religar: «Aviso 013. Tela religada no monitor externo.» (ou «na tela da calculadora»). Falha: «Aviso 013. Não foi possível desligar as telas.» / «… religar a tela.» |
| **WRN-020** | Bateria **baixa** (UPS, quando integrado) | P2 | Indicador de bateria + mensagem «Bateria baixa» | Dois bipes, depois «Bateria baixa, 18 por cento. Conecte o carregador.» Abaixo de 10 %: três bipes e «Bateria no fim, 7 por cento. A calculadora vai desligar. Conecte o carregador agora.» A voz **não** diz o número do aviso: o código fica no log e no catálogo (alinhado a **RF-06** / **RF-14**). |
| **WRN-021** | Alimentação na **bateria** (informativo, opcional) | P2 | Indicador «Na bateria» | *Opcional:* «Usando alimentação por bateria.» |

### 13.3 Extensão da tabela

Novos códigos **ERR-0xx** / **WRN-0xx** livres devem ser **registrados nesta seção** ao aparecerem na implementação ou em testes, **sem** alterar o catálogo matemático da **seção 5** salvo decisão explícita no TCC.

**Estado de implementação (registro exigido por esta seção):**

- **ERR-009** passou a ser **emitido** pelo motor: conversão polar ↔ rectangular chamada com número de argumentos diferente de dois. Até então o código existia no catálogo e no texto da UI, mas nenhuma linha do motor o levantava.
- **ERR-008** passou a cobrir também **aridade incompleta** — uma função do catálogo invocada com menos argumentos do que exige (ex.: `polar(5`, `logbase(2`, `5 nCr`), situação que surge quando o fecho automático de parênteses fecha a chamada antes do que o utilizador pretendia. Antes, esses casos escapavam como `ERR-007` com o texto interno do Python.
- O **prefixo falado** deriva da **prioridade** do código, não do seu prefixo textual: o `ERR-008` é `ERR-xxx` mas **P2**, logo é anunciado «**Aviso** 008. Expressão incompleta.», como esta tabela sempre especificou.

Nenhum código novo foi criado e o catálogo matemático da **seção 5** não mudou.

---

## 14. Histórico de revisões

| Versão | Data | Notas |
| ------ | ---- | ----- |
| 0.1 | 2026-04-13 | PRD inicial a partir do briefing; escopo matemático importado da seção 2.5 do `TCC.txt`. |
| 1.1 | 2026-04-13 | Seções 2–8: remoção de referências à arquitetura legada; modos de uso (LCD, HDMI, áudio paralelo); personas (cegueira total, visão parcial, professores, familiares); matriz 7×7 e HDMI a confirmar; regra de vídeo por reconhecimento HDMI; dois front-ends; áudio priorizando clareza. |
| 1.2 | 2026-04-17 | Secção 9: novos RF-07 a RF-14 (erros, TTS vs entrada, reconexão HDMI, modo só áudio, debounce, legibilidade, Ans/persistência, indicação externa/bateria UPS). Secção 10: RNF-05 (persistência segura). Versão do documento atualizada para 1.2. |
| 1.3 | 2026-04-17 | Secção 6–8: LCD (B) documentado, interruptor HDMI/standby + Braille, teclado MX Red/flat/GPIO, motor Python, TTS pt-BR; §7.0 interruptor; RF-06/13/14 e RNF-05 alinhados a “sem persistência” + aviso UPS; RNF-06 boot rápido; §12 reduzida (SO/boot, stack UI, GPIO list, limiares); `promptspassados/` com prompts arquivados. Versão 1.3. |
| 1.4 | 2026-04-18 | §5.1 orientação sobre detalhamento sem expandir escopo; §13 nova: padronização de erros (códigos ERR/WRN, prioridade P1/P2, visual, TTS, fila); tabela baseline; RF-07 e requisito da §5 apontam para §13; histórico em §14. Versão 1.4. |
| 1.5 | 2026-09-10 | §13.2: novo **WRN-013** (P2) — telas desligadas/religadas por comando do utilizador (`Ctrl` + `AC`, função secundária de `AC` — a matriz 6x7 não tem tecla livre; `AC` sozinho religa), distinto do WRN-012 (troca automática de saída, RF-09). Sem alteração do catálogo da §5. Versão 1.5. |
| 1.6 | 2026-11-02 | §13.3: registo do estado de implementação dos códigos — **ERR-009** passa a ser emitido (aridade das conversões de coordenadas), **ERR-008** passa a cobrir aridade incompleta, e o prefixo falado passa a derivar da **prioridade** (o `ERR-008` é P2, logo «Aviso 008»). Sem códigos novos e **sem** alteração do catálogo da §5. Versão 1.6. |
| 1.7 | 2026-11-04 | §5: fixado o **sentido** das conversões de coordenadas na convenção das calculadoras científicas (`Pol(x,y)`→`(r,ângulo)`, `Rec(r,ângulo)`→`(x,y)`) — a ambiguidade anterior produzia resultados errados em bancada; registado que as duas devolvem **os dois valores**. Registada também a tecla **`EXP`** como notação científica (×10ˣ), não como função nova. Sem alteração do conjunto de operações da §5. Versão 1.7. |
| 1.8 | 2026-11-20 | §5: registrada a avaliação da T08 — aritmética complexa fica fora do catálogo. Fala: decimais com «vírgula», separador de argumentos «ponto e vírgula», funções anunciam a abertura de parênteses. Entrada: multiplicação implícita como **notação** (`2(3)`, `2π`), sem operação nova. Sem alteração do conjunto de operações da §5. Versão 1.8. |
| 1.9 | 2026-12-09 | §5: registrados o logaritmo em outra base (`Shift` + `log`), a porcentagem e a tecla `.` (ponto na função principal, vírgula no `Shift`). §6 e §12: GPIO remetido ao pinout; interface Tkinter e vias de imagem já documentadas. A lista antiga de GPIO sai desta seção. Teclado físico: **Huano Brown** (tátil), no lugar do Cherry MX Red (linear). Versão 1.9. |
