from pydantic import BaseModel, Field


class DeploymentCreate(BaseModel):

    application_id: int = Field(gt=0)

    version: str = Field(
        min_length=1,
        max_length=100
    )

    image: str = Field(
        min_length=1,
        max_length=500
    )