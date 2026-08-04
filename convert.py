from pathlib import Path
from markitdown import MarkItDown

md = MarkItDown()

input_folder = Path("input")
output_folder = Path("output")

output_folder.mkdir(exist_ok=True)

pdf_files = list(input_folder.glob("*.pdf"))

if not pdf_files:
    print("No PDF files were found in the 'input' folder.")

else:

    total = len(pdf_files)

    print(f"{total} PDF file(s) found.\n")

    for index, pdf in enumerate(pdf_files, start=1):

        print(f"[{index}/{total}] Converting {pdf.name}")

        try:

            result = md.convert(str(pdf))

            output_file = output_folder / f"{pdf.stem}.md"

            output_file.write_text(
                result.text_content,
                encoding="utf-8"
            )

            print(f"✔ Generated {output_file.name}\n")

        except Exception as e:

            print(f"✖ Error converting {pdf.name}")

            print(e)

print("Process completed.")
