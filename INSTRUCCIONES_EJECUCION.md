# INSTRUCCIONES DE EJECUCIÓN - Sistema QA

**Universidad Mariano Gálvez de Guatemala**  
**Estudiante:** Elder Ramiro Ixcolpal Arroyo  
**Carné:** 3490-17-1170

## PASOS PARA EJECUTAR EL SISTEMA

### 1. EXTRAER EL PROYECTO
```bash
unzip proyecto_qa_elder_ixcolpal.zip
cd proyecto_qa_elder_ixcolpal/sistema_qa
```

### 2. CREAR ENTORNO VIRTUAL
```bash
python3 -m venv venv
```

### 3. ACTIVAR ENTORNO VIRTUAL

**En Linux/macOS:**
```bash
source venv/bin/activate
```

**En Windows:**
```bash
venv\Scripts\activate
```

### 4. INSTALAR DEPENDENCIAS
```bash
pip install -r requirements.txt
```

### 5. EJECUTAR LA APLICACIÓN
```bash
python src/main.py
```

### 6. ACCEDER AL SISTEMA
Abrir navegador web y ir a: **http://localhost:5000**

## EJECUTAR PRUEBAS

### Pruebas Unitarias
```bash
python -m pytest tests/test_qa_system.py -v
```

### Pruebas Selenium (requiere Chrome)
```bash
python tests/selenium_test.py
```

## CONTENIDO DEL PROYECTO

- **sistema_qa/**: Código fuente completo
- **caratula.pdf**: Carátula universitaria
- **manual_usuario.pdf**: Manual completo (50+ páginas)
- **README.md**: Documentación del proyecto

## REQUISITOS MÍNIMOS

- Python 3.8+
- 4 GB RAM
- Navegador web moderno
- 10 GB espacio en disco

## SOPORTE

Consultar el manual_usuario.pdf para documentación completa y solución de problemas.

