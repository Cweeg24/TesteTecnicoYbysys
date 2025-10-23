# Teste Técnico: Segmentação por Visão Computacional (HSV e K-Means)

## Objetivo
Este projeto é um mini-aplicativo de linha de comando (CLI) em Python para realizar a segmentação de cores em imagens ou em um stream de webcam. A segmentação pode ser realizada por dois métodos simples e fundamentais de Visão Computacional: **Limiarização HSV** e **Agrupamento K-Means**.

---

## Requisitos e Instalação

### 1. Requisitos de Software
* **Linguagem:** Python (>= 3.9)
* **Bibliotecas:** numpy, opencv-python.

### 2. Configuração do Ambiente

1.  **Clone o repositório (ou descompacte o arquivo).**

2.  **Crie e ative um ambiente virtual (Recomendado):**
    ```bash
    python -m venv .venv
    # No Windows:
    .\.venv\Scripts\activate
    # No Linux/macOS:
    source .venv/bin/activate
    ```

3.  **Instale as dependências usando o requirements.txt:**
    ```bash
    pip install -r requirements.txt
    ```

---

## Como Rodar

O aplicativo é executado a partir do terminal usando o arquivo `segment.py`.

### Opções da CLI

| Flag                       | Tipo | Descrição                                                         |
|:---------------------------| :--- |:------------------------------------------------------------------|
| `--input [caminho]`        | Obrigatório (se `--webcam` não for usado) | Caminho para a imagem de entrada (ex: `samples/img1.jpg`).        |
| `--webcam`                 | Opcional | Ativa o modo de captura de vídeo (exclusivo para `--method hsv`). |
| `--method [hsv or kmeans]` | **Obrigatório** | Seleciona o algoritmo de segmentação.                             |
| `--target [green or blue]` | **Obrigatório** | Define a cor alvo para a segmentação.                             |
| `--show`                   | Opcional | Exibe as janelas de Máscara e Overlay na tela.                    |

### 1. Exemplos de Execução (Imagem Estática)

| Exemplo                                                                                                    | Método | Objetivo |
|:-----------------------------------------------------------------------------------------------------------| :--- | :--- |
| `python segment.py --input samples/img1.jpg --method hsv --target green --show`                            | **HSV** | Segmenta o azul ajustando os limiares de HUE manualmente. |
| `python segment.py --input samples/img4.jpg --method kmeans --k 4 --target green --color-space rgb --show` | **K-Means** | Segmenta o verde usando 4 clusters no espaço RGB e exibe o resultado. |

### 2. Exemplo de Execução (Webcam)

Para iniciar o stream em tempo real (apenas HSV):

```bash
python segment.py --webcam --method hsv --target blue --show
# Pressione 'q' na janela de visualização para fechar.
```

## Raciocínio dos Algoritmos e Observações

### Explicação Breve dos Métodos

#### A) Segmentação por Limiarização HSV (`--method hsv`)

* **Princípio:** Utiliza o espaço de cores **HSV** (*Hue*, *Saturation*, *Value*) para isolar cores específicas com base na **tonalidade (Hue)**. Isso torna o método robusto contra variações de iluminação e sombra, pois o *Hue* não é drasticamente alterado.
* **Como Funciona:** A função `cv2.inRange()` cria uma máscara binária, marcando (com 255) os pixels cujos canais (H, S, V) se encaixam no intervalo (limiares) definido.

#### B) Segmentação por Agrupamento K-Means (`--method kmeans`)

* **Princípio:** É um algoritmo de **agrupamento (clustering)**. Trata cada pixel como um ponto de dado 3D no espaço de cores e os agrupa em $K$ categorias (clusters). O algoritmo encontra os $K$ centróides (cores médias) que representam esses grupos.
* **Seleção do Alvo:** Após o agrupamento, o código calcula a **distância Euclidiana** entre cada centróide e uma cor de referência (`target green` ou `target blue`). O cluster com a menor distância é selecionado para gerar a máscara.

### Observações sobre Escolha de Ranges HSV

| Parâmetro | Função | Observação Importante |
| :--- | :--- | :--- |
| **Hue (H)** | Define a tonalidade (a cor pura). | Deve ser a faixa de valores mais importante, mantida estreita (ex: Verde 35 a 85) para isolar a cor alvo. |
| **Saturation (S)** | Define a pureza da cor. | Limites mínimos ($\text{Smin} \ge 50$) são usados para excluir pixels acinzentados ou desbotados. |
| **Value (V)** | Define o brilho/luminosidade. | Limites mínimos ($\text{Vmin} \ge 50$) são usados para ignorar sombras escuras. |

### Limitações Conhecidas

* **K-Means em Tempo Real:** O K-Means é lento, exigindo cálculos complexos a cada *frame*. Por isso, o modo `--webcam` é restrito apenas ao método HSV, que é rápido o suficiente.
* **Variações de Iluminação:** Iluminação extrema (muito baixa ou superexposição) pode fazer com que os pixels saiam dos *ranges* HSV definidos.
* **Saturação Baixa:** Cores desbotadas (S baixo) podem ser difíceis de classificar corretamente.
* **Otimização K-Means:** A precisão do K-Means depende da escolha de $K$. No código, a cor de referência (`target`) foi ajustada para um **tom médio** (ex: S=150, V=150) para aumentar a precisão em cores orgânicas como vegetação.



