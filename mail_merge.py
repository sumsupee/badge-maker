import pandas as pd
import qrcode
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os
import io

# --- Configuration ---
# Your provided dimensions
NAME_BOX_X = 33.84
NAME_BOX_WIDTH = 220.32
NAME_Y = 233

QR_X, QR_Y = 120, 165
QR_SIZE = 50

# --- Other File Paths ---
TEMPLATE_PDF = 'template.pdf'
DATA_CSV = 'data.csv'
OUTPUT_DIR = 'output'

# --- End of Configuration ---

def register_bebas_neue_font():
    """
    Register the Bebas Neue font for use in PDF generation.
    You'll need to download the Bebas Neue font file (.ttf) and place it in your project directory.
    """
    try:
        # Try to register Bebas Neue font
        # You can download it from Google Fonts: https://fonts.google.com/specimen/Bebas+Neue
        pdfmetrics.registerFont(TTFont('BebasNeue', 'BebasNeue-Regular.ttf'))
        return True
    except FileNotFoundError:
        print("Warning: BebasNeue-Regular.ttf not found. Using default font.")
        print("To use Bebas Neue font:")
        print("1. Download BebasNeue-Regular.ttf from Google Fonts")
        print("2. Place it in your project directory")
        return False

def create_pdf_mail_merge():
    """
    Generates personalized PDFs by merging data from a CSV file
    with a template PDF.
    """
    # (The code to read the CSV and PDF template is the same...)
    try:
        data = pd.read_csv(DATA_CSV)
        template_reader = PdfReader(TEMPLATE_PDF)
        template_page = template_reader.pages[0]
    except FileNotFoundError as e:
        print(f"Error: A required file was not found. {e}")
        return

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        
    # Register the Bebas Neue font
    font_available = register_bebas_neue_font()
    
    print(f"Found {len(data)} records. Starting PDF generation...")

    name_center_x = NAME_BOX_X + (NAME_BOX_WIDTH / 2)
    
    # Create a single writer for all pages
    writer = PdfWriter()

    for index, row in data.iterrows():
        name = row['person_name']
        qr_data = str(row['id'])

        packet = io.BytesIO()
        c = canvas.Canvas(packet, pagesize=template_page.mediabox.upper_right)

        # # --- START DEBUGGING CODE ---
        # # This will draw a thin red rectangle where your name box is defined.
        # # This makes it easy to see if the box is in the right place.
        # c.setStrokeColorRGB(1, 0, 0) # Set the border color to red
        # # We draw the box slightly below the text baseline for better visibility
        # c.rect(NAME_BOX_X, NAME_Y - 5, NAME_BOX_WIDTH, 15, stroke=1, fill=0)
        # # --- END DEBUGGING CODE ---

        # Set font and draw the name text
        if font_available:
            c.setFont('BebasNeue', 24)  # Using Bebas Neue font with size 16
        else:
            c.setFont('Helvetica-Bold', 16)  # Fallback to bold Helvetica
        
        # This is the line that actually centers the text inside the box above.
        c.drawCentredString(name_center_x, NAME_Y, name)
        
        # Generate and draw the QR code (use Image XObject to avoid inline image parsing)
        qr_img = qrcode.make(qr_data)
        
        # Save QR image to BytesIO buffer so ImageReader can read it
        qr_buffer = io.BytesIO()
        qr_img.save(qr_buffer, format='PNG')
        qr_buffer.seek(0)
        
        qr_reader = ImageReader(qr_buffer)
        c.drawImage(qr_reader, QR_X, QR_Y, width=QR_SIZE, height=QR_SIZE, preserveAspectRatio=True, mask='auto')

        c.save()
        packet.seek(0)
        
        # Create a fresh copy of the template page for each person
        template_reader = PdfReader(TEMPLATE_PDF)
        current_template_page = template_reader.pages[0]
        
        # Merge the overlay with the template page
        overlay_reader = PdfReader(packet)
        current_template_page.merge_page(overlay_reader.pages[0])
        
        # Add the merged page to the writer
        writer.add_page(current_template_page)
            
        print(f"Successfully processed '{name}'")

    # Write all pages to a single output file
    output_filename = os.path.join(OUTPUT_DIR, "merged_output.pdf")
    with open(output_filename, 'wb') as output_file:
        writer.write(output_file)

    print(f"\nAll pages have been merged into a single PDF: '{output_filename}'")
    print("Check the output PDF to see the red debug box and adjust your coordinates.")


if __name__ == '__main__':
    create_pdf_mail_merge()