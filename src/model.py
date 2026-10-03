from pydantic import BaseModel, Field

class Parameter(BaseModel):
    """Describe a function parameter."""

    type: str


class FunctionDefinition(BaseModel):
    """Describe a callable function."""

    name: str
    description: str
    parameters: dict[str, Parameter] = Field(default_factory=dict)
    returns: dict[str, str]
