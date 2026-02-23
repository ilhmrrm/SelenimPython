import pytest
import os
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

URL = "https://www.saucedemo.com/"

# ==========================================
# 1. LOGIN & LOGOUT MODULE
# ==========================================

def test_login_valid(driver):
    driver.get(URL)
    LoginPage(driver).login("standard_user", "secret_sauce")
    assert "PRODUCTS" in InventoryPage(driver).get_title().upper()

def test_login_invalid(driver):
    driver.get(URL)
    LoginPage(driver).login("standard_user", "wrong_password")
    assert "Epic sadface" in LoginPage(driver).get_error_message()

def test_logout(driver):
    driver.get(URL)
    LoginPage(driver).login("standard_user", "secret_sauce")
    InventoryPage(driver).logout()
    assert driver.find_element("id", "login-button").is_displayed()

# ==========================================
# 2. SORTING MODULE
# ==========================================

def test_sorting_z_to_a(driver):
    driver.get(URL)
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory_page = InventoryPage(driver)
    
    inventory_page.sort_products("za")
    assert "Test.allTheThings()" in inventory_page.get_first_item_name()

def test_sorting_price_low_to_high(driver):
    driver.get(URL)
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory_page = InventoryPage(driver)
    
    inventory_page.sort_products("lohi")
    assert "$7.99" in inventory_page.get_first_item_price()

# ==========================================
# 3. ADD & REMOVE CART MODULE
# ==========================================

def test_add_to_cart(driver):
    driver.get(URL)
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory_page = InventoryPage(driver)
    
    inventory_page.add_backpack()
    inventory_page.add_bike_light()
    assert inventory_page.get_cart_count() == "2"

def test_remove_from_cart(driver):
    driver.get(URL)
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory_page = InventoryPage(driver)
    
    inventory_page.add_backpack()
    inventory_page.remove_backpack()
    assert inventory_page.get_cart_count() == "0"

# ==========================================
# 4. CHECKOUT FLOW MODULE (HAPPY PATH & EVIDENCE)
# ==========================================

def test_checkout_happy_path_with_evidence(driver):
    """Skenario E2E Pembelian Sukses + Bukti Screenshot Step-by-Step"""
    os.makedirs("reports/evidence", exist_ok=True)
    
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    checkout_page = CheckoutPage(driver)
    
    # Step 1: Buka Web
    driver.get(URL)
    driver.save_screenshot("reports/evidence/01_Halaman_Login.png")
    
    # Step 2: Login
    login_page.login("standard_user", "secret_sauce")
    driver.save_screenshot("reports/evidence/02_Setelah_Login.png")
    
    # Step 3: Pilih Barang
    inventory_page.add_backpack()
    driver.save_screenshot("reports/evidence/03_Pilih_Barang.png")
    
    # Step 4: Masuk Keranjang
    inventory_page.open_cart()
    driver.save_screenshot("reports/evidence/04_Halaman_Keranjang.png")
    
    # Step 5: Mulai Checkout
    checkout_page.click_checkout()
    driver.save_screenshot("reports/evidence/05_Form_Data_Diri.png")
    
    # Step 6: Isi Data Diri
    checkout_page.fill_checkout_info("Ilham", "Ramadhan", "13430")
    driver.save_screenshot("reports/evidence/06_Data_Terisi.png")
    
    # Step 7: Konfirmasi & Sukses
    checkout_page.click_finish()
    driver.save_screenshot("reports/evidence/07_Pesanan_Selesai.png")
    
    assert "Thank you for your order!" in checkout_page.get_success_message()

# ==========================================
# 5. BUSINESS RULES VALIDATION MODULE
# ==========================================

def test_br_login_mandatory_fields(driver):
    """Rule: Username & Password Mandatory"""
    driver.get(URL)
    
    # Test kosongkan password
    LoginPage(driver).login("standard_user", "")
    assert "Password is required" in LoginPage(driver).get_error_message()
    
    driver.refresh()
    
    # Test kosongkan username
    LoginPage(driver).login("", "secret_sauce")
    assert "Username is required" in LoginPage(driver).get_error_message()

def test_br_checkout_firstname_alphabet_only(driver):
    """Rule: First Name harus Alphabet. Ekspektasi: Muncul Error jika diisi angka."""
    driver.get(URL)
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory_page = InventoryPage(driver)
    checkout_page = CheckoutPage(driver)
    
    inventory_page.add_backpack()
    inventory_page.open_cart()
    checkout_page.click_checkout()
    
    # Input angka di field nama yang salah
    checkout_page.fill_checkout_info("12345", "Ramadhan", "13430")
    
    # Jika error memunculkan ini
    assert "Error" in checkout_page.get_error_message(), "BUG: Sistem menerima angka pada First Name!"

def test_br_checkout_postal_code_numeric_only(driver):
    """Rule: Postal Code harus Numeric. Ekspektasi: Muncul Error jika diisi huruf."""
    driver.get(URL)
    LoginPage(driver).login("standard_user", "secret_sauce")
    InventoryPage(driver).add_backpack()
    InventoryPage(driver).open_cart()
    checkout_page = CheckoutPage(driver)
    checkout_page.click_checkout()
    
    # Input huruf di field kodepos yang salah
    checkout_page.fill_checkout_info("Ilham", "Ramadhan", "JAKARTA")
    assert "Error" in checkout_page.get_error_message(), "BUG: Sistem menerima huruf pada Postal Code!"