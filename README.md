# 🧩 Sistema Escolar - Arquitetura de Microsserviços com Flask

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.1.2-black?style=for-the-badge&logo=flask)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-orange?style=for-the-badge&logo=sqlalchemy)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue?style=for-the-badge&logo=docker)
![Microservices](https://img.shields.io/badge/Architecture-Microservices-green?style=for-the-badge&logo=microsoft)

## 📖 Descrição

Este projeto é uma **API RESTful distribuída** construída com **Flask**, **Python** e **SQLAlchemy**, organizada em **três microsserviços** independentes que se comunicam entre si via **HTTP**.  
Cada serviço possui seu próprio banco de dados, controladores e modelo de dados, promovendo **escalabilidade, isolamento e facilidade de manutenção**.

Os microsserviços são:
- **📘 ManagementService** → Gerencia Alunos, Professores e Turmas  
- **🧾 ActivityService** → Gerencia Atividades e Notas  
- **🏫 ReservationService** → Gerencia Reservas de Salas e Laboratórios  

---

## 👨‍💻 Criadores

- [Felipe Fernandes Pinto](https://github.com/felipefpinto)  
- [Bianca Almeida](https://github.com/biancalmds)  

---

## ⚙️ Tecnologias Utilizadas

- Python 3.10+  
- Flask 3.1.2  
- SQLAlchemy 2.0  
- Requests  
- Docker e Docker Compose  
- SQLite (padrão, mas pode ser substituído)  

---

## 🐳 Execução com Docker Compose

### 1️⃣ Clonando o repositório

```bash
git clone https://github.com/felipefpinto/SchoolSystem-Microservices.git
cd SchoolSystem-Microservices
```

### 2️⃣ Subindo os serviços

```bash
docker-compose up --build
```

### 3️⃣ Acessando os serviços

| Serviço | URL | Porta |
|----------|-----|-------|
| Management Service | http://localhost:3301 | 3301 |
| Activity Service | http://localhost:3302 | 3302 |
| Reservation Service | http://localhost:3303 | 3303 |

Para parar os containers:

```bash
docker-compose down
```

---

## 📚 Endpoints dos Serviços

### 🧑‍🏫 Management Service (Porta 3301)

Gerencia Alunos, Professores e Turmas.

#### **Alunos (`/alunos`)**
- `POST /alunos` → Cria um novo aluno  
- `GET /alunos` → Lista todos os alunos  
- `GET /alunos/<id>` → Busca aluno por ID  
- `PUT /alunos/<id>` → Atualiza aluno  
- `DELETE /alunos/<id>` → Exclui aluno  

#### **Professores (`/professores`)**
- `POST /professores` → Cria um professor  
- `GET /professores` → Lista professores  
- `GET /professores/<id>` → Busca por ID  
- `PUT /professores/<id>` → Atualiza professor  
- `DELETE /professores/<id>` → Remove professor  

#### **Turmas (`/turmas`)**
- `POST /turmas` → Cria uma turma  
- `GET /turmas` → Lista turmas  
- `GET /turmas/<id>` → Busca turma por ID  
- `PUT /turmas/<id>` → Atualiza turma  
- `DELETE /turmas/<id>` → Exclui turma  

---

### 🧾 Activity Service (Porta 3302)

Gerencia Atividades e Notas.

#### **Atividades (`/atividades`)**
- `POST /atividades` → Cria uma nova atividade  
- `GET /atividades` → Lista todas as atividades  
- `GET /atividades/<id>` → Busca atividade por ID  
- `PUT /atividades/<id>` → Atualiza atividade  
- `DELETE /atividades/<id>` → Exclui atividade  

#### **Notas (`/notas`)**
- `POST /notas` → Atribui nota a um aluno  
- `GET /notas` → Lista todas as notas  
- `GET /notas/<id>` → Busca nota específica  
- `PUT /notas/<id>` → Atualiza nota  
- `DELETE /notas/<id>` → Remove nota  

📘 **Validações:**  
O serviço de notas faz requisições HTTP para o **managementService** para verificar se o aluno existe antes de registrar ou atualizar notas.

---

### 🏫 Reservation Service (Porta 3303)

Gerencia Reservas de Salas e Laboratórios.

#### **Reservas (`/reservas`)**
- `POST /reservas` → Cria uma reserva  
- `GET /reservas` → Lista todas as reservas  
- `GET /reservas/<id>` → Busca reserva por ID  
- `PUT /reservas/<id>` → Atualiza reserva  
- `DELETE /reservas/<id>` → Remove reserva  

📘 **Validações:**  
O serviço consulta o **managementService** para validar se a turma associada existe antes de criar ou atualizar reservas.

---

## 🧱 Estrutura do Projeto

```
📦 SchoolSystem-Microservices/
├── activityService/
│   ├── app.py
│   ├── config.py
│   ├── controllers/
│   │   ├── atividade_control.py
│   │   └── nota_control.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├──atividade.py
│   │   └── nota.py
│   ├── helpers/
│   │   └── date_converter.py
│   ├── static/
│   │   └── doc/
│   │       └── doc_swagger.yaml
│   ├── requirements.txt
│   ├── Dockerfile
│   └── instance/
│       └── atividade.db
│
├── managementService/
│   ├── app.py
│   ├── config.py
│   ├── controllers/
│   │   ├── aluno_control.py
│   │   ├── professor_control.py
│   │   └── turma_control.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── aluno.py
│   │   ├── professor.py
│   │   └── turma.py
│   ├── helpers/
│   │   ├── age_calculator.py
│   │   └── date_converter.py
│   ├── static/
│   │   └── doc/
│   │       └── doc_swagger.yaml
│   ├── requirements.txt
│   ├── Dockerfile
│   └── instance/
│       └── gerenciamento.db
│
├── reservationService/
│   ├── app.py
│   ├── config.py
│   ├── controllers/
│   │   └── reserva_control.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── reserva.py
│   ├── helpers/
│   │   └── date_converter.py
│   ├── static/
│   │   └── doc/
│   │       └── doc_swagger.yaml
│   ├── requirements.txt
│   ├── Dockerfile
│   └── instance/
│       └── reservas.db
│
└── docker-compose.yml
```

---

## 🧩 Comunicação Entre Serviços

- `activityService → managementService`: valida alunos e atividades.  
- `reservationService → managementService`: valida turmas.  

A comunicação é feita via **HTTP REST (Requests)**.

---

## 🧠 Boas Práticas

✅ Estrutura modular (Blueprints)  
✅ Separação completa entre serviços  
✅ Comunicação via REST  
✅ Retornos JSON padronizados  
✅ Tratamento de exceções e rollback automático  
✅ Fácil deploy com Docker Compose  

---

# SchoolSystem-Microservices
