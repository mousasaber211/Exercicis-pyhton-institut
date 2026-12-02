from tkinter import *

ventana = Tk()
ventana.title('Formulari de Mousa')
ventana.geometry('400x200')
ventana.config(bg='yellow')
ventana.iconbitmap('icono.ico')

pantalla = Frame(ventana, bg='yellow')
pantalla.pack()

nombre = Label(pantalla, text='Como te llamas?')
nombre.grid(row=0, column=0, sticky='w')

textoNombre = Entry(pantalla, bg='lightyellow', fg='black')
textoNombre.grid(row=0, column=1)

apellidos = Label(pantalla, text='Cuales son tus apellidos?')
apellidos.grid(row=1, column=0, sticky='w')

textoApellidos = Entry(pantalla, bd=3)
textoApellidos.grid(row=1, column=1)

edad = Label(pantalla, text='Cuantos años tienes?')
edad.grid(row=2, column=0, sticky='w')

textoEdad = Entry(pantalla)
textoEdad.grid(row=2, column=1)

ciudad = Label(pantalla, text='Contraseña?')
ciudad.grid(row=3, column=0, sticky='w')

textoCiudad = Entry(pantalla, show='*')
textoCiudad.grid(row=3, column=1)


ventana.mainloop()