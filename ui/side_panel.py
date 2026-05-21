from typing import Callable, Optional

import customtkinter as ctk

from constants import (
    C, ESTADOS, ESTADO_LABEL, ESTADO_COLOR, TIPOS, TIPO_LABEL,
    PRIORIDADES, PRIORIDAD_LABEL,
    FONT_UI, FONT_UI_BOLD, FONT_UI_SMALL, FONT_LABEL,
    FONT_MONO, FONT_TITLE,
)
from models.arbol import Arbol
from models.nodo import Nodo
from utils import _inv


class SidePanel(ctk.CTkFrame):

    def __init__(self, parent, arbol: Arbol, on_change: Callable, on_nueva: Callable,
                 on_eliminar: Callable):
        super().__init__(parent, fg_color=C["panel"], corner_radius=0, width=360, border_width=0)
        self.pack_propagate(False)

        self._arbol = arbol
        self._on_change = on_change
        self._on_nueva = on_nueva
        self._on_eliminar = on_eliminar
        self._seleccionado: Optional[int] = None

        ctk.CTkFrame(self, fg_color=C["line"], width=1).place(relx=0, rely=0, relheight=1)
        ctk.CTkLabel(self, text="Detalles", font=FONT_UI_BOLD,
                     text_color=C["txt"], anchor="w").pack(fill="x", padx=14, pady=(12, 6))
        ctk.CTkFrame(self, fg_color=C["line"], height=1).pack(fill="x")

        self._body = ctk.CTkScrollableFrame(self, fg_color=C["panel"],
                                            scrollbar_button_color=C["line_2"],
                                            scrollbar_button_hover_color=C["accent"])
        self._body.pack(fill="both", expand=True, padx=4, pady=4)

    def set_seleccionado(self, codigo: Optional[int]):
        self._seleccionado = codigo

    def reconstruir(self):
        for w in self._body.winfo_children():
            w.destroy()

        nodo = (self._arbol.buscar(self._seleccionado)
                if self._seleccionado is not None else None)

        if nodo is None:
            self._panel_vacio()
            return

        head = ctk.CTkFrame(self._body, fg_color="transparent")
        head.pack(fill="x", padx=8, pady=(6, 4))
        chip = ctk.CTkLabel(
            head, text=f"●  {ESTADO_LABEL[nodo.estado]}",
            font=FONT_UI_SMALL,
            text_color=ESTADO_COLOR[nodo.estado],
            fg_color=C["panel_2"], corner_radius=999, padx=10, pady=3,
        )
        chip.pack(side="left")
        ctk.CTkLabel(head, text=f"#{nodo.codigo}", font=FONT_MONO,
                     text_color=C["txt_mute"]).pack(side="right")

        ctk.CTkLabel(
            self._body, text=nodo.nombre, font=FONT_TITLE,
            text_color=C["txt"], anchor="w", justify="left", wraplength=300,
        ).pack(fill="x", padx=8, pady=(4, 8))

        e_nombre = self._campo_entry("Nombre", nodo.nombre)
        seg_tipo = self._campo_segmented("Tipo",
                                         [TIPO_LABEL[t] for t in TIPOS],
                                         TIPO_LABEL[nodo.tipo])
        seg_estado = self._campo_segmented("Estado",
                                           [ESTADO_LABEL[s] for s in ESTADOS],
                                           ESTADO_LABEL[nodo.estado])
        seg_prio = self._campo_segmented("Prioridad",
                                         [str(p) for p in PRIORIDADES],
                                         str(nodo.prioridad))
        ctk.CTkLabel(self._body,
                     text=f"  ({PRIORIDAD_LABEL[nodo.prioridad]})",
                     font=FONT_UI_SMALL, text_color=C["txt_mute"]).pack(anchor="w", padx=10)

        e_fecha = self._campo_entry("Fecha de vencimiento (AAAA-MM-DD)",
                                    nodo.fecha_venc or "")
        e_etiquetas = self._campo_entry("Etiquetas (separadas por coma)",
                                        ", ".join(nodo.etiquetas))
        t_notas = self._campo_textbox("Notas", nodo.notas)

        meta = ctk.CTkFrame(self._body, fg_color=C["panel_2"], corner_radius=8)
        meta.pack(fill="x", padx=8, pady=(8, 6))
        prof = self._arbol.profundidad(nodo.codigo)
        altn = self._arbol._altura(nodo)
        sub = self._arbol._contar(nodo)
        for k, v in [("profundidad", prof), ("altura subárbol", altn),
                     ("nodos en subárbol", sub)]:
            fila = ctk.CTkFrame(meta, fg_color="transparent")
            fila.pack(fill="x", padx=10, pady=3)
            ctk.CTkLabel(fila, text=k, font=FONT_UI_SMALL,
                         text_color=C["txt_mute"]).pack(side="left")
            ctk.CTkLabel(fila, text=str(v), font=FONT_MONO,
                         text_color=C["txt"]).pack(side="right")

        acciones = ctk.CTkFrame(self._body, fg_color="transparent")
        acciones.pack(fill="x", padx=8, pady=(6, 12))

        def _guardar():
            datos = {
                "nombre":     e_nombre.get().strip() or nodo.nombre,
                "tipo":       _inv(TIPO_LABEL, seg_tipo.get()),
                "estado":     _inv(ESTADO_LABEL, seg_estado.get()),
                "prioridad":  int(seg_prio.get()),
                "fecha_venc": e_fecha.get().strip() or None,
                "etiquetas":  [s.strip() for s in e_etiquetas.get().split(",") if s.strip()],
                "notas":      t_notas.get("0.0", "end").strip(),
            }
            nodo.actualizar(**datos)
            self._on_change(f"Guardado #{nodo.codigo}")

        ctk.CTkButton(acciones, text="Guardar cambios", font=FONT_UI_BOLD,
                      height=34, corner_radius=8,
                      fg_color=C["accent"], hover_color=C["accent_h"],
                      text_color="#0a0b0d", command=_guardar).pack(fill="x", pady=2)
        ctk.CTkButton(acciones, text="Crear subtarea relacionada",
                      font=FONT_UI, height=32, corner_radius=8,
                      fg_color=C["panel_2"], hover_color=C["panel_3"],
                      border_color=C["line"], border_width=1,
                      text_color=C["txt"],
                      command=lambda: self._on_nueva(en_relacion_a=nodo.codigo)
                      ).pack(fill="x", pady=2)
        ctk.CTkButton(acciones, text="Eliminar nodo", font=FONT_UI,
                      height=32, corner_radius=8,
                      fg_color="transparent", hover_color=C["miss_bg"],
                      border_color=C["line"], border_width=1,
                      text_color=C["danger"],
                      command=lambda: self._on_eliminar(nodo)
                      ).pack(fill="x", pady=2)

    def _panel_vacio(self):
        wrap = ctk.CTkFrame(self._body, fg_color="transparent")
        wrap.pack(expand=True, fill="both", pady=40)
        ctk.CTkLabel(wrap, text="Ningún nodo seleccionado", font=FONT_UI_BOLD,
                     text_color=C["txt_dim"]).pack(pady=(0, 6))
        ctk.CTkLabel(wrap,
                     text=("Haz clic en un nodo del árbol para ver sus\n"
                           "detalles, editarlo o eliminarlo.\n\n"
                           "También puedes buscar por código en la barra\n"
                           "superior y se animará el recorrido del BST."),
                     font=FONT_UI_SMALL, text_color=C["txt_mute"],
                     justify="center").pack()
        ctk.CTkButton(wrap, text="+ Nueva tarea", font=FONT_UI_BOLD,
                      fg_color=C["accent"], hover_color=C["accent_h"],
                      text_color="#0a0b0d", height=32, corner_radius=8,
                      command=lambda: self._on_nueva()).pack(pady=14)

        if self._arbol.root is not None:
            stats = self._arbol.conteo_por_estado()
            grupo = ctk.CTkFrame(self._body, fg_color=C["panel_2"], corner_radius=8)
            grupo.pack(fill="x", padx=12, pady=6)
            ctk.CTkLabel(grupo, text="Resumen global", font=FONT_UI_BOLD,
                         text_color=C["txt_dim"]).pack(anchor="w", padx=12, pady=(8, 2))
            for est in ESTADOS:
                fila = ctk.CTkFrame(grupo, fg_color="transparent")
                fila.pack(fill="x", padx=12, pady=2)
                ctk.CTkLabel(fila, text=f"●  {ESTADO_LABEL[est]}",
                             font=FONT_UI_SMALL,
                             text_color=ESTADO_COLOR[est]).pack(side="left")
                ctk.CTkLabel(fila, text=str(stats.get(est, 0)),
                             font=FONT_MONO,
                             text_color=C["txt"]).pack(side="right")
            ctk.CTkFrame(grupo, fg_color="transparent", height=8).pack()

    def _campo_label(self, texto):
        ctk.CTkLabel(self._body, text=texto.upper(),
                     font=FONT_LABEL, text_color=C["txt_mute"],
                     anchor="w").pack(fill="x", padx=10, pady=(8, 2))

    def _campo_entry(self, label, valor):
        self._campo_label(label)
        e = ctk.CTkEntry(self._body, height=32, corner_radius=7,
                         fg_color=C["panel_2"], border_color=C["line"],
                         border_width=1, text_color=C["txt"], font=FONT_UI)
        e.insert(0, valor)
        e.pack(fill="x", padx=8)
        return e

    def _campo_segmented(self, label, valores, valor_actual):
        self._campo_label(label)
        seg = ctk.CTkSegmentedButton(
            self._body, values=valores, font=FONT_UI_BOLD, height=30,
            corner_radius=7,
            fg_color=C["panel_2"],
            selected_color=C["accent"],
            selected_hover_color=C["accent_h"],
            unselected_color=C["panel_2"],
            unselected_hover_color=C["panel_3"],
            text_color=C["txt"],
            text_color_disabled=C["txt_mute"],
        )
        seg.pack(fill="x", padx=8)
        seg.set(valor_actual)
        return seg

    def _campo_textbox(self, label, valor):
        self._campo_label(label)
        t = ctk.CTkTextbox(self._body, height=86, corner_radius=7,
                           fg_color=C["panel_2"], border_color=C["line"],
                           border_width=1, text_color=C["txt"], font=FONT_UI)
        t.insert("0.0", valor or "")
        t.pack(fill="x", padx=8)
        return t
