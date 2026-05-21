import tkinter as tk
from vistas.interfaz import InterfazPrincipal
def main():
    root = tk.Tk()
    app = InterfazPrincipal(root)
    root.mainloop()
if __name__ == "__main__":
    main()