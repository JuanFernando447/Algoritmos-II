from typing import Callable, Dict, List, Optional, Tuple

from models.nodo import Nodo


class Arbol:

    def __init__(self):
        self.root: Optional[Nodo] = None

    def insertar(self, datos: dict) -> bool:

        nuevo = Nodo(**datos)
        ok, self.root = self._insertar(self.root, nuevo)
        return ok

    def _insertar(self, nodo: Optional[Nodo], nuevo: Nodo) -> Tuple[bool, Optional[Nodo]]:
        if nodo is None:
            return True, nuevo
        if nuevo.codigo < nodo.codigo:
            ok, nodo.left = self._insertar(nodo.left, nuevo)
            return ok, nodo
        if nuevo.codigo > nodo.codigo:
            ok, nodo.right = self._insertar(nodo.right, nuevo)
            return ok, nodo
        return False, nodo

    def buscar(self, codigo: int) -> Optional[Nodo]:
        return self._buscar(self.root, codigo)

    def _buscar(self, nodo: Optional[Nodo], codigo: int) -> Optional[Nodo]:
        if nodo is None:
            return None
        if codigo == nodo.codigo:
            return nodo
        if codigo < nodo.codigo:
            return self._buscar(nodo.left, codigo)
        return self._buscar(nodo.right, codigo)

    def camino_busqueda(self, codigo: int) -> Tuple[List[Nodo], Optional[Nodo]]:

        camino: List[Nodo] = []
        encontrado = self._camino(self.root, codigo, camino)
        return camino, encontrado

    def _camino(self, nodo, codigo, camino):
        if nodo is None:
            return None
        camino.append(nodo)
        if codigo == nodo.codigo:
            return nodo
        if codigo < nodo.codigo:
            return self._camino(nodo.left, codigo, camino)
        return self._camino(nodo.right, codigo, camino)

    def eliminar(self, codigo: int) -> bool:
        ok, self.root = self._eliminar(self.root, codigo)
        return ok

    def _eliminar(self, nodo: Optional[Nodo], codigo: int) -> Tuple[bool, Optional[Nodo]]:
        if nodo is None:
            return False, None
        if codigo < nodo.codigo:
            ok, nodo.left = self._eliminar(nodo.left, codigo)
            return ok, nodo
        if codigo > nodo.codigo:
            ok, nodo.right = self._eliminar(nodo.right, codigo)
            return ok, nodo

        if nodo.left is None:
            return True, nodo.right
        if nodo.right is None:
            return True, nodo.left

        sucesor = self._minimo(nodo.right)
        nodo.codigo = sucesor.codigo
        nodo.tipo = sucesor.tipo
        nodo.nombre = sucesor.nombre
        nodo.prioridad = sucesor.prioridad
        nodo.fecha_venc = sucesor.fecha_venc
        nodo.etiquetas = list(sucesor.etiquetas)
        nodo.notas = sucesor.notas
        nodo.estado = sucesor.estado
        _, nodo.right = self._eliminar(nodo.right, sucesor.codigo)
        return True, nodo

    def _minimo(self, nodo: Nodo) -> Nodo:

        if nodo.left is None:
            return nodo
        return self._minimo(nodo.left)

    def inorden(self) -> List[Nodo]:
        out: List[Nodo] = []
        self._inorden(self.root, out)
        return out

    def _inorden(self, nodo, out):
        if nodo is None:
            return
        self._inorden(nodo.left, out)
        out.append(nodo)
        self._inorden(nodo.right, out)

    def preorden(self) -> List[Nodo]:
        out: List[Nodo] = []
        self._preorden(self.root, out)
        return out

    def _preorden(self, nodo, out):
        if nodo is None:
            return
        out.append(nodo)
        self._preorden(nodo.left, out)
        self._preorden(nodo.right, out)

    def postorden(self) -> List[Nodo]:
        out: List[Nodo] = []
        self._postorden(self.root, out)
        return out

    def _postorden(self, nodo, out):
        if nodo is None:
            return
        self._postorden(nodo.left, out)
        self._postorden(nodo.right, out)
        out.append(nodo)

    def contar(self) -> int:
        return self._contar(self.root)

    def _contar(self, nodo) -> int:
        if nodo is None:
            return 0
        return 1 + self._contar(nodo.left) + self._contar(nodo.right)

    def altura(self) -> int:
        return self._altura(self.root)

    def _altura(self, nodo) -> int:
        if nodo is None:
            return 0
        return 1 + max(self._altura(nodo.left), self._altura(nodo.right))

    def profundidad(self, codigo: int) -> int:

        return self._profundidad(self.root, codigo, 0)

    def _profundidad(self, nodo, codigo, d):
        if nodo is None:
            return -1
        if nodo.codigo == codigo:
            return d
        if codigo < nodo.codigo:
            return self._profundidad(nodo.left, codigo, d + 1)
        return self._profundidad(nodo.right, codigo, d + 1)

    def buscar_por_texto(self, texto: str) -> List[Nodo]:

        t = (texto or "").lower().strip()
        out: List[Nodo] = []
        if not t:
            return out
        self._buscar_por_texto(self.root, t, out)
        return out

    def _buscar_por_texto(self, nodo, t, out):
        if nodo is None:
            return
        self._buscar_por_texto(nodo.left, t, out)
        if (t in nodo.nombre.lower()
                or t in nodo.notas.lower()
                or any(t in e.lower() for e in nodo.etiquetas)):
            out.append(nodo)
        self._buscar_por_texto(nodo.right, t, out)

    def filtrar(self, predicado: Callable[[Nodo], bool]) -> List[Nodo]:

        out: List[Nodo] = []
        self._filtrar(self.root, predicado, out)
        return out

    def _filtrar(self, nodo, pred, out):
        if nodo is None:
            return
        self._filtrar(nodo.left, pred, out)
        if pred(nodo):
            out.append(nodo)
        self._filtrar(nodo.right, pred, out)

    def conteo_por_estado(self) -> Dict[str, int]:

        c = {"pendiente": 0, "en_curso": 0, "hecho": 0}
        self._conteo_estado(self.root, c)
        return c

    def _conteo_estado(self, nodo, c):
        if nodo is None:
            return
        c[nodo.estado] = c.get(nodo.estado, 0) + 1
        self._conteo_estado(nodo.left, c)
        self._conteo_estado(nodo.right, c)

    def layout_inorden(self, x_step: int = 200, y_step: int = 120) -> Dict[int, Tuple[int, int, int, int]]:

        pos: Dict[int, Tuple[int, int, int, int]] = {}
        contador = [0]

        def _rec(nodo: Optional[Nodo], depth: int):
            if nodo is None:
                return
            _rec(nodo.left, depth + 1)
            i = contador[0]
            pos[nodo.codigo] = (i * x_step, depth * y_step, depth, i)
            contador[0] += 1
            _rec(nodo.right, depth + 1)

        _rec(self.root, 0)
        return pos
