import argparse
import pytesseract
from pdf2image import convert_from_path
from PyPDF2 import PdfMerger
from PIL import Image
import os


def main():
    parser = argparse.ArgumentParser(
        description="Converter PDF digitalizado em PDF pesquisável."
    )
    parser.add_argument("input_pdf", help="Caminho do PDF de entrada")
    parser.add_argument("output_pdf", help="Caminho do PDF pesquisável de saída")

    args = parser.parse_args()
    input_pdf = args.input_pdf
    output_pdf = args.output_pdf

    print("Convertendo PDF em imagens...")
    pages = convert_from_path(input_pdf)

    temp_ocr_pdfs = []

    for i, page in enumerate(pages):
        print(f"Processando página {i+1}/{len(pages)}...")

        # Salva página como imagem
        img_path = f"page_{i}.png"
        page.save(img_path, "PNG")

        # Gera PDF OCR da página
        ocr_pdf_path = f"ocr_page_{i}.pdf"
        with open(ocr_pdf_path, "wb") as f:
            pdf_bytes = pytesseract.image_to_pdf_or_hocr(img_path, extension="pdf")
            f.write(pdf_bytes)

        temp_ocr_pdfs.append(ocr_pdf_path)

        # remove png temporário
        os.remove(img_path)

    print("Mesclando páginas OCR...")
    merger = PdfMerger()

    for pdf in temp_ocr_pdfs:
        merger.append(pdf)

    merger.write(output_pdf)
    merger.close()

    # Remover PDFs temporários
    for pdf in temp_ocr_pdfs:
        os.remove(pdf)

    print(f"\n✔ PDF pesquisável criado com sucesso em:\n{output_pdf}\n")


if __name__ == "__main__":
    main()
