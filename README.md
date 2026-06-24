<div align="center">
# 🤖 TalentFlow AI
 
**Assistente inteligente de recrutamento com IA Generativa**
 
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![Azure OpenAI](https://img.shields.io/badge/Azure_OpenAI-GPT--4-0078D4?style=for-the-badge&logo=microsoft-azure&logoColor=white)](https://azure.microsoft.com/en-us/products/ai-services/openai-service)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
 
> Converse em linguagem natural com uma base de candidatos. Busque, analise e compare perfis com a inteligência de um modelo de linguagem de última geração.
 
</div>
---
 
## 📌 Sobre o projeto
 
O **TalentFlow AI** é um chatbot voltado para recrutadores que precisam navegar por grandes bases de candidatos de forma rápida e intuitiva. Em vez de filtros manuais, o usuário simplesmente conversa: *"Quais candidatos têm experiência com Python e moram em São Paulo?"* — e o sistema responde com as informações relevantes, como um assistente humano faria.
 
A aplicação combina uma interface web construída com **Flask**, uma base de dados local em **SQLite** e o poder dos modelos da **Azure OpenAI** para interpretar perguntas em linguagem natural e retornar respostas contextualizadas.
 
---
 
## ✨ Funcionalidades
 
- 💬 **Chat em linguagem natural** — faça perguntas livres sobre candidatos sem precisar de filtros técnicos
- 🔍 **Busca inteligente** — o modelo interpreta a intenção da pergunta e consulta a base de dados automaticamente
- 📊 **Análise e comparação de perfis** — peça para o assistente comparar candidatos por habilidades, experiência ou localização
- 🗄️ **Banco de dados local** — candidatos fictícios gerados automaticamente na primeira execução para demonstração imediata
- 🌐 **Interface web** — acessível pelo navegador, sem necessidade de instalar nada além das dependências Python
---
 
## 🛠️ Tecnologias utilizadas
 
| Camada | Tecnologia |
|---|---|
| Linguagem | Python 3.10+ |
| Framework Web | Flask |
| IA Generativa | Azure OpenAI (GPT-4) |
| Banco de Dados | SQLite |
| Gerenciamento de variáveis | python-dotenv |
| Dependências | openai, pandas, colorama |
 
---
 
## 🚀 Como executar localmente
 
### Pré-requisitos
 
- Python 3.10 ou superior
- Conta com acesso à **Azure OpenAI** e uma implantação (deployment) configurada
- Git
### 1. Clone o repositório
 
```bash
git clone https://github.com/WilltheTwo/talentflow_ia.git
cd talentflow_ia
```
 
### 2. Instale as dependências
 
```bash
pip install -r requirements.txt
```
 
### 3. Configure as variáveis de ambiente
 
Renomeie o arquivo `.env` ou crie um novo com as seguintes variáveis:
 
```env
AZURE_OPENAI_API_KEY=sua_chave_aqui
AZURE_OPENAI_ENDPOINT=https://seu-recurso.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=nome-do-seu-deployment
AZURE_OPENAI_API_VERSION=2024-02-01
```
 
### 4. Inicie o servidor
 
```bash
python server.py
```
 
Acesse no navegador: **http://localhost:5000**
 
> Na primeira execução, o banco de dados é criado automaticamente e populado com dados fictícios de candidatos para demonstração.
 
---
 
## 📁 Estrutura do projeto
 
```
talentflow_ia/
├── app/
│   ├── chatbot.py       # Lógica de integração com a Azure OpenAI
│   └── database.py      # Criação e gerenciamento do banco SQLite
├── web/
│   ├── templates/       # Templates HTML (interface do chat)
│   └── static/          # CSS e JavaScript da interface
├── server.py            # Ponto de entrada da aplicação Flask
├── requirements.txt     # Dependências do projeto
└── .env                 # Variáveis de ambiente (não versionado)
```
 
---
 
## 💡 Como funciona
 
```
Usuário digita uma pergunta
        ↓
Flask recebe via POST /chat
        ↓
chatbot.py envia a mensagem + contexto para a Azure OpenAI
        ↓
O modelo interpreta a intenção e consulta o banco de dados
        ↓
A resposta é formatada e retornada ao usuário em linguagem natural
```
 
O chatbot mantém o contexto da conversa, permitindo perguntas de acompanhamento como *"e desses, quais têm inglês avançado?"* sem precisar repetir o contexto anterior.
 
---

<div align="center">
Desenvolvido por **[Willian](https://github.com/WilltheTwo)** · Feito com 🤖 e ☕
 
</div>
