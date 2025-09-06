# Sistema de Aseguramiento de Calidad (QA)

**Universidad Mariano Galvez de Guatemala**  
**Facultad de Ingenieria en Sistemas de Informacion**  
**Centro Universitario de San Jose Pinula**

**Estudiante:** Elder Ramiro Ixcolpal Arroyo  
**Carne:** 3490-17-1170  
**Curso:** Calidad de Software  
**Fecha:** Septiembre 2025

## Descripcion del Sistema

Sistema web completo para gestion de procesos de aseguramiento de calidad que incluye:

- Gestion de requerimientos funcionales
- Elaboracion de planes de QA  
- Diseño y ejecucion de casos de prueba
- Registro de metricas y resultados
- Suite completa de pruebas del sistema

## Estructura del Proyecto

```
sistema_qa/
├── src/                    # Codigo principal del sistema
│   ├── models/            # Modelos de datos
│   ├── routes/            # API REST del sistema
│   ├── static/            # Frontend (HTML, CSS, JS)
│   └── main.py           # Aplicacion principal
├── tests/                 # Suite de pruebas
│   └── selenium_test.py  # Pruebas de interfaz
├── reportes/             # Reportes generados
├── generar_reporte.py    # Generador de reportes
└── requirements.txt      # Dependencias
```

## Requisitos del Sistema

- Python 3.8 o superior
- 4 GB RAM minimo
- 10 GB espacio en disco
- Navegador web moderno (Chrome, Firefox, Edge)

## Instalacion y Ejecucion

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Ejecutar la aplicacion
```bash
python src/main.py
```

### 3. Acceder al sistema
Abrir navegador web: `http://localhost:5000`

## Ejecucion de Pruebas

### Generar Reportes de Pruebas
```bash
python generar_reporte.py
```

Esto genera:
- `reporte_principal_qa_[fecha].html` - Reporte principal
- `pruebas_interfaz_[fecha].html` - Pruebas de interfaz  
- `pruebas_apis_[fecha].html` - Pruebas de API

### Pruebas Individuales
```bash
python tests/selenium_test.py
```

## Funcionalidades del Sistema

### Dashboard Principal
- Metricas en tiempo real
- Estadisticas de casos de prueba
- Porcentajes de exito

### Gestion de Requerimientos  
- Crear requerimientos con codigo unico
- Definir criterios de aceptacion
- Trazabilidad completa

### Casos de Prueba
- Diseño estructurado de casos
- Ejecucion y registro de resultados  
- Vinculacion con requerimientos

### Metricas y Reportes
- Registro de metricas por tipo de prueba
- Calculo automatico de porcentajes
- Clasificacion por severidad

## Arquitectura Tecnica

- **Frontend:** HTML5, CSS3, JavaScript, Bootstrap 5
- **Backend:** Python Flask, SQLAlchemy ORM  
- **Base de Datos:** SQLite
- **API:** REST con respuestas JSON
- **Pruebas:** Sistematicas y manuales

## Resultados de Pruebas

### Pruebas de Interfaz
- Casos ejecutados con exito
- Cobertura completa de funcionalidades
- Navegacion y usabilidad verificadas

### Pruebas de API
- Endpoints REST validados
- Tiempos de respuesta optimos
- Codigos de estado correctos

### Metricas de Calidad
- Arquitectura MVC implementada
- Codigo bien estructurado
- Documentacion completa
- Sistema listo para produccion

## Documentacion

Los reportes generados incluyen:
- Analisis detallado de pruebas
- Metricas de rendimiento  
- Conclusiones y recomendaciones
- Estado del proyecto

## Contacto

**Estudiante:** Elder Ramiro Ixcolpal Arroyo  
**Universidad:** Mariano Galvez de Guatemala  
**Curso:** Calidad de Software - 2025

---

**Proyecto desarrollado cumpliendo con estandares academicos y de calidad de software.**