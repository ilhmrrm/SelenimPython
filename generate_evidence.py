from fpdf import FPDF
import glob
import os

def create_evidence_pdf():
    print("⏳ Sedang menjahit screenshot menjadi PDF...")
    
    # Mengatur format PDF menjadi Landscape (Memanjang) agar sesuai layar laptop
    pdf = FPDF(orientation='L', unit='mm', format='A4')
    
    # Mengambil semua file gambar yang berakhiran .png di folder evidence
    # Perintah sorted() memastikan urutannya sesuai angka (01, 02, dst)
    image_list = sorted(glob.glob("reports/evidence/*.png"))
    
    if not image_list:
        print("❌ Tidak ada screenshot ditemukan! Jalankan test-nya dulu ya.")
        return

    for img_path in image_list:
        pdf.add_page()
        
        # Membuat Judul Halaman dari nama file (misal: 01_Halaman_Login.png -> 01 Halaman Login)
        filename = os.path.basename(img_path)
        title = filename.replace(".png", "").replace("_", " ")
        
        # Menambahkan teks judul di atas gambar
        pdf.set_font("helvetica", style="B", size=16)
        pdf.cell(0, 10, title, align='C', new_x="LMARGIN", new_y="NEXT")
        
        # Menempelkan gambar ke dalam PDF (x=15, y=25 adalah margin, w=265 adalah lebar gambar)
        pdf.image(img_path, x=15, y=25, w=265)

    # Menyimpan hasil akhir
    output_path = "reports/OCBC_Step_by_Step_Evidence.pdf"
    pdf.output(output_path)
    print(f"✅ Selesai! Dokumen Evidence PDF sudah siap di: {output_path}")

if __name__ == "__main__":
    create_evidence_pdf()