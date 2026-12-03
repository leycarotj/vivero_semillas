from pydantic import BaseModel, Field, field_validator


class LoteCrear(BaseModel):
    nombre_cultivo: str = Field(..., max_length=100)
    area_m2: float = Field(..., gt=0)
    descripcion: str = Field(default="", max_length=255)
    cantidad_semillas: int = Field(..., gt=0)

    @field_validator("nombre_cultivo")
    @classmethod
    def validar_nombre_cultivo(cls, valor: str) -> str:
        limpio = valor.strip()
        if not limpio:
            raise ValueError("El nombre del cultivo es obligatorio y no puede ser solo espacios.")
        return limpio

    @field_validator("descripcion")
    @classmethod
    def limpiar_descripcion(cls, valor: str) -> str:
        return valor.strip()


class LoteRespuesta(BaseModel):
    id: int
    nombre_cultivo: str
    area_m2: float
    descripcion: str
    cantidad_semillas: int