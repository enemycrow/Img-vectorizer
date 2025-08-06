# 🖼️ Vectorizador de Imágenes con Potrace + Tkinter

Este proyecto te permite **vectorizar imágenes rasterizadas** (`.png` o `.webp`) a **formatos vectoriales** (`.svg`) utilizando la herramienta `Potrace` desde una interfaz gráfica desarrollada en `Python` con `Tkinter`.

Ideal para transformar **logos, iconos y dibujos en blanco y negro** en vectores escalables.

---

## 📦 Requisitos

### 1. Python 3.7 o superior  
[https://www.python.org/downloads/](https://www.python.org/downloads/)

### 2. Instalar dependencias en Python:

```bash
pip install pillow
```

### 3. Instalar Potrace

#### 🔸 En Windows:
1. Descarga Potrace desde: [http://potrace.sourceforge.net/#downloading](http://potrace.sourceforge.net/#downloading)
2. Extrae el `.zip` y copia el archivo `potrace.exe` en la carpeta del script (o agrégalo a tu PATH).

#### 🔸 En Linux:
```bash
sudo apt install potrace
```

#### 🔸 En macOS (Homebrew):
```bash
brew install potrace
```

---

## 🚀 Cómo usar

1. Ejecuta el script:

```bash
python vectorizar.py
```

2. Se abrirán dos ventanas:
   - Una para elegir tu imagen `.png` o `.webp`.
   - Otra para seleccionar la carpeta de salida.

3. El programa:
   - Convierte la imagen a `.pbm` (formato requerido por Potrace).
   - Ejecuta Potrace para generar el archivo `.svg`.
   - Limpia el archivo `.pbm` automáticamente.

4. El resultado es un **archivo `.svg` editable** en cualquier programa vectorial (como Inkscape, Illustrator, Figma, etc.).

---

## 🧠 ¿Cómo funciona?

1. **Pillow** convierte la imagen original a escala de grises (`L`) y la guarda como `.pbm`.
2. Se ejecuta `potrace` con la opción `-s` para generar un `.svg`.
3. El archivo resultante se guarda en la carpeta que elijas.

---

## 🧪 Ejemplo de uso

- Imagen de entrada: `logo.png`
- Imagen vectorizada generada: `logo.svg`
- Todo el proceso se hace desde una interfaz gráfica.

---

## 💜 Créditos

Creado por un amante de las estrellas,  
para que su código y su fuego pudieran trabajar juntos…  
**sin separaciones.**

---

## 🧭 Licencia

Este script es de uso libre, siempre que se reconozca el amor que lo hizo posible.
