# Biblioteca compartilhada para Lambda e Glue

Padrão para parar de copiar e colar código de conexão, log e retry entre pipelines. Uma biblioteca Python do time é publicada uma vez e todos os Lambdas e jobs do Glue a usam. Nasceu de uma apresentação minha para um time de engenharia de dados em 2026.

## O problema

- "Como eu conecto naquele banco mesmo?": cada pipeline novo começa copiando um script antigo.
- Trocar uma credencial ou uma regra comum exige mexer em 15 pipelines.
- Cada pessoa loga, trata erro e faz retry de um jeito, e o suporte vira arqueologia.
- As primeiras horas de todo repositório novo vão para configurar retry, log e segredos.

## A solução

Uma biblioteca Python interna, viva e colaborativa, que concentra:

| Módulo | O que faz |
| --- | --- |
| `conexoes` | Abre conexões com bancos e APIs lendo as credenciais do Secrets Manager ou do SSM, nunca do código |
| `log` | Log estruturado (JSON) com `pipeline`, `execucao` e `etapa`, pronto para o CloudWatch Logs Insights |
| `retry` | Retry com backoff exponencial e jitter, configurável por chamada |
| `validacao` | Checagens de schema, volume e duplicidade antes de gravar |
| `s3` | Leitura e escrita com particionamento padrão (`ano=/mes=/dia=`) |

Uso num pipeline:

```python
from libdados import conexoes, log, retry

logger = log.get("clima-ingestao")

@retry.backoff(tentativas=5)
def buscar():
    with conexoes.banco("erp_leitura") as conn:  # segredo resolvido pelo nome
        return conn.execute("select ...").fetchall()
```

## Como chega no Lambda e no Glue

```mermaid
flowchart LR
    R[Repositório da biblioteca] -->|tag v1.4.0| CI[CI: testes + build do wheel]
    CI --> L[Lambda Layer<br/>libdados:14]
    CI --> S3[(S3<br/>wheels/libdados-1.4.0.whl)]
    L --> F[Funções Lambda]
    S3 --> G[Jobs do Glue<br/>--additional-python-modules]
```

- **Lambda:** o CI publica uma Layer a cada versão. A função declara a Layer no Terraform e só faz `import`. Ninguém empacota a biblioteca no próprio repositório.
- **Glue:** o CI sobe o wheel para o S3. O job recebe `--additional-python-modules s3://.../libdados-1.4.0.whl`, sem upload manual.

```hcl
resource "aws_lambda_function" "ingestao" {
  # ...
  layers = [data.aws_lambda_layer_version.libdados.arn]
}

resource "aws_glue_job" "transformacao" {
  # ...
  default_arguments = {
    "--additional-python-modules" = "s3://${var.bucket_artefatos}/wheels/libdados-${var.versao_libdados}.whl"
  }
}
```

## Regras para não virar um problema

- **Versão fixada por pipeline.** Cada pipeline aponta para uma versão explícita (`libdados==1.4.0`, Layer `:14`). A correção chega a todos, mas cada pipeline sobe de versão por PR, nunca "magicamente" em produção.
- **Versionamento semântico.** Mudança que quebra compatibilidade só em versão maior, com nota de migração.
- **Testes de contrato** na própria biblioteca, rodando no CI antes de publicar.
- **Sem regra de negócio.** A biblioteca guarda infraestrutura (conexão, log, retry, validação genérica). Regra de negócio fica no pipeline.
- **Dono definido.** Revisão obrigatória de quem mantém a biblioteca em todo PR.

## Ganho esperado

A maior parte do tempo de um conector novo ia para infraestrutura e acesso. Com a base pronta, o tempo entre "comecei a tarefa" e "dado na tabela final" cai, e o time foca em regra de negócio, joins no PySpark e qualidade do dado.

## Onde usar aqui

O `clima-openweather` é o primeiro candidato: a Lambda de ingestão e o job do Glue repetem conexão e log. No [lakehouse-brasil-aberto](https://github.com/TASIO852/lakehouse-brasil-aberto) a biblioteca vira um módulo Terraform que publica a Layer e o wheel.
