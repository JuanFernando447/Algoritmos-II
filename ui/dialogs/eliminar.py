from typing import Callable

import customtkinter as ctk

from constants import C, FONT_UI, FONT_UI_BOLD, FONT_UI_SMALL, FONT_MONO
from models.nodo import Nodo
from models.arbol import Arbol


class DialogoEliminar(ctk.CTkToplevel):

    def __init__(self, parent, arbol: Arbol, nodo: Nodo, on_eliminado: Callable):
        super().__init__(parent)
        self.title("Eliminar nodo")
        self.geometry("400x220")
        self.configure(fg_color=C["panel"])
        self.transient(parent)
        self.grab_set()

        self._arbol = arbol
        self._nodo = nodo
        self._on_eliminado = on_eliminado

        cuenta = arbol._contar(nodo)

        ctk.CTkLabel(self, text="Eliminar nodo del árbol", font=FONT_UI_BOLD,
                     text_color=C["txt"]).pack(pady=(18, 4))
        ctk.CTkLabel(
            self, text=f"#{nodo.codigo}  ·  {nodo.nombre}",
            font=FONT_MONO, text_color=C["txt_dim"]).pack(pady=2)

        info = (f"El subárbol contiene {cuenta} nodos. Si este nodo\n"
                f"tiene hijos, se reemplazará por el sucesor in-orden\n"
                f"y SOLO se eliminará la entrada actual — sus hijos\n"
                f"se conservan en el árbol.")
        ctk.CTkLabel(self, text=info, font=FONT_UI_SMALL,
                     text_color=C["txt_mute"], justify="center").pack(pady=8)

        foot = ctk.CTkFrame(self, fg_color="transparent")
        foot.pack(fill="x", pady=10, padx=16)

        ctk.CTkButton(foot, text="Cancelar", font=FONT_UI, height=32,
                      corner_radius=8, fg_color="transparent",
                      hover_color=C["panel_3"], border_color=C["line"],
                      border_width=1, text_color=C["txt"],
                      command=self.destroy).pack(side="right", padx=4)
        ctk.CTkButton(foot, text="Eliminar", font=FONT_UI_BOLD, height=32,
                      corner_radius=8, fg_color=C["danger"],
                      hover_color="#ff8585", text_color="#0a0b0d",
                      command=self._eliminar).pack(side="right", padx=4)

    def _eliminar(self):
        self._arbol.eliminar(self._nodo.codigo)
        self._on_eliminado(self._nodo.codigo)
        self.destroy()
