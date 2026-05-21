import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

C = {
    "bg":         "#0a0b0d",
    "panel":      "#101216",
    "panel_2":    "#161a20",
    "panel_3":    "#1b2027",
    "line":       "#23282f",
    "line_2":     "#2e343d",
    "txt":        "#e8eaee",
    "txt_dim":    "#9aa1ac",
    "txt_mute":   "#5c6470",
    "accent":     "#7c9cff",
    "accent_h":   "#92aeff",
    "accent_d":   "#5b7df0",
    "todo":       "#9aa1ac",
    "doing":      "#f0b352",
    "done":       "#5fcf94",
    "danger":     "#f06969",
    "found_bg":   "#172620",
    "miss_bg":    "#28181a",
}

ESTADOS = ["pendiente", "en_curso", "hecho"]
ESTADO_LABEL = {"pendiente": "Pendiente", "en_curso": "En curso", "hecho": "Hecho"}
ESTADO_COLOR = {"pendiente": C["todo"], "en_curso": C["doing"], "hecho": C["done"]}

TIPOS = ["tarea", "proyecto"]
TIPO_LABEL = {"tarea": "Tarea", "proyecto": "Proyecto"}

PRIORIDADES = [1, 2, 3, 4, 5]
PRIORIDAD_LABEL = {1: "Muy baja", 2: "Baja", 3: "Media", 4: "Alta", 5: "Urgente"}

FONT_UI       = ("Helvetica", 13)
FONT_UI_BOLD  = ("Helvetica", 13, "bold")
FONT_UI_SMALL = ("Helvetica", 11)
FONT_LABEL    = ("Helvetica", 10, "bold")
FONT_MONO     = ("Courier", 11)
FONT_MONO_SM  = ("Courier", 10)
FONT_TITLE    = ("Helvetica", 15, "bold")
FONT_NODE     = ("Helvetica", 11, "bold")
FONT_NODE_MT  = ("Courier", 9)
