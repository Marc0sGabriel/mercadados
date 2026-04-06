# 🛒 Sistema de Análise de Vendas (Mercadinho)

Projeto desenvolvido como parte de um trabalho da disciplina de **Análise de Dados** da faculdade 🎓

A ideia principal é simular o funcionamento de um pequeno sistema de controle de vendas de um mercadinho, com foco em **armazenamento de dados + análise** 📊

---

## 🎯 Objetivo do Projeto

Esse projeto foi criado com o objetivo de:

* 📦 Gerenciar produtos (cadastro, edição e remoção)
* 💰 Registrar vendas
* 📊 Gerar insights importantes a partir dos dados
* 🧠 Aplicar conceitos de modelagem de dados e análise

---

## 🚀 O que o sistema faz

### 📦 Produtos

* Criar novos produtos
* Editar produtos existentes
* Remover produtos
* Listar produtos em estoque

### 🛒 Vendas

* Registrar vendas
* Atualizar estoque automaticamente

### 📊 Análise de Dados

* Produtos mais vendidos
* Produtos parados no estoque
* Dias com mais vendas
* Ticket médio
* Giro de estoque

---

## 🧱 Estrutura do Projeto

```bash
meu_projeto/
│
├── data/                # banco SQLite
│   └── database.db
│
├── notebooks/          # análises (opcional)
│
├── src/
│   ├── models/         # entidades (Produto, Venda)
│   ├── database/       # conexão e criação de tabelas
│   ├── services/       # regras de negócio
│   └── streamlit_app.py         # ponto de entrada
│
├── tests/              # testes (opcional)
├── requirements.txt    # dependências
├── README.md
└── .gitignore
```

---

## 🧠 Modelagem do Banco

O sistema usa **SQLite** 🗄️ (leve, simples e não precisa de servidor)

### Relações usadas:

* 🔹 One-to-Many → Produtos → Vendas
* 🔹 Many-to-Many → Produtos ↔ Vendas (via `item_venda`)

Isso permite análises mais completas, como:

* Qual produto vende mais
* Qual produto ficou parado
* Produtos que geraram prejuízo

---

## ⚙️ Tecnologias utilizadas

* 🐍 Python
* 🗄️ SQLite
* 📊 Pandas (para análise)
* 🎨 Streamlit (interface visual)

---

## 🧪 Como rodar o projeto

### ✅ Pré-requisitos

* Python 3.10+ instalado
* Git instalado

---

### 📥 Clonar o repositório

```bash
git clone https://github.com/Marc0sGabriel/mercadados.git
cd mercadados
```

---

### 🐍 Criar ambiente virtual (.venv)

```bash
python -m venv .venv
```

---

### ▶️ Ativar o ambiente virtual

#### Linux / Mac:

```bash
source .venv/bin/activate
```

#### Windows:

```bash
.venv\Scripts\activate
```

---

### 📦 Instalar dependências

```bash
pip install -r requirements.txt
```

---

### 🚀 Rodar o projeto

Se for via terminal:

```bash
python src/main.py
```

Se tiver interface com Streamlit:

```bash
streamlit run src/streamlit_app.py
```

---

## 📌 Gerenciar dependências

### ➕ Instalou uma nova lib?

```bash
pip install nome-da-lib
```

### ❄️ Atualizar o requirements.txt

```bash
pip freeze > requirements.txt
```

---

## 💡 Observações

* O projeto foi feito com foco em aprendizado, então algumas decisões priorizam simplicidade 🧩
* A estrutura segue uma organização básica, mas funcional
* Ideal para evoluir depois com API, frontend mais robusto ou deploy 🚀

---

## 📈 Possíveis melhorias

* Criar API com FastAPI ou Flask 🌐
* Adicionar autenticação 🔐
* Melhorar interface com dashboard mais completo 📊
* Deploy em nuvem ☁️

