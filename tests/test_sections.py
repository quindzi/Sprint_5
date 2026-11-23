from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import Main_Locators
from url import MAIN_URL

class TestSections:

    def test_sections_tab(self, driver):
        wait=WebDriverWait(driver, 15)
        driver.get(MAIN_URL)

        wait.until(EC.visibility_of_element_located(Main_Locators.HEADING))

        for tab_locator, section_locator in (Main_Locators.TAB_BUNS, Main_Locators.SECTION_HEADING_BUNS), (Main_Locators.TAB_SAUCES, Main_Locators.SECTION_HEADING_SAUCES), (Main_Locators.TAB_FILLINGS, Main_Locators.SECTION_HEADING_FILLINGS):
            tab = wait.until(EC.element_to_be_clickable(tab_locator))
            driver.execute_script("arguments[0].click();", tab)
            
            wait.until(EC.text_to_be_present_in_element_attribute(tab_locator, "class", "tab_tab_type_current"))
            section = wait.until(EC.visibility_of_element_located(section_locator))

            assert section.is_displayed(), "Заголовок раздела не отобразился после клика по вкладке"

