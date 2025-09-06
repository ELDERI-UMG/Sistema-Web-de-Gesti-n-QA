# Requerimientos Funcionales - Sistema QA

**Universidad Mariano Gálvez de Guatemala**  
**Proyecto:** Sistema de Aseguramiento de Calidad  
**Estudiante:** Elder Ramiro Ixcolpal Arroyo  
**Carné:** 3490-17-1170

---

## RF-001: Registro de Usuarios
**Descripción:** El sistema debe permitir el registro de nuevos usuarios con información básica.

**Criterios de Aceptación:**
- El usuario debe proporcionar username, email y password únicos
- El sistema debe validar formato de email
- El password debe tener mínimo 6 caracteres
- El sistema debe verificar que username y email no existan previamente
- Se debe asignar rol por defecto 'user'

**Prioridad:** Alta  
**Estado:** Implementado

---

## RF-002: Autenticación de Usuarios (Login)
**Descripción:** El sistema debe permitir la autenticación segura de usuarios registrados.

**Criterios de Aceptación:**
- El usuario debe ingresar username y password válidos
- El sistema debe verificar credenciales contra base de datos
- Solo usuarios activos pueden iniciar sesión
- El sistema debe crear sesión segura tras login exitoso
- Debe mostrar mensaje de error para credenciales inválidas

**Prioridad:** Alta  
**Estado:** Implementado

---

## RF-003: Gestión de Perfil de Usuario
**Descripción:** Los usuarios autenticados deben poder consultar y actualizar su información personal.

**Criterios de Aceptación:**
- Solo usuarios autenticados pueden acceder a su perfil
- El sistema debe mostrar información actual del usuario
- Los usuarios pueden actualizar email y datos básicos
- El sistema debe validar cambios antes de guardar
- No se puede modificar username una vez creado

**Prioridad:** Media  
**Estado:** Implementado

---

## RF-004: Gestión de Productos - Crear
**Descripción:** Los usuarios autenticados deben poder crear nuevos productos en el sistema.

**Criterios de Aceptación:**
- Solo usuarios autenticados pueden crear productos
- Campos obligatorios: nombre, precio, categoría
- Campos opcionales: descripción, stock inicial
- El sistema debe registrar quien creó el producto
- Precio debe ser valor numérico positivo

**Prioridad:** Alta  
**Estado:** Implementado

---

## RF-005: Gestión de Productos - Consultar
**Descripción:** El sistema debe permitir consultar productos existentes con filtros opcionales.

**Criterios de Aceptación:**
- Cualquier usuario puede consultar productos activos
- Debe mostrar información completa del producto
- Debe permitir filtrar por categoría
- Debe permitir búsqueda por nombre o descripción
- Solo mostrar productos marcados como activos

**Prioridad:** Alta  
**Estado:** Implementado

---

## RF-006: Gestión de Productos - Actualizar
**Descripción:** Los usuarios autenticados deben poder actualizar información de productos.

**Criterios de Aceptación:**
- Solo usuarios autenticados pueden actualizar productos
- Debe permitir modificar todos los campos editables
- El sistema debe validar datos antes de guardar
- Debe mantener auditoría de cambios
- Debe verificar que el producto existe

**Prioridad:** Media  
**Estado:** Implementado

---

## RF-007: Gestión de Productos - Desactivar
**Descripción:** Los usuarios autenticados deben poder desactivar productos (eliminación lógica).

**Criterios de Aceptación:**
- Solo usuarios autenticados pueden desactivar productos
- No se debe eliminar físicamente, solo marcar como inactivo
- Productos inactivos no aparecen en búsquedas públicas
- Debe confirmarse la acción antes de ejecutar
- Sistema debe registrar quien y cuando desactivó

**Prioridad:** Media  
**Estado:** Implementado

---

## RF-008: Búsqueda Avanzada de Productos
**Descripción:** El sistema debe proporcionar funcionalidades de búsqueda avanzada para productos.

**Criterios de Aceptación:**
- Búsqueda por texto en nombre y descripción (case-insensitive)
- Filtro por categoría con listado dinámico
- Combinación de filtros (texto + categoría)
- Resultados ordenados por relevancia
- Búsqueda debe ser rápida (< 500ms)

**Prioridad:** Alta  
**Estado:** Implementado

---

## RF-009: Gestión de Categorías
**Descripción:** El sistema debe proporcionar listado dinámico de categorías basado en productos existentes.

**Criterios de Aceptación:**
- Listado automático de categorías únicas
- Solo mostrar categorías de productos activos
- Actualización automática al crear/modificar productos
- Ordenamiento alfabético de categorías
- API endpoint independiente para categorías

**Prioridad:** Media  
**Estado:** Implementado

---

## RF-010: Gestión de Requerimientos QA
**Descripción:** El sistema debe permitir crear, consultar y gestionar requerimientos del proceso de QA.

