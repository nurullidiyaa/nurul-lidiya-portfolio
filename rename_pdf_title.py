
from pypdf import PdfReader, PdfWriter
from pathlib import Path
import os

pdf_path = Path("public/Nurul_Lidiya_Aminul_Mahzan_Resume.pdf")
temp_path = pdf_path.with_name("resume_temp.pdf")

with open(pdf_path, "rb") as source:
    reader = PdfReader(source)
    writer = PdfWriter()

    writer.append_pages_from_reader(reader)

    writer.add_metadata({
        "/Title": "Nurul_Lidiya_Aminul_Mahzan_Resume",
        "/Author": "Nurul Lidiya"
    })

    with open(temp_path, "wb") as output:
        writer.write(output)

os.replace(temp_path, pdf_path)

print("PDF title updated successfully!")
