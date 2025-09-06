from src.models.user import User, Product, db
from src.models.qa_models import Requerimiento, CasoPrueba, PlanQA, Metrica, ResultadoPrueba

def create_sample_data():
    """Crear datos de ejemplo para el sistema"""
    
    # Crear usuarios de ejemplo
    admin_user = User(
        username='admin',
        email='admin@qa-system.com',
        role='admin'
    )
    admin_user.set_password('admin123')
    
    test_user = User(
        username='tester1',
        email='tester@qa-system.com',
        role='tester'
    )
    test_user.set_password('test123')
    
    regular_user = User(
        username='user1',
        email='user@qa-system.com',
        role='user'
    )
    regular_user.set_password('user123')
    
    db.session.add_all([admin_user, test_user, regular_user])
    db.session.commit()
    
    # Crear productos de ejemplo
    products = [
        Product(
            name='Laptop HP Pavilion',
            description='Laptop para desarrollo con 16GB RAM, SSD 512GB',
            price=1299.99,
            category='Electrónicos',
            stock=10,
            created_by=admin_user.id
        ),
        Product(
            name='Mouse Inalámbrico Logitech',
            description='Mouse ergonómico con batería de larga duración',
            price=29.99,
            category='Accesorios',
            stock=50,
            created_by=admin_user.id
        ),
        Product(
            name='Teclado Mecánico',
            description='Teclado mecánico RGB para gaming y programación',
            price=89.99,
            category='Accesorios',
            stock=25,
            created_by=admin_user.id
        ),
        Product(
            name='Monitor 24 Pulgadas',
            description='Monitor Full HD IPS para trabajo profesional',
            price=199.99,
            category='Electrónicos',
            stock=15,
            created_by=admin_user.id
        ),
        Product(
            name='Webcam HD',
            description='Cámara web 1080p para videoconferencias',
            price=49.99,
            category='Accesorios',
            stock=30,
            created_by=test_user.id
        ),
        Product(
            name='Disco Duro Externo 1TB',
            description='Almacenamiento portátil USB 3.0',
            price=79.99,
            category='Almacenamiento',
            stock=20,
            created_by=test_user.id
        ),
        Product(
            name='Router WiFi 6',
            description='Router de alta velocidad para redes domésticas',
            price=149.99,
            category='Networking',
            stock=8,
            created_by=regular_user.id
        ),
        Product(
            name='Auriculares Bluetooth',
            description='Auriculares inalámbricos con cancelación de ruido',
            price=159.99,
            category='Audio',
            stock=40,
            created_by=regular_user.id
        ),
        Product(
            name='Tablet Android',
            description='Tablet 10 pulgadas para productividad',
            price=299.99,
            category='Electrónicos',
            stock=12,
            created_by=admin_user.id
        ),
        Product(
            name='Cargador Universal USB-C',
            description='Cargador rápido compatible con múltiples dispositivos',
            price=24.99,
            category='Accesorios',
            stock=60,
            created_by=test_user.id
        )
    ]
    
    db.session.add_all(products)
    db.session.commit()
    
    # Crear datos de QA de ejemplo
    requerimientos = [
        Requerimiento(
            codigo='REQ-001',
            descripcion='Sistema de registro de usuarios',
            criterios_aceptacion='El usuario debe poder registrarse con email único y contraseña segura'
        ),
        Requerimiento(
            codigo='REQ-002', 
            descripcion='Sistema de autenticación (login)',
            criterios_aceptacion='El usuario debe poder iniciar sesión con credenciales válidas'
        ),
        Requerimiento(
            codigo='REQ-003',
            descripcion='Gestión de productos - CRUD completo',
            criterios_aceptacion='Crear, leer, actualizar y eliminar productos con validaciones'
        ),
        Requerimiento(
            codigo='REQ-004',
            descripcion='Búsqueda avanzada de productos',
            criterios_aceptacion='Filtrar por categoría y texto con resultados en tiempo real'
        ),
        Requerimiento(
            codigo='REQ-005',
            descripcion='Dashboard con métricas de QA',
            criterios_aceptacion='Mostrar estadísticas actualizadas del proceso de testing'
        )
    ]
    
    db.session.add_all(requerimientos)
    db.session.commit()
    
    # Crear casos de prueba
    casos_prueba = [
        CasoPrueba(
            codigo='CP-001',
            requerimiento_id=1,
            pasos='1. Acceder a registro\n2. Llenar formulario\n3. Enviar datos',
            datos_entrada='username: testuser, email: test@example.com, password: secure123',
            resultado_esperado='Usuario registrado exitosamente',
            resultado_obtenido='Usuario creado correctamente en base de datos',
            estado='Aprobado'
        ),
        CasoPrueba(
            codigo='CP-002',
            requerimiento_id=2,
            pasos='1. Abrir login\n2. Ingresar credenciales\n3. Hacer clic en Iniciar Sesión',
            datos_entrada='username: admin, password: admin123',
            resultado_esperado='Redirección al dashboard principal',
            resultado_obtenido='Login exitoso y sesión iniciada',
            estado='Aprobado'
        ),
        CasoPrueba(
            codigo='CP-003',
            requerimiento_id=3,
            pasos='1. Crear producto\n2. Verificar almacenamiento\n3. Editar datos',
            datos_entrada='nombre: Laptop Test, precio: 1000, categoria: Electronics',
            resultado_esperado='Producto gestionado correctamente',
            resultado_obtenido='Error en validación de precio negativo',
            estado='Rechazado'
        ),
        CasoPrueba(
            codigo='CP-004',
            requerimiento_id=4,
            pasos='1. Usar barra de búsqueda\n2. Aplicar filtros\n3. Verificar resultados',
            datos_entrada='search: "Laptop", category: "Electrónicos"',
            resultado_esperado='Resultados filtrados correctamente',
            resultado_obtenido='Búsqueda funciona pero hay delay en respuesta',
            estado='Aprobado'
        ),
        CasoPrueba(
            codigo='CP-005',
            requerimiento_id=5,
            pasos='1. Acceder al dashboard\n2. Verificar métricas\n3. Validar cálculos',
            datos_entrada='N/A - visualización de datos',
            resultado_esperado='Métricas actualizadas y precisas',
            resultado_obtenido='Dashboard muestra datos correctos en tiempo real',
            estado='Aprobado'
        )
    ]
    
    db.session.add_all(casos_prueba)
    db.session.commit()
    
    # Crear plan de QA
    plan_qa = PlanQA(
        alcance='Módulos de autenticación, gestión de productos, búsqueda y dashboard',
        tipos_pruebas='Unitarias, Integración, Carga, Estrés, Automatizadas (Selenium)',
        estrategia='Enfoque mixto: 70% automatizado, 30% manual. Uso de pytest, Selenium WebDriver y JMeter',
        cronograma='Semana 1: Pruebas unitarias, Semana 2: Integración, Semana 3: Carga y estrés, Semana 4: Automatización UI',
        roles='QA Lead: Elder Ixcolpal, QA Tester: Sistema Automatizado, QA Analyst: Revisión manual'
    )
    
    db.session.add(plan_qa)
    db.session.commit()
    
    # Crear métricas
    metricas = [
        Metrica(
            tipo_prueba='Unitarias',
            total_casos=25,
            casos_aprobados=23,
            casos_rechazados=2,
            porcentaje_exito=92.0,
            tiempo_promedio=0.5,
            observaciones='Cobertura de código: 89%'
        ),
        Metrica(
            tipo_prueba='Integración',
            total_casos=12,
            casos_aprobados=10,
            casos_rechazados=2,
            porcentaje_exito=83.33,
            tiempo_promedio=2.1,
            observaciones='Problemas menores en comunicación entre módulos'
        ),
        Metrica(
            tipo_prueba='Selenium (UI)',
            total_casos=8,
            casos_aprobados=8,
            casos_rechazados=0,
            porcentaje_exito=100.0,
            tiempo_promedio=5.2,
            observaciones='Automatización completa exitosa'
        ),
        Metrica(
            tipo_prueba='Carga (20 usuarios)',
            total_casos=5,
            casos_aprobados=4,
            casos_rechazados=1,
            porcentaje_exito=80.0,
            tiempo_promedio=1.8,
            observaciones='Tiempo de respuesta promedio: 1.2s'
        ),
        Metrica(
            tipo_prueba='Estrés (hasta 150)',
            total_casos=3,
            casos_aprobados=2,
            casos_rechazados=1,
            porcentaje_exito=66.67,
            tiempo_promedio=4.5,
            observaciones='Falla con más de 150 usuarios concurrentes'
        )
    ]
    
    db.session.add_all(metricas)
    db.session.commit()
    
    # Crear resultados de pruebas
    resultados = [
        ResultadoPrueba(
            tipo_prueba='Unitarias',
            descripcion='Validación de funciones de autenticación',
            resultado='23 de 25 casos aprobados. Fallos en validación de emails duplicados',
            severidad='Media'
        ),
        ResultadoPrueba(
            tipo_prueba='Selenium',
            descripcion='Automatización de flujo completo de usuario',
            resultado='Script ejecutado exitosamente en Chrome, Firefox y Edge',
            severidad='Baja'
        ),
        ResultadoPrueba(
            tipo_prueba='Carga',
            descripcion='Prueba de 20 usuarios concurrentes durante 10 minutos',
            resultado='Sistema estable. Tiempo de respuesta promedio: 1.2s',
            severidad='Baja'
        ),
        ResultadoPrueba(
            tipo_prueba='Estrés',
            descripcion='Incremento gradual hasta 200 usuarios concurrentes',
            resultado='Fallo del sistema a los 150 usuarios. Timeout en base de datos',
            severidad='Alta'
        ),
        ResultadoPrueba(
            tipo_prueba='Integración',
            descripcion='Comunicación entre módulos de productos y usuarios',
            resultado='Integración correcta. Leve delay en sincronización de sesiones',
            severidad='Media'
        )
    ]
    
    db.session.add_all(resultados)
    db.session.commit()
    
    print("Datos de ejemplo creados exitosamente!")
    print(f"Usuarios creados: {len([admin_user, test_user, regular_user])}")
    print(f"Productos creados: {len(products)}")
    print(f"Requerimientos creados: {len(requerimientos)}")
    print(f"Casos de prueba creados: {len(casos_prueba)}")
    print(f"Métricas creadas: {len(metricas)}")
    print(f"Resultados creados: {len(resultados)}")
    print("\nCredenciales de acceso:")
    print("- Admin: admin/admin123")
    print("- Tester: tester1/test123")
    print("- Usuario: user1/user123")