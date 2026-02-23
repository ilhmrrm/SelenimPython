import os
import base64
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

html_file_path = os.path.abspath("reports/report.html")
pdf_output_path = os.path.abspath("reports/OCBC_QA_Report.pdf")

def convert_html_to_pdf():
    print("Concert HTML To PDF")
    
    # Chrome Jalan di layar belakang
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    
    # Buka Browser
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    try:
        # Buka file HTML lokal
        driver.get(f"file:///{html_file_path}")
        
        # Chrome DevTools untuk Print to PDF
        print_options = {
            'printBackground': True,  
            'paperWidth': 8.27,       # Lebar kertas A4
            'paperHeight': 11.69,     # Tinggi kertas A4
            'marginTop': 0.4,
            'marginBottom': 0.4,
        }
        
        # Eksekusi perintah konversi
        result = driver.execute_cdp_cmd("Page.printToPDF", print_options)
        
        # Simpan file PDF
        with open(pdf_output_path, "wb") as f:
            f.write(base64.b64decode(result['data']))
            
        print(f"Created PDF DONE: {pdf_output_path}")
        
    except Exception as e:
        print(f"Error : {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    # Cek dulu apakah file HTML-nya ada
    if os.path.exists(html_file_path):
        convert_html_to_pdf()
    else:
        print("report.html belum ada")