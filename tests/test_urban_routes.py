from data import data
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from pages.urban_routes_page import UrbanRoutesPage
from utils.retrieve_code import retrieve_phone_code


class TestUrbanRoutes:

    def setup_method(self):
        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})

        self.driver = webdriver.Chrome(service=Service(), options=options)
        self.driver.get(data.urban_routes_url)
        self.routes_page = UrbanRoutesPage(self.driver)

    def test_1_set_route(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        assert self.routes_page.get_from() == address_from
        assert self.routes_page.get_to() == address_to

    def test_2_select_comfort_tariff(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        assert self.routes_page.reader_comfort_icon_assert() == "Comfort"

    def test_3_add_phone_number(self):
        address_from = data.address_from
        address_to = data.address_to
        phone_number = data.phone_number
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_phone_button()

        # Uso correcto del método set_phone_input y su respectivo assert
        self.routes_page.set_phone_input(phone_number)
        assert self.routes_page.get_phone_number_assert() == phone_number

        self.routes_page.click_next_button()
        code = retrieve_phone_code(self.driver)
        self.routes_page.set_code_input(code)
        self.routes_page.click_confirm_code()

        assert phone_number in self.routes_page.get_phone_number_value_assert()

    def test_4_add_credit_card(self):
        # Prueba: Agregar una tarjeta de crédito y verificar su vinculación
        address_from = data.address_from
        address_to = data.address_to
        card_number = data.card_number
        card_code = data.card_code

        # 1. Configurar la ruta inicial en la aplicación
        self.routes_page.set_route(address_from, address_to)

        # 2. Hacer clic en el botón de pedir taxi y seleccionar la tarifa Comfort
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()

        # 3. Abrir el modal de métodos de pago y seleccionar agregar tarjeta
        self.routes_page.click_payment_method_button()
        self.routes_page.click_add_card_button()

        # 4. Introducir los datos de la tarjeta y aplicar TAB en el CVV para activar el botón "Enlazar"
        self.routes_page.set_card_number(card_number)
        self.routes_page.set_card_code(card_code)

        # 5. Enlazar la tarjeta y cerrar el modal emergente
        self.routes_page.click_link_card_button()
        self.routes_page.click_close_payment_modal()

        # 6. Validación final: Comprobar que la tarjeta aparece reflejada en los métodos de pago
        assert "Tarjeta" in self.routes_page.get_payment_method_text()

    def test_5_write_a_message_for_driver(self):
        # Prueba 5: Dejar un mensaje para el conductor
        address_from = data.address_from
        address_to = data.address_to
        card_number = data.card_number
        card_code = data.card_code

        # 1. Configurar la ruta inicial en la aplicación
        self.routes_page.set_route(address_from, address_to)

        # 2. Hacer clic en el botón de pedir taxi y seleccionar la tarifa Comfort
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        # 3. Dejar un mensaje al conductor
        self.routes_page.set_message_for_driver(data.message_for_driver)
        assert self.routes_page.get_message_for_driver() == data.message_for_driver

    def test_6_order_blanket_and_handkerchiefs(self):
        # Prueba 6: Pedir una manta y pañuelos
        address_from = data.address_from
        address_to = data.address_to
        card_number = data.card_number
        card_code = data.card_code

        # 1. Configurar la ruta inicial en la aplicación
        self.routes_page.set_route(address_from, address_to)

        # 2. Hacer clic en el botón de pedir taxi y seleccionar la tarifa Comfort
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()

        # 3 Pedir una cobija y pañuelos
        self.routes_page.click_blanket_checkbox()
        assert self.routes_page.get_blanket_checkbox_state() is True

    def test_7_order_2_ice_creams(self):
        # Prueba 7: Pedir 2 helados
        address_from = data.address_from
        address_to = data.address_to
        card_number = data.card_number
        card_code = data.card_code

        # 1. Configurar la ruta inicial en la aplicación
        self.routes_page.set_route(address_from, address_to)

        # 2. Hacer clic en el botón de pedir taxi y seleccionar la tarifa Comfort
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()

        # 3 Pedir 2 helados
        self.routes_page.add_ice_creams(2)
        assert self.routes_page.get_ice_cream_count() == "2"

    def test_8_car_search_modal_appears(self):
        # Prueba 8: Aparece el modal para buscar un taxi
        address_from = data.address_from
        address_to = data.address_to
        card_number = data.card_number
        card_code = data.card_code

        # 1. Configurar la ruta inicial en la aplicación
        self.routes_page.set_route(address_from, address_to)

        # 2. Hacer clic en el botón de pedir taxi y seleccionar la tarifa Comfort
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()

        # 3. Abrir el modal de métodos de pago y seleccionar agregar tarjeta
        self.routes_page.click_payment_method_button()
        self.routes_page.click_add_card_button()

        # 4. Introducir los datos de la tarjeta y aplicar TAB en el CVV para activar el botón "Enlazar"
        self.routes_page.set_card_number(card_number)
        self.routes_page.set_card_code(card_code)

        # 5. Enlazar la tarjeta y cerrar el modal emergente
        self.routes_page.click_link_card_button()
        self.routes_page.click_close_payment_modal()

        self.routes_page.click_request_modal_button()
        # Verificamos que el modal de búsqueda/orden esté visible
        assert self.routes_page.wait.until(
            lambda d: d.find_element(*self.routes_page.search_modal).is_displayed()
        )

    def test_9_wait_for_driver_info(self):
        # Prueba 9 (Opcional): Esperar a que aparezca la información del conductor
        address_from = data.address_from
        address_to = data.address_to
        card_number = data.card_number
        card_code = data.card_code

        # 1. Configurar la ruta inicial en la aplicación
        self.routes_page.set_route(address_from, address_to)

        # 2. Hacer clic en el botón de pedir taxi y seleccionar la tarifa Comfort
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()

        # 3. Abrir el modal de métodos de pago y seleccionar agregar tarjeta
        self.routes_page.click_payment_method_button()
        self.routes_page.click_add_card_button()

        # 4. Introducir los datos de la tarjeta y aplicar TAB en el CVV para activar el botón "Enlazar"
        self.routes_page.set_card_number(card_number)
        self.routes_page.set_card_code(card_code)

        # 5. Enlazar la tarjeta y cerrar el modal emergente
        self.routes_page.click_link_card_button()
        self.routes_page.click_close_payment_modal()

        self.routes_page.click_request_modal_button()
        driver_info_text = self.routes_page.wait_for_driver_info()
        assert driver_info_text is not None

    def teardown_method(self):
        self.driver.quit()