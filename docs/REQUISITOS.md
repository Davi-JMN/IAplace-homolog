##REQUISITOS FUNCIONAIS DO PROJETO
    - O assistente de IA interage com o usuário através de perguntas feitas em chat de telegram.
    - O chatbot deve responder perguntas relacionadas a problemas de programação e desenvolvimento de software, não abordando outros temas que o possam fazer alucinar.
    - O assistente deve utilizar linguagem didática e dialogar com o usuário, de modo a que a comunicação o instigue a compreender melhor seu próprio código.
    - A resposta entregue pela IA deve ser modulada através do prompt de configuração do modelo de forma que ela atue como um professor socrático, estimulando o aluno a desvendar suas dúvidas com reflexões e perguntas a respeito dos tópicos de programação que as envolvem.
    - A resposta enviada pelo chatbot não deve ter mais que duas linhas de texto.


##REQUISITOS NÃO FUNCIONAIS
    - Baixa latência na comunicação entre modelo de IA e usuário
    - A chave de API é armazenada em variáveis de ambiente para não ser exposta no repositório público ou no código fonte
    - É feito tratamento de exceções para evitar o interrompmento abrupto da execução do programa.
    - O código fonte é atualizado e mantido na pasta do projeto gitlab para fins de manutenabilidade e rastreabilidade das alterações do programa.