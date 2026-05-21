from typing import Callable, Optional

import tkinter as tk
import customtkinter as ctk

from constants import C, FONT_UI_SMALL, FONT_MONO_SM
from models.arbol import Arbol


class TraversalBar(ctk.CTkFrame):

    def __init__(self, parent, arbol: Arbol, on_seleccionar: Callable):
        super().__init__(parent, fg_color=C["panel"], corner_radius=0, height=48, border_width=0)
        self.pack_propagate(False)

        self._arbol = arbol
        self._on_seleccionar = on_seleccionar
        self._seleccionado: Optional[int] = None
        self._modo = "inorden"

        ctk.CTkFrame(self, fg_color=C["line"], height=1).place(relx=0, rely=0, relwidth=1)

        self._btns: dict = {}
        opciones = [("inorden", "In-orden"), ("preorden", "Pre-orden"), ("postorden", "Post-orden")]
        cont = ctk.CTkFrame(self, fg_color="transparent")
        cont.pack(side="left", padx=(14, 8), pady=8)
        for clave, etiqueta in opciones:
            b = ctk.CTkButton(
                cont, text=etiqueta, font=FONT_UI_SMALL, height=28, width=82,
                corner_radius=7, fg_color=C["panel_2"], hover_color=C["panel_3"],
                border_color=C["line"], border_width=1, text_color=C["txt_dim"],
                command=lambda c=clave: self._cambiar(c),
            )
            b.pack(side="left", padx=2)
            self._btns[clave] = b

        chips_wrap = ctk.CTkFrame(self, fg_color="transparent")
        chips_wrap.pack(side="left", fill="both", expand=True, padx=(8, 14), pady=8)

        self._trv_canvas = tk.Canvas(chips_wrap, bg=C["panel"], highlightthickness=0, height=32, bd=0)
        self._trv_canvas.pack(fill="both", expand=True)
        self._trv_inner = tk.Frame(self._trv_canvas, bg=C["panel"])
        self._trv_canvas.create_window((0, 16), window=self._trv_inner, anchor="w")
        self._trv_inner.bind("<Configure>",
                             lambda e: self._trv_canvas.configure(
                                 scrollregion=self._trv_canvas.bbox("all")))

        self._trv_canvas.bind("<Enter>", lambda e: self._trv_canvas.bind_all("<MouseWheel>", self._scroll))
        self._trv_canvas.bind("<Leave>", lambda e: self._trv_canvas.unbind_all("<MouseWheel>"))

    def set_seleccionado(self, codigo: Optional[int]):
        self._seleccionado = codigo

    def actualizar(self):
        for clave, btn in self._btns.items():
            activo = (clave == self._modo)
            btn.configure(
                fg_color=C["accent"] if activo else C["panel_2"],
                text_color="#0a0b0d" if activo else C["txt_dim"],
                hover_color=C["accent_h"] if activo else C["panel_3"],
            )

        if self._modo == "inorden":
            nodos = self._arbol.inorden()
        elif self._modo == "preorden":
            nodos = self._arbol.preorden()
        else:
            nodos = self._arbol.postorden()

        for w in self._trv_inner.winfo_children():
            w.destroy()

        for i, n in enumerate(nodos):
            if i > 0:
                tk.Label(self._trv_inner, text="→", bg=C["panel"],
                         fg=C["txt_mute"], font=FONT_MONO_SM).pack(side="left", padx=2, pady=2)
            es_sel = (n.codigo == self._seleccionado)
            chip = tk.Label(
                self._trv_inner,
                text=f"#{n.codigo}",
                bg=C["accent"] if es_sel else C["panel_2"],
                fg="#0a0b0d" if es_sel else C["txt"],
                font=FONT_MONO_SM,
                padx=8, pady=2,
                bd=0, relief="flat", cursor="hand2",
            )
            chip.pack(side="left", padx=2)
            chip.bind("<Button-1>", lambda e, c=n.codigo: self._on_seleccionar(c))

    def _cambiar(self, modo: str):
        self._modo = modo
        self.actualizar()

    def _scroll(self, ev):
        delta = -1 if ev.delta > 0 else 1
        self._trv_canvas.xview_scroll(delta, "units")
