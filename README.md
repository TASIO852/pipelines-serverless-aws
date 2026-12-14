# Pipelines serverless na AWS

<!-- ficha-fase0:inicio -->
## Ficha do projeto

| | |
| --- | --- |
| **O que é** | Dois pipelines de dados serverless na AWS, de 2022 e de 2026, que mostram a evolução do mesmo padrão: ingestão por Lambda, transformação, orquestração e infraestrutura como código. |
| **Tipo** | Projetos de engenharia de dados |
| **Tecnologias** | AWS (Lambda, Glue, Step Functions, S3, RDS, Redshift, Budgets), Terraform, Python, PySpark, Kafka |
| **Como rodar** | Cada pipeline tem README próprio. Em ambos: variáveis em `.tfvars` ou `.env` locais, `terraform plan` e `terraform destroy` ao terminar. |
| **Segurança** | Credenciais só em arquivos locais ignorados. O Postgres do pipeline de clima aceita só os IPs de `allowed_cidr_blocks` e não fica público por padrão. |
| **Decisão (revisão 2026)** | Unificado em dez/2026 a partir dos repositórios aws-pipeline e Data-Pipeline. É a base da infraestrutura do lakehouse-brasil-aberto. |
<!-- ficha-fase0:fim -->

## Os dois pipelines

| | [`twitter-acoes-2022`](twitter-acoes-2022) | [`clima-openweather`](clima-openweather) |
| --- | --- | --- |
| Ano | 2022 | 2026 |
| Fonte | Tweets de varejistas (API do X) e cotação da ação | API do OpenWeather |
| Ingestão | Lambdas e Kafka | Lambda agendada |
| Transformação | Notebook de análise | Glue (PySpark) em camadas silver e gold |
| Orquestração | Agendamento das Lambdas | Step Functions |
| Destino | S3 e Redshift (planejado) | S3, Redshift Serverless e RDS (Postgres) |
| Infraestrutura | Terraform inicial | Terraform com budget e alertas de custo |
| Situação | Arquivado: a API do X mudou | Referência para a infra do lakehouse |

O segundo pipeline resolve o que faltava no primeiro: orquestração explícita, camadas de dados, controle de custo e infraestrutura que sobe e desce com um comando.

## Estrutura

```text
pipelines-serverless-aws/
├── clima-openweather/      # 2026: src/ (lambda, glue), infra/ (Terraform), doc/
├── twitter-acoes-2022/     # 2022: src/ (batch, streaming), infra/terraform, notebooks/, doc/
├── doc/                    # biblioteca-compartilhada.md: padrão de biblioteca única para Lambda e Glue
├── .claude/
└── README.md
```

## Origem

| Pasta | Repositório de origem |
| --- | --- |
| `clima-openweather` | aws-pipeline |
| `twitter-acoes-2022` | Data-Pipeline |

## Próximos passos

Os padrões do `clima-openweather` (Lambda de ingestão, Step Functions, budget) viram módulos Terraform do [lakehouse-brasil-aberto](https://github.com/TASIO852/lakehouse-brasil-aberto), trocando RDS e Redshift por Iceberg e Athena.

O código repetido entre os pipelines (conexão, log, retry e validação) vai para uma biblioteca compartilhada publicada como Lambda Layer e wheel do Glue. O padrão está em [`doc/biblioteca-compartilhada.md`](doc/biblioteca-compartilhada.md).
