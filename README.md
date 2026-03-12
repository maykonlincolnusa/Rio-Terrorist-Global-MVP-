# 🌆 Rio-Terrorist-Global (RTG) — MVP

> **Inteligência territorial e análise de dados sobre dinâmica social, crime organizado e fatores socioeconômicos em ambientes urbanos.**
> Este MVP é focado exclusivamente em análise, visualização e pesquisa acadêmica.

---

![Status](https://img.shields.io/badge/status-MVP%20ativo-brightgreen?style=flat-square)
![Stack](https://img.shields.io/badge/stack-FastAPI%20%7C%20PostgreSQL%20%7C%20Neo4j-blue?style=flat-square)
![IaC](https://img.shields.io/badge/infra-Terraform%20%7C%20Docker-blueviolet?style=flat-square)
![Compliance](https://img.shields.io/badge/compliance-LGPD%20ready-orange?style=flat-square)
![License](https://img.shields.io/badge/uso-pesquisa%20acad%C3%AAmica-lightgrey?style=flat-square)

---

## 📌 Sobre o Projeto

O **RTG** é uma plataforma de inteligência de dados voltada para a compreensão de fenômenos urbanos complexos — incluindo padrões socioeconômicos, dinâmicas territoriais e redes de relacionamento entre entidades sintéticas. A arquitetura combina banco relacional, grafo e API REST para suportar consultas analíticas de alta complexidade.

> ⚠️ **Importante:** Este repositório **não inclui** instruções que facilitem crimes. Todos os dados utilizados são sintéticos ou devidamente anonimizados. O uso é restrito a contextos de pesquisa, auditoria e ciência de dados.

---

## 🎯 Objetivos do MVP

| # | Objetivo |
|---|----------|
| 1 | Criar uma base inicial de dados relacionais com **PostgreSQL** |
| 2 | Modelar relacionamentos entre entidades sintéticas via **Neo4j** |
| 3 | Expor endpoints de leitura com **FastAPI** |
| 4 | Garantir **privacidade, conformidade com a LGPD** e auditabilidade como requisitos obrigatórios |

---

## 🏗️ Arquitetura

```
┌──────────────────────────────────────────────────────┐
│                    RTG PLATFORM                      │
│                                                      │
│  data/raw  ──►  processamento  ──►  data/processed   │
│                                                      │
│  ┌────────────┐   ┌──────────────┐   ┌───────────┐  │
│  │ PostgreSQL │   │    Neo4j     │   │  FastAPI  │  │
│  │  Tabular   │   │   Grafo de   │   │  REST API │  │
│  │   Data     │   │  Entidades   │   │ (leitura) │  │
│  └────────────┘   └──────────────┘   └───────────┘  │
└──────────────────────────────────────────────────────┘
```

- **`data/raw`** — dados brutos (sintéticos ou anonimizados)
- **`data/processed`** — saída pós-pipeline, pronta para consulta
- **PostgreSQL** — armazenamento tabular estruturado
- **Neo4j** — análise de grafos e relacionamentos entre entidades
- **FastAPI** — interface REST para consultas e visualização

---

## 🚀 Rodando Localmente

### Pré-requisitos

- Docker & Docker Compose
- Python 3.10+
- `pip install -r requirements.txt`

### Passo a passo

```bash
# 1. Subir os bancos de dados
docker-compose up

# 2. Executar o pipeline de processamento
python scripts/run_pipeline.py

# 3. Subir a API em modo desenvolvimento
uvicorn src.api.main:app --reload
```

A API estará disponível em `http://localhost:8000` e a documentação interativa em `http://localhost:8000/docs`.

---

## ☁️ Deploy em Cloud (AWS · GCP · Azure · Oracle)

O diretório `infra/terraform` contém templates prontos para provisionar uma VM com Docker em qualquer um dos provedores suportados.

### Fluxo de deploy

```bash
# 1. Configure as credenciais do provedor escolhido

# 2. Entre na pasta do provedor
cd infra/terraform/<provider>   # aws | gcp | azure | oracle

# 3. Inicialize o Terraform
terraform init

# 4. Aplique a infraestrutura
terraform apply \
  -var "app_repo=<URL_DO_SEU_REPO>" \
  -var "app_ref=main"
```

### Arquivos relevantes

| Arquivo | Descrição |
|---------|-----------|
| `Dockerfile` | Imagem da API RTG |
| `infra/docker/docker-compose.cloud.yml` | Compose completo (Postgres + Neo4j + API) |
| `infra/terraform/aws` | Terraform para AWS |
| `infra/terraform/gcp` | Terraform para GCP |
| `infra/terraform/azure` | Terraform para Azure |
| `infra/terraform/oracle` | Terraform para Oracle Cloud |

> 🔒 **Segurança:** Restrinja a variável `admin_cidr` ao seu IP e **nunca exponha portas sensíveis** publicamente.

---

## ⚙️ Variáveis de Ambiente

| Variável | Valor Padrão |
|----------|-------------|
| `POSTGRES_URI` | `postgresql+psycopg2://rtg:rtg@localhost:5432/rtg` |
| `NEO4J_URI` | `bolt://localhost:7687` |
| `NEO4J_USER` | `neo4j` |
| `NEO4J_PASSWORD` | `neo4j` |

Copie `.env.example` para `.env` e ajuste os valores conforme seu ambiente.

---

## 🔐 Privacidade, LGPD & Auditoria

Este projeto trata conformidade como **requisito técnico**, não como acessório.

- **Anonimização por padrão** — dados pessoais são anonimizados antes de qualquer processamento
- **Acesso controlado** — identificadores sensíveis exigem ordem judicial ou MOU oficialmente assinado
- **Audit log obrigatório** — todos os acessos registram: *quem*, *quando* e *motivo*
- **PII com due diligence** — consultar equipe jurídica antes de integrar qualquer base com dados pessoais identificáveis
- **Zero facilitação** — este repositório não coleta nem distribui instruções que possam facilitar crimes

---

## 📬 Contato

| Área | Contato |
|------|---------|
| 🛠️ Responsável Técnico | [security@exemplo.org](mailto:security@exemplo.org) |
| ⚖️ Assuntos Legais / LGPD | [legal@exemplo.org](mailto:legal@exemplo.org) |

---

<p align="center">
  <sub>Construído para pesquisa responsável · LGPD-compliant · Dados sintéticos</sub>
</p>
