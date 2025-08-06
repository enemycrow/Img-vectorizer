import tkinter as tk
from tkinter import filedialog
from PIL import Image
import os
import subprocess

def select_input_file():
    filepath = filedialog.askopenfilename(
        title="Selecciona una imagen (.png o .webp)",
        filetypes=[("Imágenes", "*.png *.webp")]
    )
    return filepath

def select_output_folder():
    folder = filedialog.askdirectory(title="Selecciona carpeta de salida")
    return folder

def raster_to_pbm(input_path):
    pbm_path = os.path.splitext(input_path)[0] + ".pbm"
    image = Image.open(input_path).convert("L")  # Blanco y negro
    image.save(pbm_path)
    return pbm_path

def run_potrace(pbm_path, output_folder):
    filename = os.path.splitext(os.path.basename(pbm_path))[0]
    output_svg = os.path.join(output_folder, f"{filename}.svg")
    
    try:
        subprocess.run(["potrace", pbm_path, "-s", "-o", output_svg], check=True)
        print(f"SVG generado: {output_svg}")
    except subprocess.CalledProcessError as e:
        print("Error al ejecutar Potrace:", e)

def main():
    root = tk.Tk()
    root.withdraw()  # Oculta la ventana principal

    input_file = select_input_file()
    if not input_file:
        print("No se seleccionó archivo.")
        return

    output_folder = select_output_folder()
    if not output_folder:
        print("No se seleccionó carpeta de salida.")
        return

    pbm_file = raster_to_pbm(input_file)
    run_potrace(pbm_file, output_folder)

    os.remove(pbm_file)  # Limpieza opcional

if __name__ == "__main__":
    main()
