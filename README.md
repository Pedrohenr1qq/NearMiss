# NearMiss Algorithm Implementations (V1, V2, V3)

Este projeto implementa as três variações do algoritmo **NearMiss** para balanceamento de classes (undersampling) em problemas de classificação binária, utilizando a técnica de vizinhos mais próximos (KNN).

## Objetivo

O objetivo principal é fornecer uma implementação modular e educacional do NearMiss para lidar com datasets desbalanceados. O NearMiss reduz a classe majoritária selecionando amostras baseadas em métricas de distância em relação à classe minoritária.

## Como Funciona

O projeto foi refatorado seguindo os princípios de responsabilidade única (SRP):

- **`nearmiss.py`**: Contém as três lógicas de undersampling:
    - **V1**: Seleciona exemplos da classe majoritária com a menor distância média para os $k$ vizinhos mais próximos da classe minoritária.
    - **V2**: Seleciona exemplos da classe majoritária com a menor distância média para os $k$ vizinhos mais *distantes* da classe minoritária.
    - **V3**: Processo em duas etapas: primeiro encontra candidatos da classe majoritária próximos a cada exemplo minoritário, depois refina a seleção pela distância média.
- **`dataloader.py`**: Gerencia o carregamento de arquivos CSV.
- **`preprocessor.py`**: Realiza a codificação de variáveis categóricas e a normalização (scaling) das features, garantindo que as métricas de distância do KNN sejam precisas.
- **`main.py`**: Orquestra o fluxo de execução completo.

## Estrutura do Projeto

```text
NearMiss/
├── dataset/            # Dados brutos (Bank Marketing Dataset)
├── dataloader.py       # Classe para carga de dados
├── preprocessor.py     # Classe para pré-processamento e normalização
├── nearmiss.py         # Classes com os algoritmos V1, V2 e V3
├── main.py             # Script de execução principal
└── README.md           # Documentação do projeto
```

## Requisitos

- Python 3.x
- NumPy
- Scikit-learn

## Como Rodar

1. Certifique-se de que o dataset está na pasta `dataset/bank/bank.csv`.
2. Execute o script principal:

```bash
python3 main.py
```

O script irá carregar o dataset, exibir a distribuição original das classes e aplicar sequencialmente as versões V1, V2 e V3 do NearMiss, mostrando o resultado do balanceamento para cada uma.

## Resultados Esperados

Ao rodar o `main.py`, você verá uma saída similar a esta, confirmando o balanceamento (Exemplo com o dataset Bank):

```text
Distribuição Original: {0.0: 4000, 1.0: 521}

--- Iniciando NearMiss V1 ---
Applying NearMiss-V1...
Distribuição Resultante (V1): {0.0: 521, 1.0: 521}
...
```
