Sistema de Login e Lista de Tarefas com Streamlit

Aplicação web desenvolvida em Python utilizando Streamlit, com sistema simples de:

- Cadastro de usuários

- Login com validação

- Controle de sessão

- Criação de tarefas

- Exibição de tarefas em formato checkbox


 Tecnologias Utilizadas

Python 3

Streamlit

st.session_state para controle de estado

Estrutura do Projeto
/meu_projeto
│
├── projeto_site.py      # Arquivo principal (interface)
└── defs_do_site.py      # Funções e regras do sistema

Separação de responsabilidades

projeto_site.py → Interface (entrada e exibição)

defs_do_site.py → Regras de negócio (cadastro, login, tarefas)

Funcionalidades:
- cadastro

- Validação de campos obrigatórios

- Impede usuários duplicados

- Cria estrutura interna para armazenar tarefas

Login

- Verifica se o usuário existe

- Confirma senha

- Controla sessão do usuário

Área Logada

- Permite adicionar tarefas

- Exibe tarefas como checkbox

- Lista individual por usuário

Estrutura Interna de Dados

Os usuários são armazenados em memória no seguinte formato:

{
    "usuario1": {
        "senha": "123",
        "tarefas": ["Estudar Python", "Treinar"]
    }
}


Cada usuário possui:

senha

lista de tarefas

*Como Executar*
Instalar dependências
pip install streamlit

2️⃣ Executar o projeto
streamlit run projeto_site.py


O navegador será aberto automaticamente.

*****Limitações

- Dados armazenados apenas em memória

-  Ao fechar o servidor, os dados são perdidos

- Senhas não possuem criptografia

- Não utiliza banco de dados

- Projeto destinado a aprendizado.


👨‍💻 Autor

Robson Nascimento
Estudante de Análise e Desenvolvimento de Sistemas
