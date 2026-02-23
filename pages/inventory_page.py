from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    # Locators
    TITLE_PAGE = (By.CLASS_NAME, "title")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    BURGER_MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    
    # Items
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    REMOVE_BACKPACK = (By.ID, "remove-sauce-labs-backpack")
    ADD_BIKELIGHT = (By.ID, "add-to-cart-sauce-labs-bike-light")
    
    # Harga Item Pertama (untuk validasi sorting)
    FIRST_ITEM_PRICE = (By.XPATH, "(//div[@class='inventory_item_price'])[1]")
    FIRST_ITEM_NAME = (By.XPATH, "(//div[@class='inventory_item_name '])[1]")

    # Actions
    def get_title(self):
        return self.get_text(self.TITLE_PAGE)

    def add_backpack(self):
        self.click(self.ADD_BACKPACK)

    def remove_backpack(self):
        self.click(self.REMOVE_BACKPACK)

    def add_bike_light(self):
        self.click(self.ADD_BIKELIGHT)

    def open_cart(self):
        self.click(self.CART_ICON)

    def get_cart_count(self):
        try:
            return self.get_text(self.CART_BADGE)
        except:
            return "0"

    def sort_products(self, value):
        self.select_dropdown_by_value(self.SORT_DROPDOWN, value)

    def get_first_item_price(self):
        return self.get_text(self.FIRST_ITEM_PRICE)
        
    def get_first_item_name(self):
        return self.get_text(self.FIRST_ITEM_NAME)

    def logout(self):
        self.click(self.BURGER_MENU)
        import time 
        time.sleep(1)
        self.click(self.LOGOUT_LINK)