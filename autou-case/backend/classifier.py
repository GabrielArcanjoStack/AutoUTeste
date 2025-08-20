import re
import random
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# ------------------------------
# Dados de treinamento (≈60 mensagens)
# ------------------------------
train_data = [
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
]

train_labels = (
    ["Produtivo"]*10 +
    ["Urgente"]*8 +
    ["Solicitação de Informação"]*8 +
    ["Elogio"]*8 +
    ["Reclamação"]*7 +
    ["Improdutivo"]*6 +
    ["Saudação"]*5 +
    ["Desconhecido"]*6
)

# ------------------------------
# Pré-processamento
# ------------------------------
def preprocess(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    return text.strip()

# ------------------------------
# Vetorizador e modelo
# ------------------------------
vectorizer = CountVectorizer()
X_train = vectorizer.fit_transform([preprocess(t) for t in train_data])
model = MultinomialNB()
model.fit(X_train, train_labels)

# ------------------------------
# Classificação
# ------------------------------
def classify_email(text: str) -> str:
    text_proc = preprocess(text)
    X_test = vectorizer.transform([text_proc])
    predicted_proba = model.predict_proba(X_test)[0]
    predicted_label = model.classes_[predicted_proba.argmax()]
    if max(predicted_proba) < 0.6:
        return "Desconhecido"
    return predicted_label

# ------------------------------
# Resposta do robô
# ------------------------------
def generate_response(category: str, text: str) -> str:
    responses = {
        "Produtivo": [
            "Sua mensagem foi recebida. Nossa equipe analisará e retornará em breve.",
            "Obrigado pelo contato! Estamos processando sua solicitação."
        ],
        "Urgente": [
            "Recebemos sua mensagem urgente e vamos priorizar o atendimento.",
            "Sua solicitação urgente está sendo analisada imediatamente."
        ],
        "Solicitação de Informação": [
            "Agradecemos sua solicitação. Em breve forneceremos as informações necessárias.",
            "Sua pergunta foi registrada e nosso time responderá rapidamente."
        ],
        "Elogio": [
            "Muito obrigado pelo seu elogio! Ficamos felizes em ajudar.",
            "Agradecemos suas palavras! Isso nos motiva a continuar oferecendo um bom serviço."
        ],
        "Reclamação": [
            "Lamentamos o inconveniente. Vamos analisar sua reclamação e entrar em contato em breve.",
            "Sua reclamação foi registrada e nossa equipe fará o possível para resolver."
        ],
        "Improdutivo": [
            "Obrigado pela sua mensagem! Não é necessário retorno neste momento.",
            "Recebido! Apenas para registro, sem ação necessária."
        ],
        "Saudação": [
            "Olá! Que bom te ver por aqui.",
            "Oi! Espero que esteja tendo um bom dia."
        ],
        "Desconhecido": [
            "Desculpe, não consegui entender sua mensagem. Por favor, digite algo relacionado aos tópicos esperados.",
            "Não reconhecemos esta mensagem. Tente enviar uma solicitação, elogio ou reclamação."
        ]
    }
    return random.choice(responses.get(category, ["Mensagem recebida."]))
