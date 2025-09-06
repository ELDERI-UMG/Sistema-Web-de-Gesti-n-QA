from src.models.user import db
from datetime import datetime

class Requerimiento(db.Model):
    __tablename__ = 'requerimientos'
    
    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(20), unique=True, nullable=False)
    descripcion = db.Column(db.Text, nullable=False)
    criterios_aceptacion = db.Column(db.Text, nullable=False)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relación con casos de prueba
    casos_prueba = db.relationship('CasoPrueba', backref='requerimiento', lazy=True)

class CasoPrueba(db.Model):
    __tablename__ = 'casos_prueba'
    
    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(20), unique=True, nullable=False)
    requerimiento_id = db.Column(db.Integer, db.ForeignKey('requerimientos.id'), nullable=False)
    pasos = db.Column(db.Text, nullable=False)
    datos_entrada = db.Column(db.Text, nullable=True)
    resultado_esperado = db.Column(db.Text, nullable=False)
    resultado_obtenido = db.Column(db.Text, nullable=True)
    estado = db.Column(db.String(20), default='Pendiente')  # Pendiente, Aprobado, Rechazado
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_ejecucion = db.Column(db.DateTime, nullable=True)

class PlanQA(db.Model):
    __tablename__ = 'plan_qa'
    
    id = db.Column(db.Integer, primary_key=True)
    alcance = db.Column(db.Text, nullable=False)
    tipos_pruebas = db.Column(db.Text, nullable=False)
    estrategia = db.Column(db.Text, nullable=False)
    cronograma = db.Column(db.Text, nullable=False)
    roles = db.Column(db.Text, nullable=False)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)

class Metrica(db.Model):
    __tablename__ = 'metricas'
    
    id = db.Column(db.Integer, primary_key=True)
    tipo_prueba = db.Column(db.String(50), nullable=False)
    total_casos = db.Column(db.Integer, nullable=False)
    casos_aprobados = db.Column(db.Integer, nullable=False)
    casos_rechazados = db.Column(db.Integer, nullable=False)
    porcentaje_exito = db.Column(db.Float, nullable=False)
    tiempo_promedio = db.Column(db.Float, nullable=True)
    observaciones = db.Column(db.Text, nullable=True)
    fecha_registro = db.Column(db.DateTime, default=datetime.utcnow)

class ResultadoPrueba(db.Model):
    __tablename__ = 'resultados_pruebas'
    
    id = db.Column(db.Integer, primary_key=True)
    tipo_prueba = db.Column(db.String(50), nullable=False)  # Unitaria, Integración, Carga, Estrés, Selenium
    descripcion = db.Column(db.Text, nullable=False)
    resultado = db.Column(db.Text, nullable=False)
    severidad = db.Column(db.String(20), nullable=True)  # Alta, Media, Baja
    fecha_ejecucion = db.Column(db.DateTime, default=datetime.utcnow)
    archivo_evidencia = db.Column(db.String(255), nullable=True)

