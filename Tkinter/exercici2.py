from tkinter import *

ventana = Tk()
ventana.title('Formulari de Mousa')
ventana.geometry('250x100')
ventana.config(bg='white')
ventana.iconbitmap('icono.ico')

pantalla = Frame(ventana)
pantalla.pack()

nombre = Label(pantalla, text='Como te llamas?')
nombre.grid(row=0, column=0)

textoNombre = Entry(pantalla)
textoNombre.grid(row=0, column=2)

apellidos = Label(pantalla, text='Cuales son tus apellidos?')
apellidos.grid(row=2, column=0)

textoApellidos = Entry(pantalla)
textoApellidos.grid(row=2, column=2)

edad = Label(pantalla, text='Cuantos años tienes?')
edad.grid(row=5, column=0)

textoEdad = Entry(pantalla)
textoEdad.grid(row=5, column=2)

ciudad = Label(pantalla, text='Donde vives?')
ciudad.grid(row=7, column=0)

textoCiudad = Entry(pantalla)
textoCiudad.grid(row=7, column=2)


ventana.mainloop()
