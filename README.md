# Avaliações Semanais — Projeto de Estudos

**Português** | [English](README.en.md)

![Django 5.2](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)
![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![Status](https://img.shields.io/badge/status-em%20desenvolvimento-F59E0B)

Aplicação web educacional para **avaliações semanais**, desenvolvida para estudar desenvolvimento full-stack com Django, PostgreSQL e tecnologias web fundamentais.

O objetivo é permitir que pessoas autenticadas respondam a perguntas com notas, respeitando o limite de **uma avaliação por usuário por semana**, enquanto responsáveis autorizados gerenciam perguntas e acompanham resultados.

> [!IMPORTANT]
> **Este repositório é um projeto de estudos e um protótipo em evolução.** Não é uma aplicação pronta para produção. Uma futura implementação comercial será desenvolvida e mantida separadamente. Este repositório não deve conter dados reais de clientes ou participantes.

## Funcionalidades e progresso

| Área | Situação |
| --- | --- |
| Interface HTML/CSS/JavaScript com controle de notas | ✅ Protótipo interativo |
| Integração de templates e arquivos estáticos no Django | ✅ Implementada |
| Models `Pergunta`, `Avaliacao` e `Resposta` | ✅ Implementados |
| Persistência e relacionamentos no PostgreSQL | ✅ Implementados |
| Uma avaliação por usuário e semana | ✅ Restrição de unicidade no banco |
| Uma resposta por pergunta em cada avaliação | ✅ Restrição de unicidade no banco |
| Usuários com sistema de autenticação nativo do Django | ✅ Estrutura disponível |
| Personalização do Django Admin | 🚧 Em desenvolvimento |
| Login e autorização das páginas da aplicação | 📋 Planejado |
| Envio real do formulário e gravação de respostas | 📋 Planejado |
| Histórico, médias, filtros e dashboards | 📋 Planejado |
| Validação completa das notas e segurança de produção | 📋 Planejado |

**Importante:** o formulário apresentado em `/avaliacao/` ainda **simula** o envio. Ele não salva respostas no PostgreSQL. Os registros atualmente são criados e consultados para estudo por meio do ORM e do banco de dados.

## Tecnologias

- **Back-end:** Python 3.12 e Django 5.2 LTS.
- **Banco de dados:** PostgreSQL, acessado pelo ORM do Django com Psycopg 3.
- **Front-end:** HTML, CSS e JavaScript puro.
- **Templates e estáticos:** Django Templates e Django Staticfiles.
- **Autenticação:** sistema nativo `django.contrib.auth`.
- **Configuração local:** variáveis de ambiente carregadas com `python-dotenv`.

## Modelo de dados

```mermaid
erDiagram
    USER ||--o{ AVALIACAO : realiza
    AVALIACAO ||--o{ RESPOSTA : contem
    PERGUNTA ||--o{ RESPOSTA : recebe

    USER {
        int id PK
        string username
    }
    PERGUNTA {
        bigint id PK
        string enunciado
        boolean ativa
        int ordem
        int min
        int max
    }
    AVALIACAO {
        bigint id PK
        int usuario_id FK
        date inicio_semana
        datetime data
    }
    RESPOSTA {
        bigint id PK
        bigint avaliacao_id FK
        bigint pergunta_id FK
        int nota
    }
```

Duas restrições compostas protegem a consistência dos registros:

- **`Avaliacao`** — unicidade de `(usuario, inicio_semana)`.
- **`Resposta`** — unicidade de `(avaliacao, pergunta)`.

O início da semana é representado pela **segunda-feira**. O projeto utiliza o fuso `America/Sao_Paulo`. Ainda será adicionada uma validação explícita para impedir que datas informadas manualmente não correspondam a uma segunda-feira.

## Organização do projeto

Estrutura principal, de forma resumida:

```text
.
├── config/                     # Configuração e URLs do projeto Django
├── questionarios/
│   ├── migrations/             # Histórico de alterações do banco
│   ├── templates/questionarios/ # Templates HTML
│   ├── static/questionarios/   # CSS e JavaScript
│   ├── models.py               # Pergunta, Avaliacao e Resposta
│   ├── views.py                # Views da aplicação
│   └── admin.py                # Configuração do Django Admin
└── manage.py
```

## Executando localmente

### Pré-requisitos

- Python 3.12 (versão utilizada durante os estudos).
- PostgreSQL instalado e em execução.
- Git (opcional, para clonar o repositório).

Execute os comandos a partir da pasta que contém `manage.py`.

### 1. Ambiente virtual

```bash
python3 -m venv .venv
source .venv/bin/activate
```

No Windows (PowerShell), a ativação normalmente é `.venv\Scripts\Activate.ps1`.

### 2. Dependências

Se houver um `requirements.txt` atualizado no repositório, prefira:

```bash
pip install -r requirements.txt
```

Caso ainda não exista, instale as dependências principais utilizadas neste projeto:

```bash
pip install "Django>=5.2,<5.3" "psycopg[binary]>=3,<4" python-dotenv
```

### 3. Banco de dados

Crie um banco e uma conta **locais** no PostgreSQL. Exemplo de SQL (adapte ao seu ambiente):

```sql
CREATE USER weekly_eval_user WITH PASSWORD 'substitua_por_uma_senha_local_forte';
CREATE DATABASE weekly_evaluations OWNER weekly_eval_user;
```

### 4. Variáveis de ambiente

Crie um arquivo `.env` na pasta onde fica `manage.py`:

```dotenv
DJANGO_SECRET_KEY=substitua_por_uma_chave_secreta_gerada_localmente
DJANGO_DEBUG=True
DB_NAME=weekly_evaluations
DB_USER=weekly_eval_user
DB_PASSWORD=substitua_por_uma_senha_local_forte
DB_HOST=localhost
DB_PORT=5432
```

Para gerar uma chave secreta aleatória com Django instalado:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

**Nunca faça commit de `.env`, senhas, chaves secretas, backups ou bancos contendo dados pessoais.** Verifique se `.env` e `.venv/` estão no `.gitignore`. `DJANGO_DEBUG=True` é somente para desenvolvimento local.

### 5. Migrações e execução

```bash
python manage.py migrate
python manage.py check
python manage.py runserver
```

Abra no navegador:

- **Protótipo da avaliação:** <http://127.0.0.1:8000/avaliacao/>
- **Django Admin:** <http://127.0.0.1:8000/admin/>

Para criar um superusuário local de desenvolvimento, execute:

```bash
python manage.py createsuperuser
```

A personalização das telas administrativas para os models do projeto ainda está em andamento.

## Roteiro de evolução

- [x] Estrutura do projeto Django e conexão com PostgreSQL.
- [x] Templates, CSS e interatividade com JavaScript.
- [x] Models, ForeignKeys e constraints de unicidade.
- [x] Testes exploratórios de criação, leitura e atualização via ORM.
- [ ] Personalização do Django Admin e permissões administrativas.
- [ ] Login, logout, sessões e autorização da aplicação.
- [ ] Envio de avaliações reais pelo formulário e validação no servidor.
- [ ] Histórico e visualização de resultados por usuário.
- [ ] Médias, gráficos e filtros para administradores.
- [ ] Testes automatizados, revisão de segurança e preparação para deploy.

## Contexto educacional

Este projeto é desenvolvido de forma incremental, com foco na compreensão dos conceitos de HTTP, HTML, CSS, JavaScript, Django, ORM, PostgreSQL, autenticação e integridade dos dados.

O código representa uma trajetória de aprendizado: decisões, estrutura e funcionalidades poderão mudar conforme os estudos avançarem. Não é uma demonstração de um produto comercial finalizado.

## Segurança e dados

Utilize apenas **dados fictícios** neste repositório público. Não inclua credenciais, respostas reais de participantes, dados de clientes ou configurações de produção. O código não deve ser implantado publicamente sem uma revisão de segurança e de autorização de acesso.

## Licença

Uma licença de reutilização **ainda não foi definida**. Antes de utilizar ou redistribuir o código, verifique se existe um arquivo `LICENSE` atualizado no repositório. Publicar código no GitHub não significa, por si só, conceder uma licença de reutilização.
