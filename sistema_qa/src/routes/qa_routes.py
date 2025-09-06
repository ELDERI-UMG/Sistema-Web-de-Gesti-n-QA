from flask import Blueprint, request, jsonify
from src.models.qa_models import Requerimiento, CasoPrueba, PlanQA, Metrica, ResultadoPrueba
from src.models.user import db
from datetime import datetime

qa_bp = Blueprint('qa', __name__)

# Rutas para Requerimientos
@qa_bp.route('/requerimientos', methods=['GET'])
def get_requerimientos():
    requerimientos = Requerimiento.query.all()
    return jsonify([{
        'id': r.id,
        'codigo': r.codigo,
        'descripcion': r.descripcion,
        'criterios_aceptacion': r.criterios_aceptacion,
        'fecha_creacion': r.fecha_creacion.isoformat()
    } for r in requerimientos])

@qa_bp.route('/requerimientos', methods=['POST'])
def create_requerimiento():
    data = request.get_json()
    requerimiento = Requerimiento(
        codigo=data['codigo'],
        descripcion=data['descripcion'],
        criterios_aceptacion=data['criterios_aceptacion']
    )
    db.session.add(requerimiento)
    db.session.commit()
    return jsonify({'message': 'Requerimiento creado exitosamente', 'id': requerimiento.id}), 201

# Rutas para Casos de Prueba
@qa_bp.route('/casos-prueba', methods=['GET'])
def get_casos_prueba():
    casos = CasoPrueba.query.all()
    return jsonify([{
        'id': c.id,
        'codigo': c.codigo,
        'requerimiento_id': c.requerimiento_id,
        'pasos': c.pasos,
        'datos_entrada': c.datos_entrada,
        'resultado_esperado': c.resultado_esperado,
        'resultado_obtenido': c.resultado_obtenido,
        'estado': c.estado,
        'fecha_creacion': c.fecha_creacion.isoformat(),
        'fecha_ejecucion': c.fecha_ejecucion.isoformat() if c.fecha_ejecucion else None
    } for c in casos])

@qa_bp.route('/casos-prueba', methods=['POST'])
def create_caso_prueba():
    data = request.get_json()
    caso = CasoPrueba(
        codigo=data['codigo'],
        requerimiento_id=data['requerimiento_id'],
        pasos=data['pasos'],
        datos_entrada=data.get('datos_entrada', ''),
        resultado_esperado=data['resultado_esperado']
    )
    db.session.add(caso)
    db.session.commit()
    return jsonify({'message': 'Caso de prueba creado exitosamente', 'id': caso.id}), 201

@qa_bp.route('/casos-prueba/<int:caso_id>/ejecutar', methods=['PUT'])
def ejecutar_caso_prueba(caso_id):
    data = request.get_json()
    caso = CasoPrueba.query.get_or_404(caso_id)
    caso.resultado_obtenido = data['resultado_obtenido']
    caso.estado = data['estado']
    caso.fecha_ejecucion = datetime.utcnow()
    db.session.commit()
    return jsonify({'message': 'Caso de prueba ejecutado exitosamente'})

# Rutas para Plan de QA
@qa_bp.route('/plan-qa', methods=['GET'])
def get_plan_qa():
    plan = PlanQA.query.first()
    if plan:
        return jsonify({
            'id': plan.id,
            'alcance': plan.alcance,
            'tipos_pruebas': plan.tipos_pruebas,
            'estrategia': plan.estrategia,
            'cronograma': plan.cronograma,
            'roles': plan.roles,
            'fecha_creacion': plan.fecha_creacion.isoformat()
        })
    return jsonify({'message': 'No hay plan de QA definido'}), 404

@qa_bp.route('/plan-qa', methods=['POST'])
def create_plan_qa():
    data = request.get_json()
    # Eliminar plan anterior si existe
    PlanQA.query.delete()
    
    plan = PlanQA(
        alcance=data['alcance'],
        tipos_pruebas=data['tipos_pruebas'],
        estrategia=data['estrategia'],
        cronograma=data['cronograma'],
        roles=data['roles']
    )
    db.session.add(plan)
    db.session.commit()
    return jsonify({'message': 'Plan de QA creado exitosamente', 'id': plan.id}), 201

# Rutas para Métricas
@qa_bp.route('/metricas', methods=['GET'])
def get_metricas():
    metricas = Metrica.query.all()
    return jsonify([{
        'id': m.id,
        'tipo_prueba': m.tipo_prueba,
        'total_casos': m.total_casos,
        'casos_aprobados': m.casos_aprobados,
        'casos_rechazados': m.casos_rechazados,
        'porcentaje_exito': m.porcentaje_exito,
        'tiempo_promedio': m.tiempo_promedio,
        'observaciones': m.observaciones,
        'fecha_registro': m.fecha_registro.isoformat()
    } for m in metricas])

@qa_bp.route('/metricas', methods=['POST'])
def create_metrica():
    data = request.get_json()
    metrica = Metrica(
        tipo_prueba=data['tipo_prueba'],
        total_casos=data['total_casos'],
        casos_aprobados=data['casos_aprobados'],
        casos_rechazados=data['casos_rechazados'],
        porcentaje_exito=data['porcentaje_exito'],
        tiempo_promedio=data.get('tiempo_promedio'),
        observaciones=data.get('observaciones', '')
    )
    db.session.add(metrica)
    db.session.commit()
    return jsonify({'message': 'Métrica registrada exitosamente', 'id': metrica.id}), 201

# Rutas para Resultados de Pruebas
@qa_bp.route('/resultados-pruebas', methods=['GET'])
def get_resultados_pruebas():
    resultados = ResultadoPrueba.query.all()
    return jsonify([{
        'id': r.id,
        'tipo_prueba': r.tipo_prueba,
        'descripcion': r.descripcion,
        'resultado': r.resultado,
        'severidad': r.severidad,
        'fecha_ejecucion': r.fecha_ejecucion.isoformat(),
        'archivo_evidencia': r.archivo_evidencia
    } for r in resultados])

@qa_bp.route('/resultados-pruebas', methods=['POST'])
def create_resultado_prueba():
    data = request.get_json()
    resultado = ResultadoPrueba(
        tipo_prueba=data['tipo_prueba'],
        descripcion=data['descripcion'],
        resultado=data['resultado'],
        severidad=data.get('severidad'),
        archivo_evidencia=data.get('archivo_evidencia')
    )
    db.session.add(resultado)
    db.session.commit()
    return jsonify({'message': 'Resultado de prueba registrado exitosamente', 'id': resultado.id}), 201

# Ruta para estadísticas generales
@qa_bp.route('/estadisticas', methods=['GET'])
def get_estadisticas():
    total_requerimientos = Requerimiento.query.count()
    total_casos = CasoPrueba.query.count()
    casos_aprobados = CasoPrueba.query.filter_by(estado='Aprobado').count()
    casos_rechazados = CasoPrueba.query.filter_by(estado='Rechazado').count()
    casos_pendientes = CasoPrueba.query.filter_by(estado='Pendiente').count()
    
    porcentaje_aprobados = (casos_aprobados / total_casos * 100) if total_casos > 0 else 0
    
    return jsonify({
        'total_requerimientos': total_requerimientos,
        'total_casos': total_casos,
        'casos_aprobados': casos_aprobados,
        'casos_rechazados': casos_rechazados,
        'casos_pendientes': casos_pendientes,
        'porcentaje_aprobados': round(porcentaje_aprobados, 2)
    })

