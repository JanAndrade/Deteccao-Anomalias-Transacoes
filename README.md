# Detecção de Anomalias em Transações Financeiras

## Descrição do Projeto

Este projeto foi desenvolvido em Python com o objetivo de identificar possíveis anomalias em transações financeiras utilizando análise de dados.

A proposta é simular um cenário em que transações fora do padrão possam ser detectadas, auxiliando na identificação de comportamentos suspeitos ou valores atípicos.

## Objetivo

O objetivo principal do projeto é aplicar conceitos de análise de dados para:

- Carregar e analisar dados de transações financeiras;
- Identificar padrões nos dados;
- Detectar transações consideradas anômalas;
- Visualizar os resultados por meio de gráficos.

## Tecnologias Utilizadas

- Python
- Pandas
- Matplotlib
- Scikit-learn
- Git
- GitHub

## Estrutura do Projeto

```text
Deteccao-Anomalias-Transacoes
├── dados
│   └── transacoes.csv
├── imagem
│   └── grafico_anomalias.png
├── main.py
├── requirements.txt
├── resultado.csv
└── README.md 
```
## Como Executar o Projeto

1. Clone este repositório:

```bash
git clone https://github.com/JanAndrade/Deteccao-Anomalias-Transacoes.git
```

2. Acesse a pasta do projeto:

```bash
cd Deteccao-Anomalias-Transacoes
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Execute o projeto:

```bash
python main.py
```

## Resultado

O projeto analisa transações financeiras e identifica possíveis anomalias.

Gráfico das transações identificadas como anomalias:

![Gráfico de anomalias](imagem/grafico_anomalias.png)

## Arquivos Gerados

Após a execução do projeto, é gerado o arquivo:

```text
resultado.csv
```

Esse arquivo contém as transações analisadas e o resultado da identificação de anomalias.

## Conclusão

Este projeto demonstra como Python pode ser utilizado para análise de dados e detecção de anomalias em transações financeiras.

## Autora

Desenvolvido por Janaina Andrade.
