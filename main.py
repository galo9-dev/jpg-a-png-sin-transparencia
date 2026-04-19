from tkinter import Tk, Button, Label, filedialog
from PIL import Image
import os
import sys

# 📁 Detectar ruta base (funciona en .exe y en .py)
if getattr(sys, 'frozen', False):
    base_path = os.path.dirname(sys.executable)
else:
    base_path = os.path.dirname(__file__)

def convertir_imagen():
    archivo = filedialog.askopenfilename(
        title="Seleccionar imagen",
        filetypes=[("Imágenes", "*.jpg *.jpeg *.png *.bmp *.webp")]
    )

    if not archivo:
        return

    try:
        img = Image.open(archivo)

        # 📁 carpeta de salida
        carpeta_salida = os.path.join(base_path, "convertidas")
        os.makedirs(carpeta_salida, exist_ok=True)

        nombre = os.path.splitext(os.path.basename(archivo))[0] + ".png"
        ruta_salida = os.path.join(carpeta_salida, nombre)

        img.save(ruta_salida, "PNG")

        label.config(text=f"✔ Convertido:\n{ruta_salida}")

    except Exception as e:
        label.config(text=f"Error:\n{e}")

# 🪟 UI
root = Tk()
root.title("JPG → PNG Converter")
root.geometry("400x200")

label = Label(root, text="Seleccioná una imagen para convertir", wraplength=350)
label.pack(pady=20)

btn = Button(root, text="Elegir imagen", command=convertir_imagen)
btn.pack()

root.mainloop()