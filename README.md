# Rio-Terrorist-Global (MVP)

Projeto de analise territorial e inteligencia de dados sobre dinamica social,
crime organizado e fatores socioeconomicos em ambientes urbanos.
Este MVP e focado em analise, visualizacao e pesquisa academica.

Importante: este repositorio nao inclui instrucoes que facilitem crimes.

## Objetivo
- Criar uma base inicial de dados (Postgres) e grafo (Neo4j).
- Oferecer endpoints de leitura via FastAPI.
- Manter privacidade, LGPD e auditabilidade como requisitos obrigatorios.

## Arquitetura (alto nivel)
- data/raw -> processamento -> data/processed
- Postgres para dados tabulares
- Neo4j para relacionamento entre entidades sinteticas
- FastAPI para consultas basicas

## Como rodar localmente
1. Subir os bancos:
   - `docker-compose up`
2. Rodar o pipeline:
   - `python scripts/run_pipeline.py`
3. Subir a API:
   - `uvicorn src.api.main:app --reload`

## Rodar em cloud (AWS, GCP, Azure, Oracle)
O folder `infra/terraform` contem templates Terraform para subir uma VM com Docker.
A VM instala Docker e roda o compose `infra/docker/docker-compose.cloud.yml`.

Fluxo tipico:
1. Configure credenciais da nuvem
2. Entre na pasta do provedor em `infra/terraform/<provider>`
3. `terraform init`
4. `terraform apply -var "app_repo=..." -var "app_ref=main"`

Restrinja `admin_cidr` para seu IP e nao exponha portas sensiveis.

Arquivos relevantes:
- `Dockerfile` (imagem da API)
- `infra/docker/docker-compose.cloud.yml` (Postgres + Neo4j + API)
- `infra/terraform/<provider>` (AWS, GCP, Azure, Oracle)

## Variaveis de ambiente (opcional)
- POSTGRES_URI (default: postgresql+psycopg2://rtg:rtg@localhost:5432/rtg)
- NEO4J_URI (default: bolt://localhost:7687)
- NEO4J_USER (default: neo4j)
- NEO4J_PASSWORD (default: neo4j)

## LGPD, privacidade e auditoria
- Dados pessoais devem ser anonimizados por padrao.
- Identificadores sensiveis exigem ordem judicial ou MOU oficialmente assinado.
- Logs de acesso (quem, quando, motivo) sao obrigatorios.
- Consultar equipe juridica antes de integrar qualquer base com PII.
- Nao coletar nem distribuir instrucoes que facilitem crimes.

## Contato
- Responsavel tecnico: security@exemplo.org
- Assuntos legais / LGPD: legal@exemplo.org
