import unittest
import sys
import os
import json
from datetime import datetime

# Agregar el directorio padre al path para importar los módulos
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.main import app
from src.models.qa_models import Requerimiento, CasoPrueba, PlanQA, Metrica, ResultadoPrueba
from src.models.user import db, User, Product

class TestQASystem(unittest.TestCase):
    
    def setUp(self):
        """Configuración inicial para cada test"""
        self.app = app
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = self.app.test_client()
        
        with self.app.app_context():
            db.create_all()
    
    def tearDown(self):
        """Limpieza después de cada test"""
        with self.app.app_context():
            db.session.remove()
            db.drop_all()
    
    def test_crear_requerimiento(self):
        """Test para crear un requerimiento"""
        data = {
            'codigo': 'REQ-001',
            'descripcion': 'Sistema de login de usuarios',
            'criterios_aceptacion': 'El usuario debe poder iniciar sesión con email y contraseña válidos'
        }
        
        response = self.client.post('/api/requerimientos', 
                                  data=json.dumps(data),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        response_data = json.loads(response.data)
        self.assertIn('message', response_data)
        self.assertIn('id', response_data)
    
    def test_obtener_requerimientos(self):
        """Test para obtener lista de requerimientos"""
        # Primero crear un requerimiento
        with self.app.app_context():
            req = Requerimiento(
                codigo='REQ-001',
                descripcion='Test requerimiento',
                criterios_aceptacion='Criterios de test'
            )
            db.session.add(req)
            db.session.commit()
        
        response = self.client.get('/api/requerimientos')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['codigo'], 'REQ-001')
    
    def test_crear_caso_prueba(self):
        """Test para crear un caso de prueba"""
        # Primero crear un requerimiento
        with self.app.app_context():
            req = Requerimiento(
                codigo='REQ-001',
                descripcion='Test requerimiento',
                criterios_aceptacion='Criterios de test'
            )
            db.session.add(req)
            db.session.commit()
            req_id = req.id
        
        data = {
            'codigo': 'CP-001',
            'requerimiento_id': req_id,
            'pasos': '1. Abrir página de login\n2. Ingresar credenciales\n3. Hacer clic en Iniciar Sesión',
            'datos_entrada': 'email: test@test.com, password: 123456',
            'resultado_esperado': 'El usuario debe ser redirigido al dashboard'
        }
        
        response = self.client.post('/api/casos-prueba',
                                  data=json.dumps(data),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        response_data = json.loads(response.data)
        self.assertIn('message', response_data)
        self.assertIn('id', response_data)
    
    def test_ejecutar_caso_prueba(self):
        """Test para ejecutar un caso de prueba"""
        # Crear requerimiento y caso de prueba
        with self.app.app_context():
            req = Requerimiento(
                codigo='REQ-001',
                descripcion='Test requerimiento',
                criterios_aceptacion='Criterios de test'
            )
            db.session.add(req)
            db.session.commit()
            
            caso = CasoPrueba(
                codigo='CP-001',
                requerimiento_id=req.id,
                pasos='Pasos de prueba',
                resultado_esperado='Resultado esperado'
            )
            db.session.add(caso)
            db.session.commit()
            caso_id = caso.id
        
        data = {
            'resultado_obtenido': 'El usuario fue redirigido correctamente',
            'estado': 'Aprobado'
        }
        
        response = self.client.put(f'/api/casos-prueba/{caso_id}/ejecutar',
                                 data=json.dumps(data),
                                 content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        
        # Verificar que se actualizó el caso
        with self.app.app_context():
            caso_actualizado = CasoPrueba.query.get(caso_id)
            self.assertEqual(caso_actualizado.estado, 'Aprobado')
            self.assertEqual(caso_actualizado.resultado_obtenido, 'El usuario fue redirigido correctamente')
    
    def test_crear_plan_qa(self):
        """Test para crear un plan de QA"""
        data = {
            'alcance': 'Módulos de autenticación y gestión de usuarios',
            'tipos_pruebas': 'Unitarias, Integración, Carga, Estrés, Selenium',
            'estrategia': 'Enfoque mixto manual y automatizado',
            'cronograma': 'Semana 1: Unitarias, Semana 2: Integración, Semana 3: Carga y Estrés',
            'roles': 'QA Lead: Juan Pérez, QA Tester: María García'
        }
        
        response = self.client.post('/api/plan-qa',
                                  data=json.dumps(data),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        response_data = json.loads(response.data)
        self.assertIn('message', response_data)
        self.assertIn('id', response_data)
    
    def test_crear_metrica(self):
        """Test para crear una métrica"""
        data = {
            'tipo_prueba': 'Unitarias',
            'total_casos': 10,
            'casos_aprobados': 9,
            'casos_rechazados': 1,
            'porcentaje_exito': 90.0,
            'tiempo_promedio': 1.5
        }
        
        response = self.client.post('/api/metricas',
                                  data=json.dumps(data),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        response_data = json.loads(response.data)
        self.assertIn('message', response_data)
        self.assertIn('id', response_data)
    
    def test_crear_resultado_prueba(self):
        """Test para crear un resultado de prueba"""
        data = {
            'tipo_prueba': 'Selenium',
            'descripcion': 'Prueba automatizada de login',
            'resultado': 'Prueba ejecutada exitosamente',
            'severidad': 'Baja'
        }
        
        response = self.client.post('/api/resultados-pruebas',
                                  data=json.dumps(data),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        response_data = json.loads(response.data)
        self.assertIn('message', response_data)
        self.assertIn('id', response_data)
    
    def test_estadisticas(self):
        """Test para obtener estadísticas del sistema"""
        # Crear algunos datos de prueba
        with self.app.app_context():
            req = Requerimiento(
                codigo='REQ-001',
                descripcion='Test requerimiento',
                criterios_aceptacion='Criterios de test'
            )
            db.session.add(req)
            db.session.commit()
            
            caso1 = CasoPrueba(
                codigo='CP-001',
                requerimiento_id=req.id,
                pasos='Pasos 1',
                resultado_esperado='Resultado 1',
                estado='Aprobado'
            )
            caso2 = CasoPrueba(
                codigo='CP-002',
                requerimiento_id=req.id,
                pasos='Pasos 2',
                resultado_esperado='Resultado 2',
                estado='Rechazado'
            )
            db.session.add(caso1)
            db.session.add(caso2)
            db.session.commit()
        
        response = self.client.get('/api/estadisticas')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertEqual(data['total_requerimientos'], 1)
        self.assertEqual(data['total_casos'], 2)
        self.assertEqual(data['casos_aprobados'], 1)
        self.assertEqual(data['casos_rechazados'], 1)
        self.assertEqual(data['porcentaje_aprobados'], 50.0)
    
    def test_crear_usuario(self):
        """Test para crear un usuario"""
        data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'password123',
            'role': 'user'
        }
        
        response = self.client.post('/api/users',
                                  data=json.dumps(data),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        response_data = json.loads(response.data)
        self.assertEqual(response_data['username'], 'testuser')
        self.assertEqual(response_data['email'], 'test@example.com')
        self.assertEqual(response_data['role'], 'user')
    
    def test_login_usuario(self):
        """Test para login de usuario"""
        # Primero crear un usuario
        with self.app.app_context():
            user = User(username='testuser', email='test@example.com')
            user.set_password('password123')
            db.session.add(user)
            db.session.commit()
        
        data = {
            'username': 'testuser',
            'password': 'password123'
        }
        
        response = self.client.post('/api/login',
                                  data=json.dumps(data),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        response_data = json.loads(response.data)
        self.assertIn('message', response_data)
        self.assertEqual(response_data['message'], 'Login successful')
    
    def test_crear_producto(self):
        """Test para crear un producto"""
        # Primero hacer login
        with self.app.app_context():
            user = User(username='testuser', email='test@example.com')
            user.set_password('password123')
            db.session.add(user)
            db.session.commit()
        
        # Login
        login_data = {
            'username': 'testuser',
            'password': 'password123'
        }
        self.client.post('/api/login',
                        data=json.dumps(login_data),
                        content_type='application/json')
        
        # Crear producto
        product_data = {
            'name': 'Laptop Test',
            'description': 'Laptop para pruebas',
            'price': 999.99,
            'category': 'Electrónicos',
            'stock': 10
        }
        
        response = self.client.post('/api/products',
                                  data=json.dumps(product_data),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        response_data = json.loads(response.data)
        self.assertEqual(response_data['name'], 'Laptop Test')
        self.assertEqual(response_data['price'], 999.99)
    
    def test_buscar_productos(self):
        """Test para búsqueda de productos"""
        # Crear un usuario y producto
        with self.app.app_context():
            user = User(username='testuser', email='test@example.com')
            user.set_password('password123')
            db.session.add(user)
            db.session.commit()
            
            product = Product(
                name='Laptop HP',
                description='Laptop para desarrollo',
                price=1200.0,
                category='Electrónicos',
                stock=5,
                created_by=user.id
            )
            db.session.add(product)
            db.session.commit()
        
        # Búsqueda por nombre
        response = self.client.get('/api/products?search=Laptop')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['name'], 'Laptop HP')
    
    def test_filtrar_por_categoria(self):
        """Test para filtrar productos por categoría"""
        # Crear productos en diferentes categorías
        with self.app.app_context():
            user = User(username='testuser', email='test@example.com')
            user.set_password('password123')
            db.session.add(user)
            db.session.commit()
            
            product1 = Product(
                name='Laptop',
                price=1000.0,
                category='Electrónicos',
                created_by=user.id
            )
            product2 = Product(
                name='Mouse',
                price=30.0,
                category='Accesorios',
                created_by=user.id
            )
            db.session.add_all([product1, product2])
            db.session.commit()
        
        # Filtrar por categoría
        response = self.client.get('/api/products?category=Electrónicos')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['category'], 'Electrónicos')
    
    def test_obtener_categorias(self):
        """Test para obtener lista de categorías"""
        # Crear productos en diferentes categorías
        with self.app.app_context():
            user = User(username='testuser', email='test@example.com')
            user.set_password('password123')
            db.session.add(user)
            db.session.commit()
            
            products = [
                Product(name='Laptop', price=1000.0, category='Electrónicos', created_by=user.id),
                Product(name='Mouse', price=30.0, category='Accesorios', created_by=user.id),
                Product(name='Teclado', price=80.0, category='Accesorios', created_by=user.id)
            ]
            db.session.add_all(products)
            db.session.commit()
        
        response = self.client.get('/api/categories')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertIn('Electrónicos', data)
        self.assertIn('Accesorios', data)
        self.assertEqual(len(data), 2)

if __name__ == '__main__':
    unittest.main()

