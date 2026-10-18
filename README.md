# 🤖 IAplace

> *Seja bem vindo ao IAplace!*

![Logo do Projeto](assets/logoChatBot.png)

## 👥 Equipe

| Nome Completo | Usuário GitLab | E-mail | Papel Principal na Equipe |
|---------------|----------------|--------|---------------------------|
| João Vitor Marques | @joao | jvmcengcp@gmail.com | Scrum Master & Dev FrontEnd |
| Davi José Miranda | @DaviJ | davijosemiranda43@gmail.com | Dev Backend & Quality Assurance |
| Samuel Brum | @Sam | samuel.brum66@gmail.com | Product Owner & Dev Backend |

## 🛠️ Stack Tecnológica

- **Linguagem:** Python
- **Framework:** Streamlit
- **Interface:** Web
- **Provedor de LLM:** Gemini

## 📖 Sobre o Projeto

O nosso agente IAplace irá ajudar os estudantes em seu dia a dia. Muitas vezes, ao estudar, precisamos tirar dúvidas, aprender novas tecnologias ou simplesmente revisar certos conteúdos — e o IAplace está aqui para isso!
Ele será um agente que auxiliará nos estudos de forma muito mais didática do que temos atualmente. Seu foco é explicar o que acontece por trás de cada conteúdo, para que o aluno compreenda com facilidade e aprenda de maneira mais profunda.

## 🚀 Como Executar

### 1. Pré-requisitos
Certifique-se de ter instalado em sua máquina:
- [Git](https://git-scm.com/)
- [Python](https://www.python.org/)

### 2. Baixar o projeto (Clonar)
Abra o terminal e execute os comandos abaixo para clonar o repositório e entrar na pasta:
`git clone https://git.juninho.com.br/joao/cemig-02.git`
`cd cemig-02`

### 3. Instalar as Dependências
Com o ambiente virtual ativado, instale as bibliotecas necessárias para o funcionamento da IA e da interface web:
`pip install -r requirements.txt`

### 4. Configurar as Variáveis de Ambiente
Por questões de segurança, a chave da API da Google não é compartilhada no código-fonte. Crie um arquivo chamado `.env` na raiz do projeto e adicione a sua chave:
`GEMINI_API_KEY="sua_chave_da_api_aqui"`

### 5. Executar a Validação do Motor de Diálogo (Backend)
Para testar o isolamento do System Prompt e o histórico de memória (Multi-turn Context) no terminal, execute:
`python src/tests/test_dialogo.py`

### 6. Executar a Interface Web
Para abrir o assistente no seu navegador via Streamlit, execute:
`streamlit run app.py`

## 📄 Licença

*Todos direitos reservados - 2026*