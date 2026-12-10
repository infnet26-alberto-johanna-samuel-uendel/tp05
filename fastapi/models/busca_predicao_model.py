from pydantic import BaseModel, ConfigDict, Field

class BuscaPredicao(BaseModel):
    model_config = ConfigDict(extra="forbid")  # não aceita campo a mais

    prediction_id: int = Field(
        description="ID da predição que o cliente quer consultar",
        examples=[1],
    )