**Criterios de Aceptación:**
- Crear requerimientos con código único
- Campos: descripción, criterios de aceptación, fecha
- Consultar listado completo de requerimientos
- Interfaz intuitiva para gestión
- Trazabilidad completa de requerimientos

**Prioridad:** Alta  
**Estado:** Implementado (Base)

---

## RF-011: Plan de Aseguramiento de Calidad
**Descripción:** El sistema debe permitir crear y gestionar planes de QA estructurados.

**Criterios de Aceptación:**
- Definir alcance y módulos a probar
- Especificar tipos de pruebas a ejecutar
- Estrategia de pruebas (manual vs automatizada)
- Cronograma tentativo de ejecución
- Definición de roles y responsabilidades

**Prioridad:** Alta  
**Estado:** Implementado (Base)

---

## RF-012: Casos de Prueba
**Descripción:** El sistema debe permitir diseñar, ejecutar y gestionar casos de prueba estructurados.

**Criterios de Aceptación:**
- Crear casos con estructura definida (ID, pasos, datos, resultado esperado)
- Vincular casos con requerimientos
- Registrar ejecución y resultados
- Estados: Aprobado, Rechazado, Pendiente
- Trazabilidad caso-requerimiento

**Prioridad:** Alta  
**Estado:** Implementado (Base)

---

## RF-013: Registro de Métricas de Pruebas
**Descripción:** El sistema debe permitir registrar y calcular métricas de diferentes tipos de pruebas.

**Criterios de Aceptación:**
- Registro por tipo de prueba (unitarias, integración, carga, etc.)
- Campos: total casos, aprobados, rechazados, tiempo promedio
- Cálculo automático de porcentajes de éxito
- Histórico de métricas por fecha
- Dashboard con métricas en tiempo real

**Prioridad:** Alta  
**Estado:** Implementado (Base)

---

## RF-014: Gestión de Resultados de Pruebas
**Descripción:** El sistema debe permitir registrar y clasificar resultados detallados de las pruebas ejecutadas.

**Criterios de Aceptación:**
- Registro de resultados por tipo de prueba
- Clasificación por severidad (Alta, Media, Baja)
- Descripción detallada de hallazgos
- Fecha y hora de ejecución
- Estados de resolución de errores

**Prioridad:** Alta  
**Estado:** Implementado (Base)

---

## RF-015: Dashboard de Métricas
**Descripción:** El sistema debe proporcionar un dashboard con visualización de métricas clave del proceso de QA.

**Criterios de Aceptación:**
- Visualización de estadísticas generales
- Contadores en tiempo real
- Porcentajes de éxito por tipo de prueba
- Gráficas y métricas visuales
- Actualización automática de datos

**Prioridad:** Alta  
**Estado:** Implementado (Base)

---

## RF-016: Logout de Usuarios
**Descripción:** Los usuarios autenticados deben poder cerrar sesión de forma segura.

**Criterios de Aceptación:**
- Cualquier usuario autenticado puede hacer logout
- El sistema debe limpiar la sesión completamente
- Redireccionar a página de login tras logout
- Invalidar tokens de autenticación
- Confirmación de logout exitoso

**Prioridad:** Media  
**Estado:** Implementado

---

## Resumen de Implementación

**Total de Requerimientos:** 16  
**Implementados Completamente:** 9  
**Implementados (Base):** 7  
**Pendientes:** 0  

**Cobertura:** 100% (Base funcional completa)

---

## Matriz de Trazabilidad

| Requerimiento | Módulo | API Endpoint | Frontend | Pruebas |
|---------------|---------|--------------|----------|---------|
| RF-001 | Users | POST /api/users | ✅ | ✅ |
| RF-002 | Users | POST /api/login | ✅ | ✅ |
| RF-003 | Users | GET /api/profile | ✅ | ✅ |
| RF-004 | Products | POST /api/products | ✅ | ✅ |
| RF-005 | Products | GET /api/products | ✅ | ✅ |
| RF-006 | Products | PUT /api/products/:id | ✅ | ✅ |
| RF-007 | Products | DELETE /api/products/:id | ✅ | ✅ |
| RF-008 | Search | GET /api/products?search= | ✅ | ✅ |
| RF-009 | Categories | GET /api/categories | ✅ | ✅ |
| RF-010 | QA | /api/requerimientos | ✅ | ✅ |
| RF-011 | QA | /api/plan-qa | ✅ | ✅ |
| RF-012 | QA | /api/casos-prueba | ✅ | ✅ |
| RF-013 | QA | /api/metricas | ✅ | ✅ |
| RF-014 | QA | /api/resultados | ✅ | ✅ |
| RF-015 | Dashboard | Frontend Dashboard | ✅ | ✅ |
| RF-016 | Users | POST /api/logout | ✅ | ✅ |

---

**Documento generado el:** 05 de Septiembre de 2025  
**Versión:** 1.0  
**Estado:** Final