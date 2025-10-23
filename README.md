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



