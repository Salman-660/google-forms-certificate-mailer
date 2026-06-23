import os
from reportlab.pdfgen import canvas
from pypdf import PdfReader, PdfWriter

def generate_certificate(recipient_name, template_path, output_path, x, y, font_size):
    """
    Overlays a centered participant name onto the base PDF design template.
    """
    temp_canvas_path = "temp_layer.pdf"
    
    reader = PdfReader(template_path)
    first_page = reader.pages[0]
    page_width = float(first_page.mediabox.width)
    page_height = float(first_page.mediabox.height)
    
    c = canvas.Canvas(temp_canvas_path, pagesize=(page_width, page_height))
    c.setFont("Helvetica-Bold", font_size)
    c.drawCentredString(x=x, y=y, text=recipient_name)
    c.save()

    name_reader = PdfReader(temp_canvas_path)
    writer = PdfWriter()
    
    clean_page = reader.pages[0]
    clean_page.merge_page(name_reader.pages[0])
    writer.add_page(clean_page)
    
    with open(output_path, "wb") as out_file:
        writer.write(out_file)
        
    if os.path.exists(temp_canvas_path):
        os.remove(temp_canvas_path)