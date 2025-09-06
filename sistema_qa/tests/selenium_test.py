from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
import unittest

class TestSistemaQA(unittest.TestCase):
    
    def setUp(self):
        """Configuracion inicial para las pruebas del sistema"""
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Ejecutar en modo headless
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            self.driver.implicitly_wait(10)
            self.base_url = "http://localhost:5000"  # URL del sistema QA
        except Exception as e:
            self.skipTest(f"No se pudo inicializar el navegador: {e}")
    
    def tearDown(self):
        """Limpieza despues de cada test"""
        if hasattr(self, 'driver'):
            self.driver.quit()
    
    def test_cargar_pagina_principal(self):
        """Test para verificar que la página principal carga correctamente"""
        try:
            self.driver.get(self.base_url)
            
            # Verificar que el título contiene "Sistema de Aseguramiento de Calidad"
            self.assertIn("Sistema de Aseguramiento de Calidad", self.driver.title)
            
            # Verificar que el dashboard está visible
            dashboard = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "dashboard"))
            )
            self.assertTrue(dashboard.is_displayed())
            
            print("OK - Pagina principal cargada correctamente")
            
        except Exception as e:
            self.fail(f"Error al cargar la página principal: {e}")
    
    def test_navegacion_sidebar(self):
        """Test para verificar la navegación del sidebar"""
        try:
            self.driver.get(self.base_url)
            
            # Verificar que todos los enlaces del sidebar están presentes
            enlaces_esperados = [
                "Dashboard",
                "Requerimientos", 
                "Plan de QA",
                "Casos de Prueba",
                "Métricas",
                "Resultados"
            ]
            
            for enlace_texto in enlaces_esperados:
                enlace = self.driver.find_element(By.PARTIAL_LINK_TEXT, enlace_texto)
                self.assertTrue(enlace.is_displayed())
            
            # Hacer clic en "Requerimientos" y verificar que se muestra la sección
            enlace_requerimientos = self.driver.find_element(By.PARTIAL_LINK_TEXT, "Requerimientos")
            enlace_requerimientos.click()
            
            time.sleep(1)  # Esperar a que se complete la transición
            
            # Verificar que la sección de requerimientos está visible
            seccion_requerimientos = self.driver.find_element(By.ID, "requerimientos")
            self.assertTrue(seccion_requerimientos.is_displayed())
            
            print("OK - Navegacion del sidebar funciona correctamente")
            
        except Exception as e:
            self.fail(f"Error en la navegación del sidebar: {e}")
    
    def test_crear_requerimiento_ui(self):
        """Test para crear un requerimiento a través de la interfaz"""
        try:
            self.driver.get(self.base_url)
            
            # Navegar a la sección de requerimientos
            enlace_requerimientos = self.driver.find_element(By.PARTIAL_LINK_TEXT, "Requerimientos")
            enlace_requerimientos.click()
            
            time.sleep(1)
            
            # Hacer clic en el botón "Nuevo Requerimiento"
            boton_nuevo = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Nuevo Requerimiento')]"))
            )
            boton_nuevo.click()
            
            # Esperar a que aparezca el modal
            modal = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "requerimientoModal"))
            )
            
            # Llenar el formulario
            campo_codigo = self.driver.find_element(By.ID, "req-codigo")
            campo_codigo.send_keys("REQ-SELENIUM-001")
            
            campo_descripcion = self.driver.find_element(By.ID, "req-descripcion")
            campo_descripcion.send_keys("Requerimiento creado mediante prueba automatizada con Selenium")
            
            campo_criterios = self.driver.find_element(By.ID, "req-criterios")
            campo_criterios.send_keys("El requerimiento debe ser creado exitosamente y aparecer en la lista")
            
            # Hacer clic en guardar
            boton_guardar = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Guardar')]")
            boton_guardar.click()
            
            # Esperar a que se cierre el modal y se actualice la tabla
            time.sleep(2)
            
            print("OK - Formulario de requerimiento completado correctamente")
            
        except Exception as e:
            self.fail(f"Error al crear requerimiento a través de la UI: {e}")
    
    def test_metricas_dashboard(self):
        """Test para verificar que las métricas del dashboard se muestran"""
        try:
            self.driver.get(self.base_url)
            
            # Verificar que las tarjetas de métricas están presentes
            metricas_esperadas = [
                "total-requerimientos",
                "total-casos", 
                "casos-aprobados",
                "porcentaje-exito"
            ]
            
            for metrica_id in metricas_esperadas:
                elemento_metrica = self.driver.find_element(By.ID, metrica_id)
                self.assertTrue(elemento_metrica.is_displayed())
                
                # Verificar que contiene un valor numérico
                valor = elemento_metrica.text
                self.assertTrue(valor.replace('%', '').replace('.', '').isdigit() or valor == '0')
            
            print("OK - Metricas del dashboard se muestran correctamente")
            
        except Exception as e:
            self.fail(f"Error al verificar métricas del dashboard: {e}")
    
    def test_responsividad_basica(self):
        """Test básico de responsividad"""
        try:
            self.driver.get(self.base_url)
            
            # Probar diferentes tamaños de ventana
            tamaños = [
                (1920, 1080),  # Desktop
                (768, 1024),   # Tablet
                (375, 667)     # Mobile
            ]
            
            for ancho, alto in tamaños:
                self.driver.set_window_size(ancho, alto)
                time.sleep(1)
                
                # Verificar que el contenido principal sigue siendo visible
                contenido_principal = self.driver.find_element(By.TAG_NAME, "main")
                self.assertTrue(contenido_principal.is_displayed())
                
                print(f"OK - Responsividad verificada para {ancho}x{alto}")
            
        except Exception as e:
            self.fail(f"Error al verificar responsividad: {e}")

def ejecutar_pruebas_sistema():
    """Funcion para ejecutar las pruebas del sistema"""
    print("=== Iniciando Pruebas del Sistema QA ===")
    print("Nota: Estas pruebas requieren que el servidor Flask este ejecutandose en localhost:5000")
    print("Para ejecutar el servidor: cd sistema_qa && python src/main.py")
    print()
    
    # Ejecutar las pruebas
    unittest.main(verbosity=2, exit=False)

if __name__ == '__main__':
    ejecutar_pruebas_sistema()

