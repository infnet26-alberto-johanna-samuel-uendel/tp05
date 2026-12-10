from pydantic import BaseModel, ConfigDict, Field

# modelo da requisição da rota de conversa com memória
class ChatRequest(BaseModel):
    # Não aceita campos extras além dos definidos aqui (se mandar outro campo, dá erro)
    model_config = ConfigDict(extra="forbid")   # não aceita campo a mais

    # Texto da mensagem que vai ser analisada (description e examples aparecem no /docs)
    message: str = Field(
        description="Mensagem do cliente para conversar com o agente",
        examples=["My name is Student"],          # exemplo que aparece no Swagger
    )