# 📊 ETL Financeiro em Python
## 🧠 Visão Geral

Este projeto implementa um pipeline ETL (Extract, Transform, Load) em Python utilizando pandas, com o objetivo de consolidar receitas e despesas financeiras de múltiplas filiais em um único dataset analítico mensal.

O projeto foi desenvolvido como exercício prático de ETL em Python, reaproveitando dados e regras de negócio previamente implementados em Power Query (Linguagem M) + Power Pivot (DAX), demonstrando a transposição de arquitetura entre ferramentas de BI e código.

## 🎯 Objetivo

- Ler arquivos CSV de receitas e despesas organizados por filial

- Normalizar schemas distintos

- Aplicar regras de negócio financeiras

- Enriquecer os dados com colunas de controle (ano, mês, competência)

- Gerar um dataset consolidado pronto para análise ou BI

## 🧩 Arquitetura do ETL
```pgsql
Extract  →  Transform  →  Load
  CSV         Pandas      CSV consolidado

```

🔹 Extract

- Leitura de múltiplos arquivos CSV

- Separação por tipo (despesas / receitas)

- Extração da filial a partir do nome do arquivo

- Padronização inicial de colunas

🔹 Transform

- Normalização de schemas distintos

- Conversão e validação de datas

- Regra de negócio:

  - Despesas são transformadas em valores negativos

- Criação de colunas derivadas:

  - ano

  - mes

  - ano_mes

🔹 Load

- Escrita do dataset final em CSV

- Criação automática do diretório de saída

## 📁 Estrutura do Projeto
```css
etl_financeiro_python/
│
├── data/
│   ├── raw/
│   │   ├── despesas/
│   │   │   ├── despesas_mg.csv
│   │   │   ├── despesas_rj.csv
│   │   │   └── despesas_sp.csv
│   │   └── receitas/
│   │       ├── receitas_mg.csv
│   │       ├── receitas_rj.csv
│   │       └── receitas_sp.csv
│   └── processed/
│       └── resultado_mensal.csv
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
│
├── .gitignore
└── README.md
```

## ⚙️ Tecnologias Utilizadas

- Python 3.13

- pandas

- pathlib

- Git & GitHub

## ▶️ Como Executar o Projeto
1️⃣ Pré-requisitos

- Python 3.10+

- pandas instalado
```bash
pip install pandas
```

2️⃣ Executar o ETL

Na raiz do projeto:
```bash
python src/main.py
```

3️⃣ Saída

O arquivo final será gerado automaticamente em:
```bash
data/processed/resultado_mensal.csv
```

## 📊 Schema Final do Dataset

|Coluna|Descrição|
|:--|:--|
|data|Data do lançamento|
|categoria|Categoria da despesa ou receita|
|descricao|Descrição da despesa ou canal de venda|
|valor|Valor financeiro (despesa negativa, receita positiva)|
|filial|Filial de origem|
|tipo|`despesa` ou `receita`|
|ano|Ano|
|mes|Mês|
|ano_mes|Competência no formato YYYY-MM

## 🔍 Aprendizados Chave

- Estruturação de ETL modular em Python

- Tratamento de schema drift

- Importância da ordem das transformações (tipagem e validação)

- Diferenças práticas entre ETL em Power Query vs Python

- Boas práticas de versionamento com Git

## 🚀 Próximos Passos

- Agregação mensal no próprio ETL

- Escrita do output em banco de dados (SQLite / PostgreSQL)

- Logging e tratamento de erros

- Testes unitários com pytest

### 🪶 Autora

Nayara Almeida

[🔗 LinkedIn](https://www.linkedin.com/in/nayara-falmeida/)

[💻 GitHub](https://github.com/Nayarah)

<br>

>💡 Nota Final
Este projeto faz parte de uma trilha de estudos em Engenharia e Análise de Dados, focada em criar soluções simples, bem estruturadas e com clareza de regras de negócio — priorizando qualidade sobre complexidade desnecessária.