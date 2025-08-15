import tkinter as ttk


ventana = ttk.Tk()
ventana.title("Actividad 02 Python - 3MLIDTS")
lbNombre = ttk.Label(ventana, text="Nombre:")
lbNombre.place (x=50,y=70)
tbNombre = ttk.Entry()
tbNombre.place (x=110,y=70)
btnAceptar = ttk.Button(ventana, text="Aceptar")
btnAceptar.place (x=50,y=100)
btnCancelar = ttk.Button(ventana, text="Cancelar")
btnCancelar.place (x=110,y=100)
ventana.geometry("250x250")
ventana.mainloop()

