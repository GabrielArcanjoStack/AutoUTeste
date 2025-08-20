Autor

Gabriel Arcanjo Garrido

GitHub: (https://github.com/noxxcanjo)

LinkedIn: (https://www.linkedin.com/in/gabriel-arcanjo-74783b225)

AutoU - Assistente de Emails 🤖 - Teste Gabriel Arcanjo Garrido 11987503790
Descrição do Projeto

AutoU é um assistente de emails desenvolvido em Python (Flask) com um frontend simples em HTML, CSS e JavaScript, voltado para classificar e responder mensagens automaticamente. A aplicação simula um robô de atendimento chamado Gabriel Arcanjo Garrido (no caso eu memso), capaz de identificar categorias de emails e gerar respostas éticas e profissionais.

Funcionalidades

Classificação de emails em categorias pré-definidas.

Resposta automática baseada na categoria do email.

Interface web simples para digitar ou colar emails.

Mensagens de alerta e incentivo para melhorar a experiência do usuário.

Sistema offline, sem depender de APIs externas

⚠️ Limitação: O projeto foi desenvolvido sem integração com a API do ChatGPT devido a problemas de conexão. Para compensar, criei um classificador offline com aproximadamente 60 mensagens de treinamento para identificar categorias como: Produtivo, Urgente, Solicitação de Informação, Elogio, Reclamação, Improdutivo, Saudação e Desconhecido. 

Tecnologias Utilizadas

Python 3

Flask (para criar a API)

Flask-CORS (para permitir comunicação entre frontend e backend)

scikit-learn (para classificação de texto offline)

Tailwind CSS (para estilização do frontend)

JavaScript (para requisições e interação com a API)

Pré-requisitos

Python 3.9+

Git (opcional, se quiser clonar o projeto)


#1 Clonar ou baixar o projeto:

git clone <URL_DO_PROJETO>
cd autou-case


2#Criar e ativar o ambiente virtual:

python -m venv venv
.\venv\Scripts\Activate.ps1
# ou no Linux/macOS
# source venv/bin/activate


3#Instalar dependências:

pip install --upgrade pip
pip install flask flask-cors scikit-learn numpy


4#Rodar o backend:

cd backend
python app.py


O servidor Flask irá iniciar em http://127.0.0.1:5000/

Abrir o frontend:

Abra frontend/index.html no navegador.

Digite ou cole uma mensagem e clique em "Enviar".

O chat mostrará a categoria da mensagem e a resposta gerada pelo robô.

Aqui estão elas> 

# Produtivo
    "preciso de ajuda com meu acesso",
    "erro ao tentar login",
    "como posso atualizar meus dados?",
    "envie o relatório do projeto",
    "verifique os arquivos enviados",
    "qual o status da entrega?",
    "agende uma reunião para amanhã",
    "confirme os detalhes do contrato",
    "preciso aprovar o orçamento",
    "atualize as informações do cliente",
    
# Urgente
    "preciso de suporte urgente",
    "o sistema caiu agora",
    "não consigo acessar minha conta",
    "erro crítico no servidor",
    "pedido atrasado, preciso de solução",
    "problema grave no aplicativo",
    "serviço interrompido, resolva rápido",
    "falha de pagamento urgente",
    
# Solicitação de Informação
    "qual status da minha solicitação",
    "poderia me enviar o relatório?",
    "quais são os próximos passos?",
    "posso ter mais detalhes sobre o produto?",
    "quando será a entrega?",
    "como faço para alterar meu cadastro?",
    "tem instruções para usar o sistema?",
    "quero saber sobre a atualização",
    
# Elogio
    "parabéns pelo excelente trabalho",
    "muito obrigado pelo atendimento",
    "adorei a apresentação",
    "ótimo suporte da equipe",
    "fiquei satisfeito com o serviço",
    "excelente produto, recomendo",
    "vocês são incríveis!",
    "gostei muito da atenção dada",
    
 # Reclamação
    "estou insatisfeito com o serviço",
    "o produto chegou danificado",
    "atendimento ruim",
    "não resolveram meu problema",
    "pedido chegou atrasado",
    "o sistema não funciona corretamente",
    "experiência negativa com o suporte",
    
 # Improdutivo / social
    "feliz natal e boas festas",
    "boa tarde, apenas passando para cumprimentar",
    "como você está hoje?",
    "olá, tudo bem?",
    "bom dia!",
    "boa noite, pessoal",
    
 # Saudação
    "oi",
    "olá",
    "bom dia",
    "boa tarde",
    "boa noite",
    
 # Desconhecido
    "qwerty asdf",
    "?????",
    "123456",
    "ajuda!",
    "blablabla",
    "mensagem sem sentido"