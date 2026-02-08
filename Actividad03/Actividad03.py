import tkinter as tk
from tkinter import Radiobutton, messagebox

def radioButton_Selected():
    sel = rbSeleccion.get()

    if sel == "Celsius":
        tbCelsius.config(state="normal")
        tbFarenheit.config(state="disabled")
        tbKelvin.config(state="disabled")
    elif sel == "Kelvin":
        tbCelsius.config(state="disabled")
        tbFarenheit.config(state="disabled")
        tbKelvin.config(state="normal")
    elif sel == "Farenheit":
        tbCelsius.config(state="disabled")
        tbFarenheit.config(state="normal")
        tbKelvin.config(state="disabled")

def btnCalcular_Click():
    try:
        if rbSeleccion.get()=="Celsius":
            tbCelsius.config(state="normal")
            tbFarenheit.config(state="normal")
            tbKelvin.config(state="normal")
            celsius = float(tbCelsius.get())
            print(celsius)
            farenheit = (celsius*9.0/5.0) + 32.0
            print(farenheit)
            tbFarenheit.insert(0,str(round(farenheit,2)))
            kelvin = celsius + 273.0
            print(kelvin)
            tbKelvin.insert(0,str(round(kelvin,2)))
        elif rbSeleccion.get()=="Farenheit":
            tbCelsius.config(state="normal")
            tbFarenheit.config(state="normal")
            tbKelvin.config(state="normal")
            farenheit = float(tbFarenheit.get())
            print(farenheit)
            celsius = (farenheit-32.0)*5.0/9.0
            print(celsius)
            kelvin = celsius+273.0
            print(kelvin)
            tbCelsius.insert(0,str(round(celsius, 2)))
            tbKelvin.insert(0,str(round(kelvin,2)))
        elif rbSeleccion.get()=="Kelvin":
            tbCelsius.config(state="normal")
            tbFarenheit.config(state="normal")
            tbKelvin.config(state="normal")
            kelvin = float(tbKelvin.get())
            print(kelvin)
            celsius = kelvin-273.0
            tbCelsius.insert(0,str(round(celsius,2)))
            farenheit = (celsius*9.0/5.0)+32.0
            print(farenheit)
            tbFarenheit.insert(0,str(round(farenheit,2)))

    except ValueError:
        messagebox.showerror("Error", "ingrese un numero valido en el campo.")

def btnLimpiar_Click():
    tbKelvin.delete(0, tk.END)
    tbCelsius.delete(0, tk.END)
    tbFarenheit.delete(0, tk.END)

    tbCelsius.config(state="normal")
    tbFarenheit.config(state="normal")
    tbKelvin.config(state="normal")


ventana = tk.Tk()
ventana.title("Actividad 03- Python - Conversor temperatura")
ventana.geometry("350x450")
ventana.configure(bg=("plum"))
rbSeleccion = tk.StringVar(value="")

tk.Label(ventana, text="Temp. Celsius", font= ("Times New Roman", 12, "bold")).pack()
tbCelsius = tk.Entry(ventana, font=("Times New Roman", 12))
tbCelsius.pack()
tk.Label(ventana, text="Temp. Farenheit", font= ("Times New Roman", 12, "bold")).pack()
tbFarenheit = tk.Entry(ventana, font=("Times New Roman", 12))
tbFarenheit.pack()
tk.Label(ventana, text="Temp. Kelvin", font= ("Times New Roman", 12, "bold")).pack()
tbKelvin = tk.Entry(ventana, font=("Times New Roman", 12))
tbKelvin.pack()

gb = tk.LabelFrame(ventana, text="Seleccione la temperatura de entrada: ", padx=12, pady=10)
gb.pack()

rbKelvin = tk.Radiobutton(gb, text="Kelvin", value="Kelvin", variable=rbSeleccion, command=radioButton_Selected)
rbKelvin.pack()
rbCelsius = tk.Radiobutton(gb, text="Celsius", value="Celsius", variable=rbSeleccion, command=radioButton_Selected)
rbCelsius.pack()
rbFarenheit = tk.Radiobutton(gb, text="Farenheit", value="Farenheit", variable=rbSeleccion, command=radioButton_Selected)
rbFarenheit.pack()

btnCalcular = tk.Button(ventana, text="Calcular", width=12, bg="blue", fg="white", command=btnCalcular_Click, padx=6, pady=5)
btnCalcular.pack()

btnLimpiar = tk.Button(ventana, text="Limpiar", width=12, bg="red", fg="white", command=btnLimpiar_Click, padx=6, pady=5)
btnLimpiar.pack()

tbCelsius.config(state="normal")
tbFarenheit.config(state="normal")
tbKelvin.config(state="normal")

ventana.mainloop()