from fpdf import FPDF
import glob
import os

def create_separate_pdfs():
    print("Split PDF")
    
    image_list = glob.glob("reports/evidence/*.png")
    
    if not image_list:
        print("Screenshot Not Found !")
        return

    for img_path in image_list:
        # Buat PDF baru berukuran Landscape untuk setiap gambar
        pdf = FPDF(orientation='L', unit='mm', format='A4')
        pdf.add_page()
        
        # Ekstrak nama file untuk dijadikan judul di dalam PDF
        filename = os.path.basename(img_path)
        title = filename.replace(".png", "")
        
        # Judul
        pdf.set_font("helvetica", style="B", size=14)
        pdf.cell(0, 10, title, align='C', new_x="LMARGIN", new_y="NEXT")
        
        # Input gambar
        pdf.image(img_path, x=15, y=25, w=265)
        
        # Save PDF dengan nama yang sesuai
        pdf_output = f"reports/evidence/{title}.pdf"
        pdf.output(pdf_output)
        print(f"Berhasil membuat: {pdf_output}")

    print("\nCek folder reports/evidence")

if __name__ == "__main__":
    create_separate_pdfs()