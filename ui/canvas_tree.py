from typing import Callable, Optional

import tkinter as tk
import customtkinter as ctk

from constants import (
    C, ESTADO_COLOR, ESTADO_LABEL, TIPO_LABEL,
    FONT_MONO_SM, FONT_NODE, FONT_NODE_MT, FONT_TITLE, FONT_UI_SMALL,
)
from models.arbol import Arbol
from models.nodo import Nodo


class CanvasArbol(ctk.CTkFrame):

    NODO_W = 168
    NODO_H = 64

    def __init__(self, parent, arbol: Arbol, on_seleccionar: Callable):
        super().__init__(parent, fg_color=C["bg"], corner_radius=0)

        self._arbol = arbol
        self._on_seleccionar = on_seleccionar
        self._seleccionado: Optional[int] = None
        self._busqueda_estado: Optional[dict] = None
        self._busqueda_after_id = None
        self._pan = [0.0, 0.0]
        self._drag = None

        self.canvas = tk.Canvas(self, bg=C["bg"], highlightthickness=0, bd=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<ButtonPress-1>", self._on_down)
        self.canvas.bind("<B1-Motion>", self._on_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_up)

    def set_seleccionado(self, codigo: Optional[int]):
        self._seleccionado = codigo

    def set_busqueda_estado(self, estado: Optional[dict]):
        self._busqueda_estado = estado

    def get_busqueda_estado(self) -> Optional[dict]:
        return self._busqueda_estado

    def cancelar_animacion(self):
        if self._busqueda_after_id:
            self.canvas.after_cancel(self._busqueda_after_id)
            self._busqueda_after_id = None

    def dibujar(self):
        self.canvas.delete("all")

        if self._arbol.root is None:
            self._dibujar_vacio()
            return

        pos = self._arbol.layout_inorden(x_step=192, y_step=118)

        xs = [p[0] for p in pos.values()]
        ys = [p[1] for p in pos.values()]
        min_x, max_x = min(xs), max(xs)
        min_y = min(ys)

        w = self.canvas.winfo_width() or 800
        ox = (w - (max_x - min_x)) / 2 - min_x + self._pan[0]
        oy = 60 - min_y + self._pan[1]

        def _aristas(n: Optional[Nodo]):
            if n is None:
                return
            px, py, _, _ = pos[n.codigo]
            for hijo in (n.left, n.right):
                if hijo is not None:
                    cx, cy, _, _ = pos[hijo.codigo]
                    color = C["line_2"]
                    if (self._busqueda_estado
                            and self._arista_en_camino(n.codigo, hijo.codigo)):
                        color = (C["done"]
                                 if self._busqueda_estado.get("fase") == "found"
                                 else C["accent"])
                    self.canvas.create_line(
                        px + ox, py + oy + self.NODO_H / 2 - 2,
                        cx + ox, cy + oy - self.NODO_H / 2 + 2,
                        fill=color, width=1.6, smooth=True,
                    )
            _aristas(n.left)
            _aristas(n.right)

        def _nodos(n: Optional[Nodo]):
            if n is None:
                return
            x, y, d, _ = pos[n.codigo]
            self._dibujar_nodo(n, x + ox, y + oy, d)
            _nodos(n.left)
            _nodos(n.right)

        _aristas(self._arbol.root)
        _nodos(self._arbol.root)

        h = self.canvas.winfo_height() or 600
        self.canvas.create_text(
            14, h - 14, anchor="sw",
            text="arrastra para mover el lienzo",
            fill=C["txt_mute"], font=FONT_MONO_SM,
        )

        if self._busqueda_estado:
            self._dibujar_banner_busqueda()

    def animar_busqueda(self, codigo: int, on_fin: Callable):
        camino, hallado = self._arbol.camino_busqueda(codigo)
        if not camino:
            return

        self.cancelar_animacion()
        self._busqueda_estado = {
            "visitados": [], "fase": "walking",
            "codigo_buscado": codigo, "ultimo": None,
        }

        def _paso(i=0):
            if i >= len(camino):
                self._busqueda_estado["fase"] = "found" if hallado else "miss"
                self._busqueda_estado["ultimo"] = camino[-1].codigo
                self.dibujar()
                on_fin(hallado.codigo if hallado else None)
                return
            self._busqueda_estado["visitados"].append(camino[i])
            self._busqueda_estado["ultimo"] = camino[i].codigo
            self.dibujar()
            self._busqueda_after_id = self.canvas.after(450, lambda: _paso(i + 1))

        _paso(0)

    def limpiar_busqueda(self):
        self.cancelar_animacion()
        self._busqueda_estado = None

    def _arista_en_camino(self, padre_codigo: int, hijo_codigo: int) -> bool:
        if not self._busqueda_estado:
            return False
        visitados = self._busqueda_estado.get("visitados", [])
        codigos = [n.codigo for n in visitados]
        for i in range(len(codigos) - 1):
            if codigos[i] == padre_codigo and codigos[i + 1] == hijo_codigo:
                return True
        return False

    def _dibujar_nodo(self, n: Nodo, cx: float, cy: float, profundidad: int):
        W, H = self.NODO_W, self.NODO_H
        x1, y1, x2, y2 = cx - W / 2, cy - H / 2, cx + W / 2, cy + H / 2
        tag = f"nodo_{n.codigo}"

        seleccionado = (self._seleccionado == n.codigo)
        en_camino = False
        es_encontrado = False
        es_miss = False
        if self._busqueda_estado:
            codigos = [v.codigo for v in self._busqueda_estado.get("visitados", [])]
            if n.codigo in codigos:
                en_camino = True
            fase = self._busqueda_estado.get("fase")
            ultimo = self._busqueda_estado.get("ultimo")
            if ultimo == n.codigo:
                if fase == "found":
                    es_encontrado = True
                elif fase == "miss":
                    es_miss = True

        if es_encontrado:
            fill, outline, ow = C["found_bg"], C["done"], 2
        elif es_miss:
            fill, outline, ow = C["miss_bg"], C["danger"], 2
        elif en_camino:
            fill, outline, ow = C["panel_3"], C["accent"], 2
        elif seleccionado:
            fill, outline, ow = C["panel_3"], C["accent"], 2
        else:
            fill, outline, ow = C["panel_2"], C["line"], 1

        r = 10
        pts = [
            x1 + r, y1, x2 - r, y1, x2, y1,
            x2, y1 + r, x2, y2 - r, x2, y2,
            x2 - r, y2, x1 + r, y2, x1, y2,
            x1, y2 - r, x1, y1 + r, x1, y1,
        ]
        self.canvas.create_polygon(pts, smooth=True, fill=fill,
                                   outline=outline, width=ow, tags=tag)

        sc = ESTADO_COLOR[n.estado]
        self.canvas.create_oval(x1 + 10, y1 + 10, x1 + 17, y1 + 17,
                                fill=sc, outline="", tags=tag)

        self.canvas.create_text(x1 + 23, y1 + 14, text=f"#{n.codigo}",
                                fill=C["txt_mute"], anchor="w",
                                font=FONT_MONO_SM, tags=tag)

        ind = "◆" if n.tipo == "proyecto" else "·"
        self.canvas.create_text(x2 - 10, y1 + 14,
                                text=f"{ind}  d:{profundidad}  h:{self._arbol._altura(n)}",
                                fill=C["txt_mute"], anchor="e",
                                font=FONT_MONO_SM, tags=tag)

        nombre = n.nombre if len(n.nombre) <= 16 else n.nombre[:15] + "…"
        self.canvas.create_text(x1 + 12, y1 + 33, text=nombre,
                                fill=C["txt"], anchor="w",
                                font=FONT_NODE, tags=tag)

        fecha = n.fecha_venc or "sin fecha"
        self.canvas.create_text(x1 + 12, y1 + 52, text=fecha,
                                fill=C["txt_mute"], anchor="w",
                                font=FONT_NODE_MT, tags=tag)

        self.canvas.create_text(x2 - 10, y1 + 52,
                                text=ESTADO_LABEL[n.estado].upper(),
                                fill=sc, anchor="e",
                                font=("Courier", 9, "bold"), tags=tag)

        self.canvas.tag_bind(tag, "<Button-1>",
                             lambda e, c=n.codigo: self._on_seleccionar(c))
        self.canvas.tag_bind(tag, "<Enter>",
                             lambda e: self.canvas.configure(cursor="hand2"))
        self.canvas.tag_bind(tag, "<Leave>",
                             lambda e: self.canvas.configure(cursor=""))

    def _on_seleccionar(self, codigo: int):
        self._on_seleccionar_cb = codigo
        self._on_seleccionar(codigo)

    def _dibujar_vacio(self):
        w = self.canvas.winfo_width() or 800
        h = self.canvas.winfo_height() or 600
        cx, cy = w / 2, h / 2
        self.canvas.create_text(cx, cy - 16, text="El árbol está vacío",
                                fill=C["txt_dim"], font=FONT_TITLE)
        self.canvas.create_text(cx, cy + 12,
                                text="Crea la primera tarea — será la raíz del proyecto.",
                                fill=C["txt_mute"], font=FONT_UI_SMALL)

    def _dibujar_banner_busqueda(self):
        s = self._busqueda_estado
        fase = s.get("fase", "walking")
        n_pasos = len(s.get("visitados", []))
        if fase == "found":
            color = C["done"]
            txt = f"✓  encontrado en {n_pasos} {'paso' if n_pasos == 1 else 'pasos'}"
        elif fase == "miss":
            color = C["danger"]
            txt = f"✕  #{s.get('codigo_buscado')} no existe  ·  {n_pasos} comparaciones"
        else:
            color = C["accent"]
            txt = f"comparando…  paso {n_pasos}"
        w = self.canvas.winfo_width() or 800

        bw, bh = 360, 30
        x1, y1 = (w - bw) / 2, 14
        x2, y2 = x1 + bw, y1 + bh
        r = 14
        pts = [x1+r,y1, x2-r,y1, x2,y1, x2,y1+r, x2,y2-r, x2,y2,
               x2-r,y2, x1+r,y2, x1,y2, x1,y2-r, x1,y1+r, x1,y1]
        self.canvas.create_polygon(pts, smooth=True, fill=C["panel_2"],
                                   outline=color, width=1.5)
        self.canvas.create_text((x1+x2)/2, (y1+y2)/2, text=txt,
                                fill=C["txt"], font=FONT_UI_SMALL)

    def _on_down(self, ev):
        self._drag = [ev.x, ev.y, False]

    def _on_drag(self, ev):
        if not self._drag:
            return
        dx = ev.x - self._drag[0]
        dy = ev.y - self._drag[1]
        if abs(dx) + abs(dy) > 3:
            self._drag[2] = True
            self._pan[0] += dx
            self._pan[1] += dy
            self._drag[0], self._drag[1] = ev.x, ev.y
            self.dibujar()

    def _on_up(self, ev):
        self._drag = None
