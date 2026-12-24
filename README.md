# TaskFlow API
 
API de gerenciamento de projetos em FastAPI: usuários criam organizações, convidam membros, gerenciam projetos e acompanham tarefas.
 
> **Status:** em desenvolvimento. Hoje a API cobre cadastro, login e logout.
 
## Stack
 
| Em uso | Planejado |
| --- | --- |
| FastAPI, Pydantic | Redis (cache e sessões) |
| PostgreSQL, SQLAlchemy 2 (async), Alembic | RabbitMQ (mensageria) |
| JWT (PyJWT), bcrypt | PyOTP (2FA) |
| Docker Compose (PostgreSQL), Pytest, Ruff, Pylint | Dockerfile da API |
 
## Como rodar
 
Requisitos: Python 3.14+, [uv](https://docs.astral.sh/uv/) e Docker.
 
```bash
git clone https://github.com/gustavogvbs/taskflow-fastapi.git
cd taskflow-fastapi
uv sync
```
 
Crie um arquivo `.env` na raiz:
 
```env
POSTGRES_USER=taskflow
POSTGRES_PASSWORD=taskflow
POSTGRES_DB=taskflow
POSTGRES_PORT=5432
DB_HOST=localhost
 
JWT_SECRET_KEY=troque-por-uma-chave-longa-e-aleatoria
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=15
 
APP_HOST=0.0.0.0
APP_PORT=3001
APP_ENV=development
```
 
Suba o banco, aplique as migrations e inicie a API:
 
```bash
docker compose up -d
uv run alembic upgrade head
uv run python run.py
```
 
Documentação interativa: `http://localhost:3001/docs`
 
### Testes e qualidade
 
```bash
uv run python -m pytest
uv run ruff check .
uv run pylint src
```
 
## Endpoints
 
| Método | Rota | Corpo | Sucesso |
| --- | --- | --- | --- |
| POST | `/auth/sign-up` | `name`, `full_name`, `email`, `password` | 201 |
| POST | `/auth/sign-in` | `email`, `password` | 200 |
| POST | `/auth/sign-out` | sem corpo | 204 |
 
A senha do cadastro precisa de no mínimo 8 caracteres, com maiúscula, minúscula, número e caractere especial.
 
O login e o cadastro gravam o cookie `access_token` (`HttpOnly`, `SameSite=Lax` e `Secure` em produção).
 
## Estrutura
 
```
src/
├── controllers/   # regras de negócio
├── core/          # configurações e variáveis de ambiente
├── drivers/       # JWT, senha e cookies
├── errors/        # erros HTTP
├── main/          # servidor, rotas e composers
├── models/        # entidades, repositórios e conexão
├── schemas/       # validação de entrada
└── views/         # adaptação entre HTTP e controllers
migrations/        # Alembic
```
 
Fluxo de uma requisição: `rota → view → controller → repository → banco`
 
## Roadmap
 
### 1. Autenticação e segurança
 
- [x] Cadastro de usuários
- [x] Login e logout
- [x] Hash de senhas (bcrypt)
- [ ] Access Token e Refresh Token (só o Access Token existe)
- [ ] Rotas protegidas
- [ ] Recuperação de senha por e-mail
- [ ] Confirmação de e-mail
- [ ] 2FA com TOTP (Google ou Microsoft Authenticator)
- [ ] Códigos de recuperação do 2FA
- [ ] Gerenciamento de sessões e dispositivos
- [ ] Revogação de Refresh Tokens
 
### 2. CRUD e gerenciamento
 
- [ ] CRUD de usuários
- [ ] CRUD de organizações
- [ ] CRUD de projetos
- [ ] CRUD de tarefas
- [ ] CRUD de comentários
- [ ] Upload de arquivos
- [ ] Paginação, filtros e ordenação
- [ ] Soft delete
- [ ] Permissões por cargo (RBAC)
 
| Permissão | Admin | Manager | Member |
| --- | :-: | :-: | :-: |
| Criar projeto | ✅ | ✅ | ❌ |
| Excluir projeto | ✅ | ✅ | ❌ |
| Criar tarefa | ✅ | ✅ | ✅ |
| Convidar membros | ✅ | ✅ | ❌ |
| Excluir organização | ✅ | ❌ | ❌ |
 
### 3. Recursos avançados
 
- [ ] Cache com Redis
- [ ] Processamento assíncrono com RabbitMQ
- [ ] E-mails em background
- [ ] Notificações em tempo real (WebSocket)
- [ ] Logs de auditoria
- [ ] Rate limiting
- [ ] Agendamento de tarefas
- [ ] Exportação de relatórios
 
Fluxo planejado para a criação de uma tarefa:
 
```mermaid
flowchart LR
    A[POST /tasks] --> B[FastAPI valida e persiste]
    B --> C[RabbitMQ publica o evento]
    C --> D[E-mail aos responsáveis]
    C --> E[Notificação em tempo real]
```
 
### Qualidade e deploy
 
- [ ] Testes unitários e de integração
- [ ] Logs e tratamento de erros
- [ ] Dockerfile e Docker Compose completo
- [ ] Publicação da API
 
