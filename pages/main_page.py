from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):

    #  Действия
    def click_constructor(self):
        self.click_to_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    def click_order_feed(self):
        self.click_to_element(MainPageLocators.ORDER_FEED_BUTTON)

    def click_place_an_order(self):
        self.click_to_element(MainPageLocators.PLACE_AN_ORDER)

    def click_ingredient(self):
        self.click_to_element(MainPageLocators.INGREDIENT_R2D3_BUN)

    def close_ingredient_details(self):
        self.click_to_element(MainPageLocators.CLOSE_INGREDIENT_DETAILS_BUTTON)

    def add_ingredient_to_order(self):
        self.click_to_element(MainPageLocators.ADD_INGREDIENT_BUTTON)

    def drag_and_drop_ingredient(self):
        self.drag_and_drop(
            MainPageLocators.INGREDIENT_R2D3_BUN,
            MainPageLocators.ORDER_TARGET_TOP
        )

    #  Проверки
    def is_burger_constructor_visible(self):
        return self.wait_for_section_visible(MainPageLocators.BURGER_CONSTRUCTOR_SECTION)

    def is_order_feed_counter_visible(self):
        return self.wait_for_section_visible(MainPageLocators.COMPLETED_ORDERS)

    def is_ingredient_details_visible(self):
        return self.is_element_displayed(MainPageLocators.CLOSE_INGREDIENT_DETAILS_BUTTON)

    #  Получение данных
    def get_ingredient_counter(self):
        return int(self.get_text_from_element(MainPageLocators.INGREDIENT_COUNTER))

    def get_order_success_message(self):
        return self.get_text_from_element(MainPageLocators.ORDER_SUCCESS_MESSAGE)





