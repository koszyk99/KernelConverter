import shutil
import pytest
from PIL import Image
from pdfconv.converters import convert_file, convert_image, convert_text, convert_office

def test_convert_image_creates_pdf(tmp_path):
    # Create a temporary image file
    img_path = tmp_path / "test_image.png"
    img = Image.new("RGB", (100, 100), color="red")
    img.save(img_path)

    # Convert the image to PDF
    out_dir = tmp_path / "output"
    pdf_path = convert_image(img_path, out_dir)

    # Check if the PDF file was created
    assert pdf_path.exists()
    assert pdf_path.suffix == ".pdf"

    # Check that the file really is a PDF
    assert pdf_path.read_bytes().startswith(b"%PDF")

def test_convert_text_creates_pdf(tmp_path):
    # Create a temporary XML file
    xml_path = tmp_path / "test_file.xml"
    xml_path.write_text("<a><b>zażółć</b></a>", encoding="utf-8")

    # Convert it to PDF
    out_dir = tmp_path / "output"
    pdf_path = convert_text(xml_path, out_dir)

    # Check the result
    assert pdf_path.exists()
    assert pdf_path.suffix == ".pdf"
    assert pdf_path.read_bytes().startswith(b"%PDF")


def test_convert_image_handles_transparency(tmp_path):
    # Create a temporary image file
    img_path = tmp_path / "test_image.png"
    img = Image.new("RGBA", (100, 100), (255, 0, 0, 128))  # Red color with transparency
    img.save(img_path)

    # Convert the image to PDF
    out_dir = tmp_path / "output"
    pdf_path = convert_image(img_path, out_dir)

    # Check if the PDF file was created
    assert pdf_path.exists()
    assert pdf_path.suffix == ".pdf"

    # Check that the file really is a PDF
    assert pdf_path.read_bytes().startswith(b"%PDF")

@pytest.mark.skipif(shutil.which("soffice") is None, reason="LibreOffice 'soffice' command not found.")
def test_convert_office_creates_pdf(tmp_path):
    # Create a temporary text file
    txt_path = tmp_path / "test_file.txt"
    txt_path.write_text("Zażółć gęślą jaźń", encoding="utf-8")

    # Convert it to PDF
    out_dir = tmp_path / "output"
    pdf_path = convert_office(txt_path, out_dir)

    # Check the result
    assert pdf_path.exists()
    assert pdf_path.suffix == ".pdf"
    assert pdf_path.read_bytes().startswith(b"%PDF")

def test_convert_office_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        convert_office(tmp_path / "nonexistent.docx", tmp_path / "output")

@pytest.mark.skipif(shutil.which("soffice") is None, reason="LibreOffice 'soffice' command not found.")
def test_convert_office_corrupt_file_raises(tmp_path):
    bad_path = tmp_path / "bad.docx"
    bad_path.write_bytes(b"PK\x03\x04")

    with pytest.raises(RuntimeError):
        convert_office(bad_path, tmp_path / "output")

def test_convert_file_txt_creates_pdf(tmp_path):
    txt_path = tmp_path / "test_file.txt"
    txt_path.write_text("Zażółć gęślą jaźń", encoding="utf-8")

    out_dir = tmp_path / "output"
    pdf_path = convert_file(txt_path, out_dir)

    assert pdf_path.exists()
    assert pdf_path.suffix == ".pdf"
    assert pdf_path.read_bytes().startswith(b"%PDF")

def test_convert_unsupported_file_type_raises(tmp_path):
    unsupported_path = tmp_path / "test_file.unsupported"
    unsupported_path.write_text("This is an unsupported file type.", encoding="utf-8")

    with pytest.raises(ValueError):
        convert_file(unsupported_path, tmp_path / "output")

def test_convert_file_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        convert_file(tmp_path / "nonexistent.txt", tmp_path / "output")