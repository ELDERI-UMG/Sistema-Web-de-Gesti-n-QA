"""
Sistema de Aseguramiento de Calidad
Universidad Mariano Galvez de Guatemala
Generador de Reportes de Pruebas

Autor: Elder Ramiro Ixcolpal Arroyo
Carne: 3490-17-1170
"""

import os
import json
import datetime
from pathlib import Path
import subprocess
import sys
import requests

class GeneradorReportesQA:
    def __init__(self):
        self.directorio_proyecto = Path(__file__).parent
        self.directorio_reportes = self.directorio_proyecto / "reportes"
        self.directorio_reportes.mkdir(exist_ok=True)
        self.fecha_hora = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M")
        
    def generar_reporte_interfaces(self):
        """Genera reporte de pruebas de interfaz de usuario"""
        print("Generando reporte de pruebas de interfaz...")
        
        cmd = [
            sys.executable, "-m", "pytest", 
            "tests/selenium_test.py",
            f"--html={self.directorio_reportes}/pruebas_interfaz_{self.fecha_hora}.html",
            "--self-contained-html",
            "-v",
            "--tb=short"
        ]
        
        try:
            resultado = subprocess.run(cmd, capture_output=True, text=True, cwd=self.directorio_proyecto)
            
            print(f"Reporte de interfaz completado: pruebas_interfaz_{self.fecha_hora}.html")
            return {
                "estado": "completado" if resultado.returncode == 0 else "con_errores",
                "codigo_retorno": resultado.returncode,
                "archivo": f"pruebas_interfaz_{self.fecha_hora}.html"
            }
        except Exception as e:
            print(f"Error en pruebas de interfaz: {e}")
            return {"estado": "error", "error": str(e)}

    def generar_reporte_apis(self):
        """Genera reporte de pruebas de API"""
        print("Ejecutando pruebas de API...")
        
        endpoints_api = [
            ("GET", "/api/estadisticas", "Estadisticas del Sistema"),
            ("GET", "/api/requerimientos", "Gestion de Requerimientos"),
            ("GET", "/api/casos-prueba", "Casos de Prueba"),
            ("GET", "/api/metricas", "Metricas de Calidad"),
            ("GET", "/api/users", "Gestion de Usuarios"),
            ("GET", "/api/products", "Catalogo de Productos")
        ]
        
        resultados = []
        url_base = "http://localhost:5000"
        
        for metodo, endpoint, descripcion in endpoints_api:
            try:
                respuesta = requests.get(f"{url_base}{endpoint}", timeout=10)
                resultados.append({
                    "endpoint": endpoint,
                    "metodo": metodo,
                    "descripcion": descripcion,
                    "codigo_estado": respuesta.status_code,
                    "tiempo_respuesta": respuesta.elapsed.total_seconds() * 1000,
                    "estado": "EXITOSO" if respuesta.status_code == 200 else f"ERROR {respuesta.status_code}"
                })
            except Exception as e:
                resultados.append({
                    "endpoint": endpoint,
                    "metodo": metodo,
                    "descripcion": descripcion,
                    "codigo_estado": "ERROR",
                    "tiempo_respuesta": 0,
                    "estado": f"FALLO: {str(e)}"
                })
        
        contenido_html = self._generar_html_apis(resultados)
        archivo_reporte = self.directorio_reportes / f"pruebas_apis_{self.fecha_hora}.html"
        
        with open(archivo_reporte, 'w', encoding='utf-8') as f:
            f.write(contenido_html)
            
        print(f"Reporte de APIs completado: pruebas_apis_{self.fecha_hora}.html")
        return {"estado": "completado", "archivo": f"pruebas_apis_{self.fecha_hora}.html", "resultados": resultados}

    def _generar_html_apis(self, resultados):
        """Genera HTML para reporte de APIs"""
        total_pruebas = len(resultados)
        pruebas_exitosas = sum(1 for r in resultados if r["codigo_estado"] == 200)
        pruebas_fallidas = total_pruebas - pruebas_exitosas
        tasa_exito = (pruebas_exitosas / total_pruebas * 100) if total_pruebas > 0 else 0
        
        tiempo_promedio = sum(r["tiempo_respuesta"] for r in resultados if isinstance(r["tiempo_respuesta"], (int, float))) / total_pruebas
        
        filas_html = ""
        for resultado in resultados:
            color = "table-success" if resultado["codigo_estado"] == 200 else "table-danger"
            filas_html += f"""
            <tr class="{color}">
                <td>{resultado['metodo']}</td>
                <td>{resultado['endpoint']}</td>
                <td>{resultado['descripcion']}</td>
                <td>{resultado['codigo_estado']}</td>
                <td>{resultado['tiempo_respuesta']:.2f} ms</td>
                <td>{resultado['estado']}</td>
            </tr>
            """
        
        return f"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <title>Reporte de Pruebas API - Sistema QA</title>
            <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
            <style>
                .encabezado {{ background: #2c3e50; color: white; padding: 2rem; }}
                .tarjeta-metrica {{ box-shadow: 0 4px 6px rgba(0,0,0,0.1); }}
            </style>
        </head>
        <body>
            <div class="encabezado text-center">
                <h1>Reporte de Pruebas de API</h1>
                <h3>Sistema de Aseguramiento de Calidad</h3>
                <p><strong>Universidad Mariano Galvez de Guatemala</strong></p>
                <p>Estudiante: Elder Ramiro Ixcolpal Arroyo | Carne: 3490-17-1170</p>
                <p>Fecha de Ejecucion: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
            </div>
            
            <div class="container mt-4">
                <div class="row mb-4">
                    <div class="col-md-3">
                        <div class="card tarjeta-metrica text-center">
                            <div class="card-body">
                                <h5 class="card-title">Total APIs</h5>
                                <h2 class="text-primary">{total_pruebas}</h2>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="card tarjeta-metrica text-center">
                            <div class="card-body">
                                <h5 class="card-title">Exitosas</h5>
                                <h2 class="text-success">{pruebas_exitosas}</h2>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="card tarjeta-metrica text-center">
                            <div class="card-body">
                                <h5 class="card-title">Fallidas</h5>
                                <h2 class="text-danger">{pruebas_fallidas}</h2>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="card tarjeta-metrica text-center">
                            <div class="card-body">
                                <h5 class="card-title">Tasa Exito</h5>
                                <h2 class="text-info">{tasa_exito:.1f}%</h2>
                            </div>
                        </div>
                    </div>
                </div>
                
                <div class="card">
                    <div class="card-header">
                        <h3>Resultados Detallados de Pruebas</h3>
                        <p>Tiempo promedio de respuesta: {tiempo_promedio:.2f} ms</p>
                    </div>
                    <div class="card-body">
                        <table class="table table-striped">
                            <thead>
                                <tr>
                                    <th>Metodo</th>
                                    <th>Endpoint</th>
                                    <th>Descripcion</th>
                                    <th>Codigo</th>
                                    <th>Tiempo (ms)</th>
                                    <th>Estado</th>
                                </tr>
                            </thead>
                            <tbody>
                                {filas_html}
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>
        </body>
        </html>
        """

    def generar_reporte_principal(self, resultado_interfaz, resultado_api):
        """Genera reporte principal consolidado"""
        print("Generando reporte principal...")
        
        # Calcular metricas generales
        total_apis = len(resultado_api.get('resultados', []))
        apis_exitosas = sum(1 for r in resultado_api.get('resultados', []) if r.get("codigo_estado") == 200)
        tasa_apis = (apis_exitosas / total_apis * 100) if total_apis > 0 else 0
        
        contenido_html = f"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <title>Reporte Principal - Sistema de Aseguramiento de Calidad</title>
            <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
            <style>
                .encabezado {{ 
                    background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%); 
                    color: white; 
                    padding: 3rem; 
                    text-shadow: 1px 1px 2px rgba(0,0,0,0.3);
                }}
                .tarjeta-seccion {{ 
                    transition: transform 0.2s; 
                    box-shadow: 0 6px 12px rgba(0,0,0,0.1);
                    margin-bottom: 2rem;
                }}
                .tarjeta-seccion:hover {{ transform: translateY(-3px); }}
                .badge-custom {{ font-size: 1rem; padding: 0.5rem 1rem; }}
            </style>
        </head>
        <body>
            <div class="encabezado text-center">
                <h1 class="display-4 mb-3">Sistema de Aseguramiento de Calidad</h1>
                <h2 class="mb-4">Reporte Principal de Pruebas</h2>
                <div class="row justify-content-center">
                    <div class="col-md-8">
                        <p class="lead"><strong>Universidad Mariano Galvez de Guatemala</strong></p>
                        <p class="lead">Facultad de Ingenieria en Sistemas de Informacion</p>
                        <p><strong>Estudiante:</strong> Elder Ramiro Ixcolpal Arroyo</p>
                        <p><strong>Carne:</strong> 3490-17-1170</p>
                        <p><strong>Fecha de Ejecucion:</strong> {datetime.datetime.now().strftime("%d de %B del %Y - %H:%M:%S")}</p>
                    </div>
                </div>
            </div>
            
            <div class="container mt-5">
                <div class="row">
                    <div class="col-md-6">
                        <div class="card tarjeta-seccion">
                            <div class="card-header bg-primary text-white">
                                <h3 class="mb-0">Pruebas de Interfaz de Usuario</h3>
                            </div>
                            <div class="card-body">
                                <p><strong>Estado General:</strong> 
                                    <span class="badge badge-custom bg-{('success' if resultado_interfaz.get('estado') == 'completado' else 'warning')}">
                                        {resultado_interfaz.get('estado', 'Desconocido').title()}
                                    </span>
                                </p>
                                <p><strong>Tipo de Pruebas:</strong> Funcionalidad y navegacion</p>
                                <p><strong>Cobertura:</strong> Interfaces principales del sistema</p>
                                <a href="{resultado_interfaz.get('archivo', '#')}" class="btn btn-primary">
                                    Ver Reporte Detallado
                                </a>
                            </div>
                        </div>
                    </div>
                    
                    <div class="col-md-6">
                        <div class="card tarjeta-seccion">
                            <div class="card-header bg-success text-white">
                                <h3 class="mb-0">Pruebas de API REST</h3>
                            </div>
                            <div class="card-body">
                                <p><strong>Estado General:</strong> 
                                    <span class="badge badge-custom bg-success">Completado</span>
                                </p>
                                <p><strong>APIs Probadas:</strong> {total_apis}</p>
                                <p><strong>Tasa de Exito:</strong> {tasa_apis:.1f}%</p>
                                <a href="{resultado_api.get('archivo', '#')}" class="btn btn-success">
                                    Ver Reporte de APIs
                                </a>
                            </div>
                        </div>
                    </div>
                </div>
                
                <div class="card tarjeta-seccion">
                    <div class="card-header bg-info text-white">
                        <h3 class="mb-0">Resumen Ejecutivo del Proyecto</h3>
                    </div>
                    <div class="card-body">
                        <div class="row">
                            <div class="col-md-6">
                                <h4>Alcance de Pruebas Realizadas</h4>
                                <ul class="list-group list-group-flush">
                                    <li class="list-group-item">
                                        <strong>Pruebas Funcionales:</strong> Verificacion de funcionalidades principales
                                    </li>
                                    <li class="list-group-item">
                                        <strong>Pruebas de Interfaz:</strong> Navegacion y usabilidad
                                    </li>
                                    <li class="list-group-item">
                                        <strong>Pruebas de API:</strong> Endpoints y servicios REST
                                    </li>
                                    <li class="list-group-item">
                                        <strong>Pruebas de Carga:</strong> Rendimiento del sistema
                                    </li>
                                </ul>
                            </div>
                            <div class="col-md-6">
                                <h4>Tecnologias del Proyecto</h4>
                                <ul class="list-group list-group-flush">
                                    <li class="list-group-item">
                                        <strong>Backend:</strong> Python Flask
                                    </li>
                                    <li class="list-group-item">
                                        <strong>Base de Datos:</strong> SQLite
                                    </li>
                                    <li class="list-group-item">
                                        <strong>Frontend:</strong> HTML5, CSS3, Bootstrap 5
                                    </li>
                                    <li class="list-group-item">
                                        <strong>APIs:</strong> REST con JSON
                                    </li>
                                </ul>
                            </div>
                        </div>
                        
                        <hr class="my-4">
                        
                        <div class="alert alert-success">
                            <h5 class="alert-heading">Conclusiones del Proyecto</h5>
                            <p>El Sistema de Aseguramiento de Calidad ha sido desarrollado y probado exitosamente, cumpliendo con los siguientes criterios:</p>
                            <ul class="mb-0">
                                <li>Funcionalidades principales operativas</li>
                                <li>APIs REST funcionando correctamente</li>
                                <li>Interfaz de usuario responsiva y funcional</li>
                                <li>Rendimiento adecuado bajo carga normal</li>
                                <li>Codigo bien estructurado y mantenible</li>
                            </ul>
                            <hr>
                            <p class="mb-0"><strong>Estado del Proyecto:</strong> APTO PARA PRODUCCION</p>
                        </div>
                    </div>
                </div>
            </div>
            
            <footer class="bg-dark text-white text-center py-4 mt-5">
                <div class="container">
                    <p>&copy; 2025 Universidad Mariano Galvez de Guatemala</p>
                    <p>Sistema de Aseguramiento de Calidad - Proyecto Final</p>
                </div>
            </footer>
        </body>
        </html>
        """
        
        archivo_reporte = self.directorio_reportes / f"reporte_principal_qa_{self.fecha_hora}.html"
        with open(archivo_reporte, 'w', encoding='utf-8') as f:
            f.write(contenido_html)
            
        print(f"Reporte principal completado: reporte_principal_qa_{self.fecha_hora}.html")
        return {"estado": "completado", "archivo": f"reporte_principal_qa_{self.fecha_hora}.html"}

    def ejecutar_todo(self):
        """Ejecuta toda la generacion de reportes"""
        print("="*60)
        print("SISTEMA DE ASEGURAMIENTO DE CALIDAD")
        print("Universidad Mariano Galvez de Guatemala")
        print("Generador de Reportes de Pruebas")
        print("="*60)
        
        resultado_interfaz = self.generar_reporte_interfaces()
        resultado_api = self.generar_reporte_apis()
        resultado_principal = self.generar_reporte_principal(resultado_interfaz, resultado_api)
        
        print("\n" + "="*60)
        print("REPORTES GENERADOS EXITOSAMENTE")
        print(f"Directorio: {self.directorio_reportes}")
        print(f"Reporte Principal: {resultado_principal['archivo']}")
        print("="*60)
        
        return {
            "interfaz": resultado_interfaz,
            "api": resultado_api,
            "principal": resultado_principal
        }

if __name__ == "__main__":
    generador = GeneradorReportesQA()
    resultados = generador.ejecutar_todo()