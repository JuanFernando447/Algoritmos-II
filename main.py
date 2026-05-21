from ui.app import GestorTareasApp

if __name__ == "__main__":
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        pass
    app = GestorTareasApp()
    app.mainloop()
