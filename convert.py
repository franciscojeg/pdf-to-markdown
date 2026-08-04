from pathlib import Path
from markitdown import MarkItDown

md = MarkItDown()

input_folder = Path("input")
output_folder = Path("output")

output_folder.mkdir(exist_ok=True)

pdf_files = list(input_folder.glob("*.pdf"))

if not pdf_files:
    print("No se encontraron archivos PDF en la carpeta 'input'.")
else:
    for pdf in pdf_files:
        print(f"Convirtiendo: {pdf.name}")

        result = md.convert(str(pdf))

        output_file = output_folder / f"{pdf.stem}.md"

        output_file.write_text(
            result.text_content,
            encoding="utf-8"
        )

        print(f"Archivo generado: {output_file.name}")

print("Proceso finalizado.")
