from typing import List, Optional


class Nodo:

    def __init__(
        self,
        codigo: int,
        tipo: str = "tarea",
        nombre: str = "",
        prioridad: int = 3,
        fecha_venc: Optional[str] = None,
        etiquetas: Optional[List[str]] = None,
        notas: str = "",
        estado: str = "pendiente",
    ):
        self.codigo = codigo
        self.tipo = tipo
        self.nombre = nombre
        self.prioridad = prioridad
        self.fecha_venc = fecha_venc
        self.etiquetas = list(etiquetas) if etiquetas else []
        self.notas = notas
        self.estado = estado
        self.left: Optional["Nodo"] = None
        self.right: Optional["Nodo"] = None

    def actualizar(self, **campos):

        for k, v in campos.items():
            if k == "codigo":
                continue
            if hasattr(self, k):
                setattr(self, k, v)

    def __repr__(self):
        return f"Nodo(#{self.codigo} '{self.nombre}' [{self.estado}])"
