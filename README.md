
Urban Routes - Pruebas Automatizadas (Python & Selenium)

Este proyecto contiene una suite completa de pruebas automatizadas de extremo a extremo (E2E) para la aplicación web "Urban Routes". Su objetivo principal es validar el flujo completo de reserva de un taxi, asegurando que funcionalidades críticas como la definición de rutas, selección de tarifas, adición de métodos de pago, vinculación de números telefónicos, comentarios para el conductor y aditivos (cobija, pañuelos y helados) funcionen de manera correcta y estable.

Tecnologías y técnicas utilizadas
- Python: Lenguaje de programación principal para la lógica de pruebas.
- Selenium WebDriver: Herramienta principal para la automatización e interacción con el navegador web (Chrome).
- Pytest: Framework de pruebas utilizado para organizar, ejecutar y reportar los resultados de los tests.
- Page Object Model (POM): Patrón de diseño de software que separa los elementos y acciones de las páginas web de los scripts de prueba, facilitando el mantenimiento y la reutilización del código.
- Esperas Explícitas (WebDriverWait y Expected Conditions): Utilizadas para sincronizar de forma segura la ejecución con la carga dinámica de los elementos de la interfaz.
- Localizadores múltiples: Uso combinado de selectores robustos (By.ID, By.CSS_SELECTOR, By.XPATH).

Instrucciones sobre cómo ejecutar las pruebas
1. Clona el repositorio en tu máquina local.
2. Abre el proyecto en tu entorno de desarrollo (por ejemplo, PyCharm o VS Code).
3. Asegúrate de tener un entorno virtual creado y actívalo:
   - En Windows (cmd / terminal):
     bash
     python -m venv .venv
     .venv\Scripts\activate
     
   - En macOS / Linux:
     bash
     python3 -m venv .venv
     source .venv/bin/activate
     
4. Instala las dependencias necesarias ejecutando:
   bash
   pip install -r requirements.txt

5. Ejecuta las pruebas utilizando pytest desde la terminal en el directorio raíz:
Bash
pytest