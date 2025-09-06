# Manual de Usuario - Sistema de Aseguramiento de Calidad

**Universidad Mariano Galvez de Guatemala**  
**Facultad de Ingenieria en Sistemas de Informacion**  
**Centro Universitario de San Jose Pinula**

**Estudiante:** Elder Ramiro Ixcolpal Arroyo  
**Carne:** 3490-17-1170  
**Curso:** Calidad de Software  
**Fecha:** Septiembre 2025

---

## Tabla de Contenido

1. [Introduccion](#1-introduccion)
2. [Requisitos del Sistema](#2-requisitos-del-sistema)  
3. [Instalacion y Configuracion](#3-instalacion-y-configuracion)
4. [Acceso al Sistema](#4-acceso-al-sistema)
5. [Funcionalidades Principales](#5-funcionalidades-principales)
6. [Gestion de Requerimientos](#6-gestion-de-requerimientos)
7. [Plan de Aseguramiento de Calidad](#7-plan-de-aseguramiento-de-calidad)
8. [Casos de Prueba](#8-casos-de-prueba)
9. [Metricas y Reportes](#9-metricas-y-reportes)
10. [Resultados de Pruebas](#10-resultados-de-pruebas)
11. [Dashboard Principal](#11-dashboard-principal)
12. [Generacion de Reportes](#12-generacion-de-reportes)
13. [Solucion de Problemas](#13-solucion-de-problemas)
14. [Preguntas Frecuentes](#14-preguntas-frecuentes)

---

## 1. Introduccion

El Sistema de Aseguramiento de Calidad es una aplicacion web completa desarrollada para gestionar procesos de calidad de software de manera integral. Permite documentar requerimientos, planificar actividades de QA, diseñar casos de prueba, registrar metricas y generar reportes profesionales.

### Caracteristicas Principales:
- Gestion completa de requerimientos funcionales
- Elaboracion y seguimiento de planes de QA
- Diseño y ejecucion de casos de prueba
- Registro de metricas de calidad
- Generacion automatica de reportes
- Dashboard con estadisticas en tiempo real
- Interfaz web responsive y moderna

---

## 2. Requisitos del Sistema

### Requisitos Minimos:
- **Sistema Operativo:** Windows 10/11, macOS 10.14+, Ubuntu 18.04+
- **Procesador:** Intel Core i3 o equivalente AMD
- **Memoria RAM:** 4 GB minimo (8 GB recomendado)
- **Espacio en Disco:** 2 GB disponibles
- **Python:** Version 3.8 o superior
- **Navegador Web:** Chrome 90+, Firefox 88+, Safari 14+, Edge 90+

### Requisitos Recomendados:
- **Procesador:** Intel Core i5 o superior
- **Memoria RAM:** 8 GB o mas
- **Conexion a Internet:** Para descarga de dependencias (solo instalacion)

---

## 3. Instalacion y Configuracion

### Paso 1: Preparacion del Entorno

1. **Verificar Python instalado:**
   ```bash
   python --version
   ```
   Debe mostrar Python 3.8 o superior.

2. **Descargar el proyecto:**
   Extraer el archivo del proyecto en una carpeta de su eleccion.

### Paso 2: Instalacion de Dependencias

1. **Abrir terminal/cmd** en la carpeta del proyecto:
   ```bash
   cd sistema_qa
   ```

2. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

### Paso 3: Ejecucion del Sistema

1. **Iniciar la aplicacion:**
   ```bash
   python src/main.py
   ```

2. **Verificar inicio exitoso:**
   Debe mostrar:
   ```
   * Running on http://127.0.0.1:5000
   * Debug mode: on
   ```

---

## 4. Acceso al Sistema

### Acceso Principal:
1. **Abrir navegador web**
2. **Ingresar la URL:** `http://localhost:5000`
3. **Esperar carga completa** de la aplicacion

### Primera Vez:
- El sistema se inicializa automaticamente con datos de ejemplo
- No requiere registro o login inicial
- Todas las funcionalidades estan disponibles inmediatamente

---

## 5. Funcionalidades Principales

El sistema esta organizado en secciones principales accesibles desde el menu lateral:

### Menu de Navegacion:
- **Dashboard:** Vista general con metricas
- **Requerimientos:** Gestion de requerimientos funcionales  
- **Plan de QA:** Planificacion de actividades de calidad
- **Casos de Prueba:** Diseño y ejecucion de pruebas
- **Metricas:** Registro de metricas de calidad
- **Resultados:** Historial de resultados de pruebas

---

## 6. Gestion de Requerimientos

### 6.1 Ver Requerimientos Existentes

1. **Clic en "Requerimientos"** en el menu lateral
2. **Visualizar lista** de requerimientos registrados
3. **Revisar informacion:** codigo, descripcion, criterios de aceptacion

### 6.2 Crear Nuevo Requerimiento

1. **Clic en "Nuevo Requerimiento"**
2. **Completar formulario:**
   - **Codigo:** Identificador unico (ej: REQ-001)
   - **Descripcion:** Descripcion detallada del requerimiento
   - **Criterios de Aceptacion:** Condiciones para considerar completado
3. **Clic en "Guardar"**
4. **Verificar** que aparece en la lista

### 6.3 Editar Requerimientos

1. **Localizar requerimiento** en la lista
2. **Clic en icono de edicion**
3. **Modificar campos** necesarios
4. **Guardar cambios**

---

## 7. Plan de Aseguramiento de Calidad

### 7.1 Crear Plan de QA

1. **Ir a seccion "Plan de QA"**
2. **Clic en "Crear Plan de QA"**
3. **Completar informacion:**
   - **Alcance:** Descripcion del alcance del plan
   - **Tipos de Pruebas:** Unitarias, Integracion, Sistema, Aceptacion
   - **Estrategia:** Metodologia y enfoque de pruebas
   - **Cronograma:** Tiempos estimados para actividades
   - **Roles:** Responsables de cada actividad
4. **Guardar plan**

### 7.2 Consultar Plan Existente

1. **Acceder a "Plan de QA"**
2. **Revisar informacion** del plan actual
3. **Verificar cobertura** de actividades planificadas

---

## 8. Casos de Prueba

### 8.1 Diseñar Caso de Prueba

1. **Ir a "Casos de Prueba"**
2. **Clic en "Nuevo Caso de Prueba"**
3. **Completar informacion:**
   - **Codigo:** Identificador unico (ej: CP-001)
   - **Requerimiento:** Seleccionar requerimiento asociado
   - **Pasos:** Procedimiento detallado paso a paso
   - **Datos de Entrada:** Informacion necesaria para la prueba
   - **Resultado Esperado:** Comportamiento esperado del sistema
4. **Guardar caso de prueba**

### 8.2 Ejecutar Caso de Prueba

1. **Localizar caso de prueba** en la lista
2. **Clic en "Ejecutar"**
3. **Seguir pasos** definidos en el caso
4. **Registrar resultado:**
   - **Resultado Obtenido:** Que ocurrio realmente
   - **Estado:** Aprobado/Rechazado/Pendiente
5. **Guardar ejecucion**

### 8.3 Consultar Historial

1. **Ver lista** de casos ejecutados
2. **Filtrar por estado** (Aprobado/Rechazado/Pendiente)
3. **Revisar detalles** de ejecuciones anteriores

---

## 9. Metricas y Reportes

### 9.1 Registrar Metricas

1. **Ir a seccion "Metricas"**
2. **Clic en "Nueva Metrica"**
3. **Completar datos:**
   - **Tipo de Prueba:** Unitarias, Integracion, Sistema, etc.
   - **Total de Casos:** Cantidad total ejecutada
   - **Casos Aprobados:** Cantidad exitosa
   - **Casos Rechazados:** Cantidad fallida
   - **Porcentaje de Exito:** Se calcula automaticamente
   - **Tiempo Promedio:** Duracion promedio de ejecucion
   - **Observaciones:** Comentarios adicionales
4. **Guardar metrica**

### 9.2 Consultar Metricas Históricas

1. **Ver lista** de metricas registradas
2. **Analizar tendencias** de calidad
3. **Comparar** diferentes periodos de tiempo

---

## 10. Resultados de Pruebas

### 10.1 Registrar Resultado

1. **Acceder a "Resultados"**
2. **Clic en "Nuevo Resultado"**
3. **Completar informacion:**
   - **Tipo de Prueba:** Categoria de la prueba
   - **Descripcion:** Descripcion del resultado
   - **Resultado:** Exitoso/Fallido
   - **Severidad:** Critica/Alta/Media/Baja
   - **Archivo de Evidencia:** Ruta opcional a evidencias
4. **Guardar resultado**

### 10.2 Consultar Historial de Resultados

1. **Revisar lista** de resultados registrados
2. **Filtrar por tipo** de prueba o severidad
3. **Analizar patrones** de defectos encontrados

---

## 11. Dashboard Principal

### 11.1 Metricas en Tiempo Real

El dashboard muestra informacion actualizada:

- **Total de Requerimientos:** Cantidad de requerimientos registrados
- **Total de Casos:** Casos de prueba diseñados  
- **Casos Aprobados:** Casos ejecutados exitosamente
- **Porcentaje de Exito:** Tasa de exito general

### 11.2 Graficos y Estadisticas

- **Graficos visuales** de distribucion de casos
- **Indicadores de progreso** de actividades
- **Alertas** de areas que requieren atencion

---

## 12. Generacion de Reportes

### 12.1 Generar Reportes Automaticos

1. **Ejecutar generador:**
   ```bash
   python generar_reporte.py
   ```

2. **Esperar procesamiento** (puede tomar algunos minutos)

3. **Verificar generacion exitosa:**
   ```
   REPORTES GENERADOS EXITOSAMENTE
   Directorio: sistema_qa/reportes
   ```

### 12.2 Tipos de Reportes Generados

**Reporte Principal:**
- Resumen ejecutivo completo
- Metricas consolidadas
- Estado general del proyecto

**Reporte de APIs:**
- Estado de servicios REST
- Tiempos de respuesta
- Cobertura de endpoints

**Reporte de Interfaces:**
- Resultados de pruebas de interfaz
- Funcionalidades validadas
- Problemas identificados

### 12.3 Acceso a Reportes

1. **Navegar a carpeta:** `sistema_qa/reportes/`
2. **Abrir archivo principal:** `reporte_principal_qa_[fecha].html`
3. **Revisar reportes detallados** segun necesidad

---

## 13. Solucion de Problemas

### 13.1 Problemas de Instalacion

**Error: "Python no reconocido"**
- **Solucion:** Instalar Python desde python.org
- **Verificar:** Agregar Python al PATH del sistema

**Error: "pip no encontrado"**
- **Solucion:** Reinstalar Python con opcion pip incluida
- **Alternativa:** Descargar get-pip.py manualmente

**Error: "Modulo no encontrado"**
- **Solucion:** Ejecutar `pip install -r requirements.txt`
- **Verificar:** Estar en directorio correcto del proyecto

### 13.2 Problemas de Ejecucion

**Error: "Puerto 5000 en uso"**
- **Solucion:** Cerrar otras aplicaciones usando el puerto
- **Alternativa:** Cambiar puerto en archivo main.py

**Aplicacion no carga en navegador:**
- **Verificar:** URL correcta `http://localhost:5000`
- **Revisar:** Firewall o antivirus bloqueando conexion
- **Probar:** Navegador diferente

**Datos no se guardan:**
- **Verificar:** Permisos de escritura en carpeta del proyecto
- **Revisar:** Base de datos no corrupta
- **Solucion:** Reiniciar aplicacion

### 13.3 Problemas de Reportes

**Reportes no se generan:**
- **Verificar:** Aplicacion ejecutandose en localhost:5000
- **Revisar:** Permisos de escritura en carpeta reportes
- **Solucion:** Ejecutar como administrador si necesario

**Error en generacion de reportes:**
- **Verificar:** Todas las dependencias instaladas
- **Revisar:** Espacio suficiente en disco
- **Reintentar:** Ejecutar generador nuevamente

---

## 14. Preguntas Frecuentes

### P: ¿Puedo usar el sistema en varios navegadores simultaneamente?
**R:** Si, el sistema soporta multiples conexiones simultaneas desde diferentes navegadores o pestañas.

### P: ¿Los datos se guardan automaticamente?
**R:** Los datos se guardan al hacer clic en "Guardar" en cada formulario. No hay guardado automatico.

### P: ¿Puedo exportar los datos a Excel?
**R:** Actualmente el sistema genera reportes en formato HTML. Para Excel, puede copiar los datos desde los reportes HTML.

### P: ¿Como hago backup de mis datos?
**R:** Los datos se almacenan en `src/database/app.db`. Copie este archivo para hacer backup.

### P: ¿Puedo personalizar los reportes?
**R:** Si, puede modificar el archivo `generar_reporte.py` para personalizar formato y contenido de reportes.

### P: ¿El sistema requiere conexion a internet?
**R:** No, solo se necesita internet para la instalacion inicial de dependencias. Luego funciona completamente offline.

### P: ¿Como actualizo el sistema?
**R:** Reemplace los archivos del sistema manteniendo la carpeta database con sus datos.

### P: ¿Puedo cambiar el puerto de ejecucion?
**R:** Si, modifique la linea `app.run(host='0.0.0.0', port=5000)` en `src/main.py` cambiando 5000 por el puerto deseado.

---

## Contacto y Soporte

**Desarrollador:** Elder Ramiro Ixcolpal Arroyo  
**Universidad:** Mariano Galvez de Guatemala  
**Curso:** Calidad de Software  
**Año:** 2025

**Para soporte tecnico:**
1. Consultar seccion "Solucion de Problemas"
2. Revisar documentacion tecnica en README.md
3. Verificar logs de la aplicacion en la consola

---

**Copyright © 2025 Universidad Mariano Galvez de Guatemala. Todos los derechos reservados.**

*Este manual fue desarrollado como parte del proyecto academico de Calidad de Software.*