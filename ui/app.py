from typing import Optional

import customtkinter as ctk

from constants import C, FONT_UI_SMALL
from models.arbol import Arbol
from ui.topbar import Topbar
from ui.canvas_tree import CanvasArbol
from ui.side_panel import SidePanel
from ui.traversal_bar import TraversalBar
from ui.dialogs.crear import DialogoCrear
from ui.dialogs.eliminar import DialogoEliminar


class GestorTareasApp(ctk.CTk):

    def __init__(self):
        super().__init__(fg_color=C["bg"])
        self.title("Arbórea — Gestor de tareas (BST)")
        self.geometry("1280x820")
        self.minsize(1000, 660)

        self.arbol = Arbol()
        self.seleccionado: Optional[int] = None

        self._ready = False
        self._sembrar_datos_iniciales()
        self._construir_ui()
        self._enlazar_atajos()

        self._canvas_widget.canvas.bind("<Configure>", lambda e: self._refrescar())
        self._ready = True
        self.after(80, self._refrescar)

    def _sembrar_datos_iniciales(self):
        seeds = [
            (500, "proyecto", "Lanzamiento app móvil",     4, "2026-06-20",
             ["móvil", "lanzamiento"], "Nodo raíz — proyecto principal.", "en_curso"),
            (250, "proyecto", "Diseñar interfaz",          4, "2026-05-25",
             ["diseño", "ui"], "Mockups, prototipo y revisión.", "en_curso"),
            (750, "proyecto", "Backend & infraestructura", 5, "2026-06-05",
             ["backend", "infra"], "API, base de datos, despliegue.", "pendiente"),
            (125, "tarea", "Wireframes baja fidelidad",    2, "2026-05-12",
             ["diseño"], "Bocetos en papel.", "hecho"),
            (375, "tarea", "Sistema de componentes",       3, "2026-06-01",
             ["diseño", "tokens"], "Tipografía, color, tokens.", "pendiente"),
            (625, "tarea", "Endpoints de autenticación",   5, "2026-05-30",
             ["backend", "auth"], "OAuth + email.", "pendiente"),
            (875, "tarea", "Configurar CI/CD",             3, "2026-06-10",
             ["devops"], "", "pendiente"),
            (312, "tarea", "Iconografía",                  2, "2026-05-28",
             ["diseño"], "", "pendiente"),
        ]
        for s in seeds:
            self.arbol.insertar({
                "codigo": s[0], "tipo": s[1], "nombre": s[2], "prioridad": s[3],
                "fecha_venc": s[4], "etiquetas": s[5], "notas": s[6], "estado": s[7],
            })

    def _construir_ui(self):
        self._topbar = Topbar(
            self,
            arbol=self.arbol,
            on_nueva=self._abrir_dialogo_crear,
            on_buscar=self._ejecutar_busqueda,
            on_limpiar=self._limpiar_busqueda,
        )
        self._topbar.pack(fill="x", side="top")
        ctk.CTkFrame(self, fg_color=C["line"], height=1).pack(fill="x")

        main = ctk.CTkFrame(self, fg_color="transparent")
        main.pack(fill="both", expand=True)

        self._canvas_widget = CanvasArbol(
            main,
            arbol=self.arbol,
            on_seleccionar=self._seleccionar,
        )
        self._canvas_widget.pack(side="left", fill="both", expand=True)

        self._side = SidePanel(
            main,
            arbol=self.arbol,
            on_change=self._on_side_change,
            on_nueva=self._abrir_dialogo_crear,
            on_eliminar=self._confirmar_eliminar,
        )
        self._side.pack(side="right", fill="y")

        self._traversal = TraversalBar(
            self,
            arbol=self.arbol,
            on_seleccionar=self._seleccionar,
        )
        self._traversal.pack(fill="x", side="bottom")

    def _enlazar_atajos(self):
        self.bind("<Control-n>", lambda e: self._abrir_dialogo_crear())
        self.bind("<Escape>", lambda e: self._limpiar_busqueda())

    def _refrescar(self):
        if not getattr(self, "_ready", False):
            return
        self._canvas_widget.set_seleccionado(self.seleccionado)
        self._canvas_widget.dibujar()
        self._topbar.actualizar()
        self._traversal.set_seleccionado(self.seleccionado)
        self._traversal.actualizar()
        self._side.set_seleccionado(self.seleccionado)
        self._side.reconstruir()

    def _seleccionar(self, codigo: int):
        self.seleccionado = codigo
        self._refrescar()

    def _on_side_change(self, mensaje: str):
        self._toast(mensaje)
        self._refrescar()

    def _abrir_dialogo_crear(self, en_relacion_a: Optional[int] = None):
        def _on_creado(codigo: int):
            self.seleccionado = codigo
            self._toast(f"Tarea #{codigo} creada")
            self._refrescar()

        DialogoCrear(self, arbol=self.arbol, on_creado=_on_creado,
                     en_relacion_a=en_relacion_a)

    def _confirmar_eliminar(self, nodo):
        def _on_eliminado(codigo: int):
            if self.seleccionado == codigo:
                self.seleccionado = None
            self._toast(f"Nodo #{codigo} eliminado")
            self._refrescar()

        DialogoEliminar(self, arbol=self.arbol, nodo=nodo, on_eliminado=_on_eliminado)

    def _ejecutar_busqueda(self):
        texto = self._topbar.entry_busqueda.get().strip()
        if not texto:
            self._limpiar_busqueda()
            return

        try:
            codigo = int(texto)
            self._canvas_widget.animar_busqueda(
                codigo,
                on_fin=lambda c: self._seleccionar(c) if c is not None else None,
            )
        except ValueError:
            resultados = self.arbol.buscar_por_texto(texto)
            if resultados:
                self.seleccionado = resultados[0].codigo
                self._toast(f"{len(resultados)} coincidencia(s) — saltando a #{resultados[0].codigo}")
            else:
                self._toast(f"Sin coincidencias para «{texto}»")
            self._refrescar()

    def _limpiar_busqueda(self):
        self._canvas_widget.limpiar_busqueda()
        self._topbar.entry_busqueda.delete(0, "end")
        self._refrescar()

    def _toast(self, texto: str):
        if hasattr(self, "_toast_widget") and self._toast_widget is not None:
            try:
                self._toast_widget.destroy()
            except Exception:
                pass

        t = ctk.CTkLabel(
            self, text=texto, font=FONT_UI_SMALL, text_color=C["txt"],
            fg_color=C["panel_2"], corner_radius=10, padx=14, pady=8,
        )
        t.place(relx=0.5, rely=0.93, anchor="center")
        self._toast_widget = t
        self.after(2200, lambda: (t.destroy() if t.winfo_exists() else None))
