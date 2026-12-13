# **Pipeline de dados do twitter**

> Parte do [pipelines-serverless-aws](../README.md). Pipeline de 2022.

<!-- ficha-fase0:inicio -->
## Ficha do projeto

| | |
| --- | --- |
| **O que é** | Esboço de pipeline de 2022: Lambdas coletando tweets de varejistas e cotação da ação, com Kafka e Terraform. |
| **Tipo** | Projeto autoral (esboço) |
| **Tecnologias** | Python, tweepy, yfinance, Kafka, boto3, Terraform, AWS |
| **Período** | 11/2022 a 10/2023 |
| **Como rodar** | Copie `.env.example` para `.env`. A API do X mudou e o código não roda mais como está. |
| **Segurança** | As credenciais do X saíram do código e foram para o `.env` local. |
| **Decisão (revisão 2026)** | Arquivar. |
<!-- ficha-fase0:fim -->

<!-- estrutura:inicio -->
## Estrutura

```text
Data-Pipeline/
├── src/
│   ├── batch/           # TwitterLojas.py (tweets de varejistas) e AcoesDataValios.py (cotação da ação)
│   └── streaming/       # ProducerKafka.py e ConsumerKafka.py
├── infra/terraform/     # main.tf das Lambdas
├── notebooks/           # Analise_data.ipynb
├── data/                # pylist.json
├── doc/img/             # Diagrama.png da arquitetura
├── .env.example         # credenciais da API do X
├── requirements.txt
└── README.md
```

## Como rodar

Projeto arquivado: serve de referência de arquitetura. As credenciais ficam no `.env` local, lido pelo `src/batch/TwitterLojas.py`.
<!-- estrutura:fim -->

---

- Pipeline de dados feito com spark e aws com os dados extraídos do twitter
- Dados salvos na AWS
- Dados dos principais assuntos do momento

1. No projeto vai ser montada uma pipeline de dados do twitter extraídas por um aws lambda

- um lambda ea API
- O outro sao dados de diversos lugaress

1. Em seguida os dados vao ser armazenados em um S3
2. O tratamento de dados sera com o apache spark e Glue
3. Logo apos serão armazenados em um redshift
4. E depois a montagem de um dashboard e uma nuvem de palavras

![Alt text](doc/img/Diagrama.png)

## AWS Core

- S3
- Glue
- lambda
- step functions
- redshift
- Athena

## Dashboard

- Print tempalte

## Oque falta ?

- Incluir terraform
- Subir para AWS
