from typing import Callable, Optional

import customtkinter as ctk

from constants import (
    C, TIPOS, TIPO_LABEL, ESTADOS, ESTADO_LABEL, PRIORIDADES,
    FONT_UI, FONT_UI_BOLD, FONT_LABEL, FONT_MONO_SM,
)
from models.arbol import Arbol
from utils import _inv


class DialogoCrear(ctk.CTkToplevel):

    def __init__(self, parent, arbol: Arbol, on_creado: Callable, en_relacion_a: Optional[int] = None):
        super().__init__(parent)
        self.title("Nueva tarea")
        self.geometry("440x600")
        self.configure(fg_color=C["panel"])
        self.transient(parent)
        self.grab_set()
        self.lift()

        self._arbol = arbol
        self._on_creado = on_creado

        head = ctk.CTkFrame(self, fg_color=C["panel"], height=48)
        head.pack(fill="x")
        head.pack_propagate(False)
        ctk.CTkLabel(head, text="Nueva tarea", font=FONT_UI_BOLD,
                     text_color=C["txt"]).pack(side="left", padx=14)
        sub = (f"en relación a #{en_relacion_a}"
               if en_relacion_a is not None else "inserción libre en el BST")
        ctk.CTkLabel(head, text=sub, font=FONT_MONO_SM,
                     text_color=C["txt_mute"]).pack(side="right", padx=14)
        ctk.CTkFrame(self, fg_color=C["line"], height=1).pack(fill="x")

        body = ctk.CTkScrollableFrame(self, fg_color=C["panel"])
        body.pack(fill="both", expand=True, padx=4, pady=4)

        def label(t):
            ctk.CTkLabel(body, text=t.upper(), font=FONT_LABEL,
                         text_color=C["txt_mute"]).pack(fill="x", padx=10, pady=(8, 2))

        label("Código (entero único)")
        self._e_codigo = ctk.CTkEntry(body, height=32, corner_radius=7,
                                      fg_color=C["panel_2"], border_color=C["line"],
                                      border_width=1, text_color=C["txt"], font=FONT_UI,
                                      placeholder_text="ej. 425")
        self._e_codigo.pack(fill="x", padx=8)
        self._err_codigo = ctk.CTkLabel(body, text="", font=FONT_UI,
                                        text_color=C["danger"])
        self._err_codigo.pack(anchor="w", padx=10)

        label("Tipo")
        self._seg_tipo = ctk.CTkSegmentedButton(
            body, values=[TIPO_LABEL[t] for t in TIPOS], height=30,
            fg_color=C["panel_2"], selected_color=C["accent"],
            selected_hover_color=C["accent_h"], unselected_color=C["panel_2"],
            unselected_hover_color=C["panel_3"], text_color=C["txt"],
            font=FONT_UI_BOLD,
        )
        self._seg_tipo.pack(fill="x", padx=8)
        self._seg_tipo.set("Tarea")

        label("Nombre")
        self._e_nombre = ctk.CTkEntry(body, height=32, corner_radius=7,
                                      fg_color=C["panel_2"], border_color=C["line"],
                                      border_width=1, text_color=C["txt"], font=FONT_UI)
        self._e_nombre.pack(fill="x", padx=8)

        label("Prioridad")
        self._seg_prio = ctk.CTkSegmentedButton(
            body, values=[str(p) for p in PRIORIDADES], height=30,
            fg_color=C["panel_2"], selected_color=C["accent"],
            selected_hover_color=C["accent_h"], unselected_color=C["panel_2"],
            unselected_hover_color=C["panel_3"], text_color=C["txt"],
            font=FONT_UI_BOLD,
        )
        self._seg_prio.pack(fill="x", padx=8)
        self._seg_prio.set("3")

        label("Estado")
        self._seg_estado = ctk.CTkSegmentedButton(
            body, values=[ESTADO_LABEL[s] for s in ESTADOS], height=30,
            fg_color=C["panel_2"], selected_color=C["accent"],
            selected_hover_color=C["accent_h"], unselected_color=C["panel_2"],
            unselected_hover_color=C["panel_3"], text_color=C["txt"],
            font=FONT_UI_BOLD,
        )
        self._seg_estado.pack(fill="x", padx=8)
        self._seg_estado.set("Pendiente")

        label("Fecha de vencimiento (AAAA-MM-DD)")
        self._e_fecha = ctk.CTkEntry(body, height=32, corner_radius=7,
                                     fg_color=C["panel_2"], border_color=C["line"],
                                     border_width=1, text_color=C["txt"], font=FONT_UI,
                                     placeholder_text="opcional")
        self._e_fecha.pack(fill="x", padx=8)

        label("Etiquetas (separadas por coma)")
        self._e_etiquetas = ctk.CTkEntry(body, height=32, corner_radius=7,
                                         fg_color=C["panel_2"], border_color=C["line"],
                                         border_width=1, text_color=C["txt"], font=FONT_UI)
        self._e_etiquetas.pack(fill="x", padx=8)

        label("Notas")
        self._t_notas = ctk.CTkTextbox(body, height=80, corner_radius=7,
                                       fg_color=C["panel_2"], border_color=C["line"],
                                       border_width=1, text_color=C["txt"], font=FONT_UI)
        self._t_notas.pack(fill="x", padx=8)

        ctk.CTkFrame(self, fg_color=C["line"], height=1).pack(fill="x")
        foot = ctk.CTkFrame(self, fg_color=C["panel_2"], height=56)
        foot.pack(fill="x", side="bottom")
        foot.pack_propagate(False)

        ctk.CTkButton(foot, text="Cancelar", font=FONT_UI, height=32,
                      corner_radius=8, fg_color="transparent",
                      hover_color=C["panel_3"], border_color=C["line"],
                      border_width=1, text_color=C["txt"],
                      command=self.destroy).pack(side="right", padx=(4, 14), pady=12)
        ctk.CTkButton(foot, text="Crear tarea", font=FONT_UI_BOLD,
                      height=32, corner_radius=8,
                      fg_color=C["accent"], hover_color=C["accent_h"],
                      text_color="#0a0b0d", command=self._confirmar
                      ).pack(side="right", padx=4, pady=12)

        self._e_codigo.focus_set()
        self.bind("<Return>", lambda e: self._confirmar())
        self.bind("<Escape>", lambda e: self.destroy())

    def _confirmar(self):
        self._err_codigo.configure(text="")
        try:
            codigo = int(self._e_codigo.get().strip())
        except ValueError:
            self._err_codigo.configure(text="El código debe ser un entero.")
            return
        if self._arbol.buscar(codigo) is not None:
            self._err_codigo.configure(text=f"El código #{codigo} ya existe en el árbol.")
            return
        nombre = self._e_nombre.get().strip()
        if not nombre:
            self._err_codigo.configure(text="Debes ingresar un nombre.")
            return

        datos = {
            "codigo":     codigo,
            "tipo":       _inv(TIPO_LABEL, self._seg_tipo.get()),
            "nombre":     nombre,
            "prioridad":  int(self._seg_prio.get()),
            "estado":     _inv(ESTADO_LABEL, self._seg_estado.get()),
            "fecha_venc": self._e_fecha.get().strip() or None,
            "etiquetas":  [s.strip() for s in self._e_etiquetas.get().split(",") if s.strip()],
            "notas":      self._t_notas.get("0.0", "end").strip(),
        }
        ok = self._arbol.insertar(datos)
        if not ok:
            self._err_codigo.configure(text="No se pudo insertar (código duplicado).")
            return
        self._on_creado(codigo)
        self.destroy()
