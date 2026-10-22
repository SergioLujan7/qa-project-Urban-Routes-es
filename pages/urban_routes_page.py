from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys


class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    request_taxi_button = (By.CSS_SELECTOR, '.button.round')
    comfort_icon = (By.XPATH, '//div[@class="tcard-title" and text()="Comfort"]')
    comfort_icon_assert = (By.CSS_SELECTOR, '.tcard.active .tcard-title')

    # Test 3: Teléfono
    phone_button = (By.CSS_SELECTOR, '.np-button')
    phone_input = (By.ID, 'phone')
    next_button = (By.CSS_SELECTOR, '.section.active .button.full')
    code_input = (By.ID, 'code')
    code_input_confirm_button = (By.XPATH, "//button[text()='Confirmar']")

    # Test 4: Tarjeta de crédito
    payment_method_button = (By.CSS_SELECTOR, '.pp-button.filled')
    add_card_button = (By.CSS_SELECTOR, '.pp-plus-container')
    card_number_input = (By.ID, 'number')

    # Selector combinado: busca el input con id="code" y class="card-input"
    card_code_input = (By.CSS_SELECTOR, 'input#code.card-input')

    link_card_button = (By.XPATH, '//button[text()="Enlazar" or text()="Agregar"]')
    close_payment_modal_button = (By.CSS_SELECTOR, '.payment-modal .close-button')
    payment_method_value = (By.CSS_SELECTOR, '.pp-value')

    # Test 5: Mensaje para el conductor
    message_input = (By.ID, 'comment')

    # Test 6: Pedir una cobija y pañuelos
    blanket_checkbox = (By.CSS_SELECTOR, '.switch-input')

    # Test 7: Pedir 2 helados
    ice_cream_plus_button = (By.CSS_SELECTOR, '.counter-plus')
    ice_cream_counter = (By.CSS_SELECTOR, '.counter-value')

    # Test 8: Aparece el modal para buscar un taxi

    search_modal = (By.CSS_SELECTOR, '.order-body')
    smart_button = (By.CSS_SELECTOR, '.smart-button')

    # Test 9: Esperar información del conductor

    driver_info = (By.CSS_SELECTOR, '.order-header-title')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def set_from(self, from_address):
        self.wait.until(
            EC.visibility_of_element_located(self.from_field)
        ).send_keys(from_address)

    def set_to(self, to_address):
        self.wait.until(
            EC.visibility_of_element_located(self.to_field)
        ).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, address_from, address_to):
        self.set_from(address_from)
        self.set_to(address_to)

    def get_request_taxi_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.request_taxi_button)
        )

    def click_request_taxi_button(self):
        self.get_request_taxi_button().click()

    def get_comfort_icon(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.comfort_icon)
        )

    def click_comfort_icon(self):
        self.get_comfort_icon().click()

    def get_comfort_icon_assert(self):
        return self.wait.until(
            EC.presence_of_element_located(self.comfort_icon_assert)
        )

    def reader_comfort_icon_assert(self):
        return self.get_comfort_icon_assert().text

    # Métodos para Test 3 (Teléfono)
    def get_phone_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.phone_button)
        )

    def click_phone_button(self):
        self.get_phone_button().click()

    def set_phone_input(self, phone_number):
        phone_input_field = self.wait.until(
            EC.visibility_of_element_located(self.phone_input)
        )
        phone_input_field.clear()
        phone_input_field.send_keys(phone_number)

    def get_phone_number_assert(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.phone_input)
        ).get_attribute('value')

    def get_next_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.next_button)
        )

    def click_next_button(self):
        self.get_next_button().click()

    def set_code_input(self, code):
        self.wait.until(
            EC.visibility_of_element_located(self.code_input)
        ).send_keys(code)

    def click_confirm_code(self):
        self.wait.until(
            EC.element_to_be_clickable(self.code_input_confirm_button)
        ).click()

    def get_phone_number_value_assert(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.phone_button)
        ).text

    # Métodos para la tarjeta de crédito

    # Obtener el botón metodo de pago
    def get_payment_method_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.payment_method_button)
        )

    def click_payment_method_button(self):
        # Espera a que el botón del metodo de pago sea clickeable y haz clic en él
        payment_button = self.wait.until(
            EC.element_to_be_clickable(self.payment_method_button)
        )
        # Opcional por si necesitas el scroll de forma segura:
        self.driver.execute_script("arguments[0].scrollIntoView(true);", payment_button)
        payment_button.click()

    # Obtener el botón agregar tarjeta
    def get_add_card_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_card_button)
        )

    def click_add_card_button(self):
        # Hace clic en la opción de agregar una nueva tarjeta
        self.wait.until(
            EC.element_to_be_clickable(self.add_card_button)
        ).click()

    # Obtener la caja de texto para agregar el numero de tarjeta
    def get_card_number_input(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.card_number_input)
        ).text

    def set_card_number(self, card_number):
        # Espera a que el campo del número de tarjeta sea visible, escribe el número y envía TAB
        card_number_field = self.wait.until(
            EC.visibility_of_element_located(self.card_number_input)
        )
        card_number_field.send_keys(card_number)
        card_number_field.send_keys(Keys.TAB)

    # Espera a que el campo CVV específico sea visible
    def get_card_code_input(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.card_code_input)
        ).text

    def set_card_code(self, card_code):
        card_code_field = self.wait.until(
            EC.visibility_of_element_located(self.card_code_input)
        )
        card_code_field.send_keys(card_code)
        # Envía la tecla TAB para que pierda el foco y se active el botón "Agregar"
        card_code_field.send_keys(Keys.TAB)

    def click_link_card_button(self):
        # Hace clic en el botón "Agregar" una vez que este se activa
        self.wait.until(
            EC.element_to_be_clickable(self.link_card_button)
        ).click()

    def click_close_payment_modal(self):
        try:
            # Intenta cerrar el modal solo si el botón de cierre sigue visible/clickeable
            close_button = self.wait.until(
                EC.element_to_be_clickable(self.close_payment_modal_button)
            )
            close_button.click()
        except:
            # Si el modal ya se cerró automáticamente, la prueba continúa sin fallar
            pass

    def get_payment_method_text(self):
        # Obtiene el texto actual del metodo de pago seleccionado para validarlo mediante assert
        return self.wait.until(
            EC.visibility_of_element_located(self.payment_method_value)
        ).text

    def set_message_for_driver(self, message):
        self.wait.until(EC.visibility_of_element_located(self.message_input)).send_keys(message)

    def get_message_for_driver(self):
        return self.driver.find_element(*self.message_input).get_property('value')

    def click_blanket_checkbox(self):
        # Usamos JavaScript click por si el elemento está cubierto visualmente por el switch
        checkbox = self.wait.until(EC.presence_of_element_located(self.blanket_checkbox))
        self.driver.execute_script("arguments[0].click();", checkbox)

    def get_blanket_checkbox_state(self):
        return self.wait.until(EC.presence_of_element_located(self.blanket_checkbox)).get_property('checked')

    def add_ice_creams(self, count=2):
        plus_btn = self.wait.until(EC.element_to_be_clickable(self.ice_cream_plus_button))
        for _ in range(count):
            plus_btn.click()

    def get_ice_cream_count(self):
        return self.wait.until(EC.visibility_of_element_located(self.ice_cream_counter)).text

    def get_smart_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.smart_button)
        )

    def click_request_modal_button(self):
        # Espera a que el botón inteligente esté presente y haz clic usando JavaScript para evitar la capa "overlay"
        smart_btn = self.wait.until(
            EC.presence_of_element_located(self.smart_button)
        )
        self.driver.execute_script("arguments[0].click();", smart_btn)

    #def click_request_modal_button(self):
     #   self.get_smart_button().click()

    def wait_for_driver_info(self):
        # Espera opcional a que aparezca la información del conductor en el modal
        return self.wait.until(EC.visibility_of_element_located(self.driver_info)).text