# PDF to Markdown con MarkItDown

Proyecto simple en Python para convertir archivos PDF a Markdown utilizando MarkItDown de Microsoft.

## Características

- Convierte PDF a Markdown (.md)
- Procesa todos los PDF de una carpeta automáticamente
- Guarda los resultados en una carpeta de salida
- Proyecto sencillo para aprender Python y automatización

## Requisitos

- Python 3.11 o superior
- pip

## Instalación

Clona el repositorio:

```bash
git clone https://github.com/TU_USUARIO/pdf-to-markdown.git
```

Entra al proyecto:

```bash
cd pdf-to-markdown
```

Crea un entorno virtual:

```bash
python -m venv venv
```

Actívalo:

Windows

```bash
venv\Scripts\activate
```

Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Uso

Coloca uno o más archivos PDF dentro de la carpeta:

```
input/
```

Ejecuta:

```bash
python convert.py
```

Los archivos Markdown aparecerán en:

```
output/
```

## Estructura

```
pdf-to-markdown/
│
├── convert.py
├── requirements.txt
├── README.md
├── input/
└── output/
```

## Tecnologías

- Python
- MarkItDown


## Roadmap

- [x] Convertir PDF a Markdown
- [ ] Soporte para Word
- [ ] Soporte para PowerPoint
- [ ] Procesamiento por lotes
- [ ] Resumen con IA
- [ ] Integración con OpenAI
- [ ] Búsqueda semántica
- [ ] Sistema RAG
