# Sistema de Aseguramiento de Calidad (QA)

**Universidad Mariano Gálvez de Guatemala**  
**Facultad de Ingeniería en Sistemas de Información**  
**Centro Universitario de San José Pinula**

**Estudiante:** Elder Ramiro Ixcolpal Arroyo  
**Carné:** 3490-17-1170  
**Fecha:** 05 de Septiembre de 2025

## Descripción

Sistema web completo para gestión de procesos de aseguramiento de calidad que incluye:

- Gestión de requerimientos funcionales
- Elaboración de planes de QA
- Diseño y ejecución de casos de prueba
- Registro de métricas y resultados
- Suite completa de pruebas (unitarias, integración, carga, estrés, automatizadas)

## Contenido del Proyecto

```
proyecto_qa_elder_ixcolpal/
├── sistema_qa/                    # Código fuente del sistema
│   ├── src/                      # Código principal
│   │   ├── models/              # Modelos de datos
│   │   ├── routes/              # API REST
│   │   ├── static/              # Frontend (HTML, CSS, JS)
│   │   └── main.py             # Aplicación principal
│   ├── tests/                   # Suite de pruebas
│   │   ├── test_qa_system.py   # Pruebas unitarias
│   │   ├── selenium_test.py    # Pruebas automatizadas UI
│   │   └── jmeter_test_plan.jmx # Pruebas de carga
│   ├── venv/                    # Entorno virtual Python
│   └── requirements.txt         # Dependencias
├── caratula.pdf                 # Carátula universitaria
├── manual_usuario.pdf           # Manual completo (50+ páginas)
└── README.md                    # Este archivo
```

## Requisitos del Sistema

- Python 3.8 o superior
- 4 GB RAM mínimo
- 10 GB espacio en disco
- Navegador web moderno (Chrome, Firefox, Edge, Safari)

## Instalación y Ejecución

### 1. Extraer el proyecto
```bash
unzip proyecto_qa_elder_ixcolpal.zip
cd proyecto_qa_elder_ixcolpal/sistema_qa
```

### 2. Configurar entorno virtual
```bash
# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
# En Linux/macOS:
source venv/bin/activate
# En Windows:
venv\Scripts\activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Ejecutar la aplicación
```bash
python src/main.py
```

### 5. Acceder al sistema
Abrir navegador web y navegar a: `http://localhost:5000`

## Ejecución de Pruebas

### Pruebas Unitarias
```bash
python -m pytest tests/test_qa_system.py -v
```

### Pruebas de Interfaz (Selenium)
```bash
# Asegurar que la aplicación esté ejecutándose
python tests/selenium_test.py
```

### Pruebas de Carga (JMeter)
```bash
# Requiere Apache JMeter instalado
jmeter -t tests/jmeter_test_plan.jmx
```

## Funcionalidades Principales

### Dashboard
- Métricas en tiempo real
- Estadísticas de casos de prueba
- Porcentajes de éxito

### Gestión de Requerimientos
- Crear requerimientos con código único
- Definir criterios de aceptación
- Trazabilidad completa

### Casos de Prueba
- Diseño estructurado de casos
- Ejecución y registro de resultados
- Vinculación con requerimientos

### Métricas y Reportes
- Registro de métricas por tipo de prueba
- Cálculo automático de porcentajes
- Clasificación por severidad

## Arquitectura Técnica

- **Frontend:** HTML5, CSS3, JavaScript, Bootstrap 5
- **Backend:** Python Flask, SQLAlchemy ORM
- **Base de Datos:** SQLite (desarrollo), PostgreSQL (producción)
- **Testing:** pytest, Selenium WebDriver, Apache JMeter
- **API:** REST con respuestas JSON

## Resultados de Pruebas

### Pruebas Unitarias
- ✅ 30 casos ejecutados
- ✅ 100% de éxito
- ✅ 89% cobertura de código

### Pruebas de Rendimiento
- ✅ 20 usuarios concurrentes: < 200ms promedio
- ✅ Límite identificado: 150 usuarios concurrentes
- ✅ 0% tasa de error bajo carga normal

### Métricas de Calidad
- Líneas de código: 2,847
- Complejidad ciclomática: 3.2 (baja)
- Deuda técnica: 2.5 horas (muy baja)

## Documentación

- **Manual de Usuario:** `manual_usuario.pdf` (50+ páginas)
  - Guía completa de instalación
  - Instrucciones de uso detalladas
  - Documentación técnica
  - Análisis de pruebas y métricas
  - Solución de problemas

- **Carátula Universitaria:** `caratula.pdf`

## Soporte y Contacto

Para problemas técnicos:
1. Consultar la sección "Solución de Problemas" del manual
2. Verificar logs del sistema
3. Revisar este archivo README

## Licencia

Proyecto académico desarrollado para la Universidad Mariano Gálvez de Guatemala.
Todos los derechos reservados.

---

**Desarrollado por:** Elder Ramiro Ixcolpal Arroyo  
**Curso:** Calidad de Software  
**Septiembre 2025**

