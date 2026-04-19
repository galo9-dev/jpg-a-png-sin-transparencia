# JPG a PNG Converter

Convierte imágenes JPG a PNG de forma simple, sin necesidad de instalar Python ni ningún entorno.

## Descarga

Descargá el ejecutable desde la sección [Releases](../../releases) del repositorio.

## Uso

1. Ejecutá `main.exe` (doble clic)
2. Se va a abrir un selector de carpeta — elegí la carpeta que contiene tus imágenes JPG
3. El programa convierte todos los JPG y guarda los PNG en una carpeta llamada `convertidas`, dentro de la carpeta que elegiste
4. Listo, no hace falta nada más

> ⚠️ La carpeta `convertidas` se crea automáticamente si no existe. Las imágenes originales no se modifican.

## Requisitos

- Windows 10 o superior
- Nada más, el ejecutable incluye todo lo necesario

## ¿Por qué no abre nada al ejecutarlo?

Windows Defender o el antivirus pueden bloquear ejecutables sin firma digital. Si pasa eso:

1. Clic derecho en el `.exe` → Propiedades
2. Al final de la ventana tildá **Desbloquear**
3. Aceptar y volver a ejecutar

## Desarrollo

Si querés correr el código fuente directamente:

```bash
# Crear entorno virtual
python -m venv venv
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar
python main.py
```