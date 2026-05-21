from typing import Callable

import customtkinter as ctk

from constants import C, FONT_UI, FONT_UI_BOLD, FONT_UI_SMALL, FONT_TITLE
from models.arbol import Arbol


class Topbar(ctk.CTkFrame):

    def __init__(self, parent, arbol: Arbol, on_nueva: Callable, on_buscar: Callable, on_limpiar: Callable):
        super().__init__(parent, fg_color=C["panel"], corner_radius=0, height=56, border_width=0)
        self.pack_propagate(False)

        self._arbol = arbol

        marca = ctk.CTkFrame(self, fg_color="transparent")
        marca.pack(side="left", padx=(16, 14), pady=8)
        cuadro = ctk.CTkLabel(marca, text="◆", width=32, height=32,
                              font=("Helvetica", 16, "bold"),
                              fg_color=C["accent"], text_color="#0a0b0d",
                              corner_radius=6)
        cuadro.pack(side="left", padx=(0, 10))
        txt_wrap = ctk.CTkFrame(marca, fg_color="transparent")
        txt_wrap.pack(side="left")
        ctk.CTkLabel(txt_wrap, text="Arbórea", font=FONT_TITLE,
                     text_color=C["txt"]).pack(anchor="w")
        ctk.CTkLabel(txt_wrap, text="Gestor de tareas · BST",
                     font=FONT_UI_SMALL, text_color=C["txt_mute"]).pack(anchor="w")

        self.lbl_raiz = ctk.CTkLabel(
            self, text="", font=FONT_UI_SMALL, text_color=C["txt_dim"],
            fg_color=C["panel_2"], corner_radius=999, padx=12, pady=4,
        )
        self.lbl_raiz.pack(side="left", padx=4, pady=12)

        ctk.CTkFrame(self, fg_color="transparent").pack(side="left", fill="x", expand=True)

        btn_nuevo = ctk.CTkButton(
            self, text="+  Nueva tarea", font=FONT_UI_BOLD,
            fg_color=C["accent"], hover_color=C["accent_h"],
            text_color="#0a0b0d", width=130, height=32, corner_radius=8,
            command=on_nueva,
        )
        btn_nuevo.pack(side="right", padx=(8, 16), pady=12)

        self.lbl_altura = self._stat_label("altura")
        self.lbl_altura.pack(side="right", padx=4, pady=10)
        self.lbl_total = self._stat_label("tareas")
        self.lbl_total.pack(side="right", padx=4, pady=10)

        self.entry_busqueda = ctk.CTkEntry(
            self, placeholder_text="Buscar código (ej. 625) o texto…",
            width=270, height=32, corner_radius=8,
            fg_color=C["panel_2"], border_color=C["line"], border_width=1,
            text_color=C["txt"], font=FONT_UI,
        )
        self.entry_busqueda.pack(side="right", padx=4, pady=12)
        self.entry_busqueda.bind("<Return>", lambda e: on_buscar())
        self.entry_busqueda.bind("<Escape>", lambda e: on_limpiar())

        ctk.CTkButton(
            self, text="Buscar", font=FONT_UI, width=70, height=32, corner_radius=8,
            fg_color=C["panel_2"], hover_color=C["panel_3"],
            border_color=C["line"], border_width=1, text_color=C["txt"],
            command=on_buscar,
        ).pack(side="right", padx=4, pady=12)

    def _stat_label(self, key):
        frame = ctk.CTkFrame(self, fg_color="transparent")
        v = ctk.CTkLabel(frame, text="—", font=FONT_UI_BOLD, text_color=C["txt"])
        v.pack(anchor="center")
        ctk.CTkLabel(frame, text=key.upper(), font=("Helvetica", 9),
                     text_color=C["txt_mute"]).pack(anchor="center")
        frame.value = v
        return frame

    def actualizar(self):
        raiz = self._arbol.root
        if raiz:
            self.lbl_raiz.configure(text=f"●  Proyecto:  {raiz.nombre}   ·   raíz #{raiz.codigo}")
        else:
            self.lbl_raiz.configure(text="●  Sin proyecto cargado")
        self.lbl_total.value.configure(text=str(self._arbol.contar()))
        self.lbl_altura.value.configure(text=str(self._arbol.altura()))
