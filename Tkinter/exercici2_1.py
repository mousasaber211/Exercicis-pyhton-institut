from tkinter import *

ventana = Tk()
ventana.title('Formulari de Mousa')
ventana.geometry('400x200')
ventana.config(bg='red')
ventana.iconbitmap('icono.ico')

pantalla = Frame(ventana, bg='red')
pantalla.pack()

nombre = Label(pantalla, text='Como te llamas?', bg='lightgreen')
nombre.grid(row=0, column=0)

textoNombre = Entry(pantalla, bg='yellow', fg='blue', font='Arial''bold')
textoNombre.grid(row=0, column=1)

apellidos = Label(pantalla, text='Cuales son tus apellidos?', bg='green')
apellidos.grid(row=7, column=0)

textoApellidos = Entry(pantalla, bd=5, bg= 'purple', fg='white', font='Arial')
textoApellidos.grid(row=7, column=1)

edad = Label(pantalla, text='Cuantos años tienes?', bg='lightblue')
edad.grid(row=14, column=0)

textoEdad = Entry(pantalla, font='heveltica''italic')
textoEdad.grid(row=14, column=1)

ciudad = Label(pantalla, text='Contraseña?', bg='pink', bd=10)
ciudad.grid(row=20, column=0)

textoCiudad = Entry(pantalla, show='*', bd=10)
textoCiudad.grid(row=20, column=1)


ventana.mainloop()
