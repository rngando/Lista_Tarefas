# 📝 TODO: Gestor de Tarefas
 
Um CRUD bem básico, novamente com foco em aprimorar os meus estudos de programação backend.
 
## Tecnologias utilizadas
 
- **Flask**: framework web
- **SQLAlchemy 2.x**: ORM
- **SQLite**: base de dados
- **python-dotenv**: variáveis de ambiente
 
## 📄 Templates
 
- [✔️] `base.html`: layout base (herdado pelos outros)
- [✔️] `index.html`: lista de tarefas
- [✔️] `create.html`: formulário de criação
- [✔️] `detail.html`: detalhe da tarefa
- [✔️] `edit.html`: formulário de edição
 
---
 
## 🛣️ Rotas
 
| Estado | Método | URL | Descrição |
|:------:|--------|-----|-----------|
| [✔️] | `GET` | `/` | Listar todas as tarefas |
| [✔️] | `GET`, `POST` | `/tasks/create` | Mostrar o formulário e criar a tarefa |
| [✔️] | `GET` | `/tasks/<int:task_id>` | Ver uma tarefa |
| [✔️] | `GET`, `POST` | `/tasks/<int:task_id>/edit` | Editar uma tarefa (inclui marcar/desmarcar como concluída) |
| [✔️] | `POST` | `/tasks/<int:task_id>/delete` | Eliminar uma tarefa |
| [✔️] | `POST` | `/tasks/<int:task_id>/complete` | Marcar como concluída |
 
---
 
## 🗄️ Modelo: `Task` (tabela `tasks`)
 
| Campo | Tipo | Notas |
|-------|------|-------|
| `id` | Integer | Chave primária |
| `title` | String(100) | Obrigatório |
| `description` | Text | Opcional |
| `is_completed` | Boolean | Padrão: `False` |
| `created_at` | DateTime | Definido na criação |
| `updated_at` | DateTime | Atualizado a cada edição |
 
---
 
## 1. Requisitos
 
- Python 3.10 ou superior
- pip
 
## 2. Instalação
 
Na pasta `Lista_Tarefas`, cria e ativa o ambiente virtual:
 
```bash
python3 -m venv .venv
```
 
No Linux/macOS:
 
```bash
source .venv/bin/activate
```
 
No Windows:
 
```powershell
.venv\Scripts\activate
```
 
Instala as dependências:
 
```bash
pip install -r requirements.txt
```
 
## 3. Configuração (`.env`)
 
Cria um ficheiro `.env` na raiz do projeto:
 
```env
SECRET_KEY=uma-chave-aleatoria-e-longa
```
 
Para gerar a chave:
 
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```
 
 
## 4. Executar
 
Dentro da pasta `Lista_Tarefas`:
 
```bash
flask --app app run --debug
```
 
O servidor corre em `http://127.0.0.1:5000/`.
 
A base de dados `task.db` é criada automaticamente na pasta onde corres o comando.
 