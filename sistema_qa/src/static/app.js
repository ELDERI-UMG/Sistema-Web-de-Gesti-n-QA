// Variables globales
let requerimientos = [];
let casosPrueba = [];
let metricas = [];
let resultados = [];
let productos = [];
let usuarios = [];
let currentUser = null;

// Inicialización
document.addEventListener('DOMContentLoaded', function() {
    loadDashboard();
    loadRequerimientos();
    loadCasosPrueba();
    loadMetricas();
    loadResultados();
    loadPlanQA();
    loadProductos();
    loadUsuarios();
    loadCategorias();
    
    // Event listeners
    document.getElementById('search-productos')?.addEventListener('input', filterProductos);
    document.getElementById('filter-categoria')?.addEventListener('change', filterProductos);
});

// Navegación
function showSection(sectionName) {
    // Ocultar todas las secciones
    const sections = document.querySelectorAll('.content-section');
    sections.forEach(section => section.style.display = 'none');
    
    // Mostrar la sección seleccionada
    const targetSection = document.getElementById(sectionName);
    if (targetSection) {
        targetSection.style.display = 'block';
    }
    
    // Actualizar navegación activa
    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => link.classList.remove('active'));
    
    // Buscar y activar el enlace correspondiente
    const activeLink = document.querySelector(`a[onclick="showSection('${sectionName}')"]`);
    if (activeLink) {
        activeLink.classList.add('active');
    }
}

// Dashboard
async function loadDashboard() {
    try {
        const response = await fetch('/api/estadisticas');
        const stats = await response.json();
        
        document.getElementById('total-requerimientos').textContent = stats.total_requerimientos;
        document.getElementById('total-casos').textContent = stats.total_casos;
        document.getElementById('casos-aprobados').textContent = stats.casos_aprobados;
        document.getElementById('porcentaje-exito').textContent = stats.porcentaje_aprobados + '%';
    } catch (error) {
        console.error('Error cargando estadísticas:', error);
    }
}

// Requerimientos
async function loadRequerimientos() {
    try {
        const response = await fetch('/api/requerimientos');
        requerimientos = await response.json();
        renderRequerimientos();
    } catch (error) {
        console.error('Error cargando requerimientos:', error);
    }
}

function renderRequerimientos() {
    const tbody = document.getElementById('requerimientos-table');
    tbody.innerHTML = '';
    
    requerimientos.forEach(req => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${req.codigo}</td>
            <td>${req.descripcion}</td>
            <td>${req.criterios_aceptacion}</td>
            <td>${new Date(req.fecha_creacion).toLocaleDateString()}</td>
        `;
        tbody.appendChild(row);
    });
}

function showRequerimientoForm() {
    const modal = new bootstrap.Modal(document.getElementById('requerimientoModal'));
    modal.show();
}

async function saveRequerimiento() {
    const codigo = document.getElementById('req-codigo').value;
    const descripcion = document.getElementById('req-descripcion').value;
    const criterios = document.getElementById('req-criterios').value;
    
    if (!codigo || !descripcion || !criterios) {
        alert('Todos los campos son obligatorios');
        return;
    }
    
    try {
        const response = await fetch('/api/requerimientos', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                codigo: codigo,
                descripcion: descripcion,
                criterios_aceptacion: criterios
            })
        });
        
        if (response.ok) {
            const modal = bootstrap.Modal.getInstance(document.getElementById('requerimientoModal'));
            modal.hide();
            document.getElementById('requerimientoForm').reset();
            loadRequerimientos();
            loadDashboard();
            alert('Requerimiento guardado exitosamente');
        } else {
            alert('Error al guardar el requerimiento');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error al guardar el requerimiento');
    }
}

// Plan QA
async function loadPlanQA() {
    try {
        const response = await fetch('/api/plan-qa');
        if (response.ok) {
            const plan = await response.json();
            renderPlanQA(plan);
        } else {
            document.getElementById('plan-qa-content').innerHTML = '<p class="text-muted">No hay plan de QA definido</p>';
        }
    } catch (error) {
        console.error('Error cargando plan QA:', error);
    }
}

function renderPlanQA(plan) {
    const content = document.getElementById('plan-qa-content');
    content.innerHTML = `
        <div class="row">
            <div class="col-md-6">
                <h6>Alcance:</h6>
                <p>${plan.alcance}</p>
                <h6>Tipos de Pruebas:</h6>
                <p>${plan.tipos_pruebas}</p>
            </div>
            <div class="col-md-6">
                <h6>Estrategia:</h6>
                <p>${plan.estrategia}</p>
                <h6>Cronograma:</h6>
                <p>${plan.cronograma}</p>
                <h6>Roles:</h6>
                <p>${plan.roles}</p>
            </div>
        </div>
    `;
}

function showPlanQAForm() {
    const alcance = prompt('Ingrese el alcance de las pruebas:');
    const tipos = prompt('Ingrese los tipos de pruebas a ejecutar:');
    const estrategia = prompt('Ingrese la estrategia de pruebas:');
    const cronograma = prompt('Ingrese el cronograma tentativo:');
    const roles = prompt('Ingrese los roles y responsabilidades:');
    
    if (alcance && tipos && estrategia && cronograma && roles) {
        savePlanQA({
            alcance: alcance,
            tipos_pruebas: tipos,
            estrategia: estrategia,
            cronograma: cronograma,
            roles: roles
        });
    }
}

async function savePlanQA(planData) {
    try {
        const response = await fetch('/api/plan-qa', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(planData)
        });
        
        if (response.ok) {
            loadPlanQA();
            alert('Plan de QA guardado exitosamente');
        } else {
            alert('Error al guardar el plan de QA');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error al guardar el plan de QA');
    }
}

// Casos de Prueba
async function loadCasosPrueba() {
    try {
        const response = await fetch('/api/casos-prueba');
        casosPrueba = await response.json();
        renderCasosPrueba();
    } catch (error) {
        console.error('Error cargando casos de prueba:', error);
    }
}

function renderCasosPrueba() {
    const tbody = document.getElementById('casos-prueba-table');
    tbody.innerHTML = '';
    
    casosPrueba.forEach(caso => {
        const req = requerimientos.find(r => r.id === caso.requerimiento_id);
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${caso.codigo}</td>
            <td>${req ? req.codigo : 'N/A'}</td>
            <td><span class="status-${caso.estado.toLowerCase()}">${caso.estado}</span></td>
            <td>${caso.fecha_ejecucion ? new Date(caso.fecha_ejecucion).toLocaleDateString() : 'No ejecutado'}</td>
            <td>
                <button class="btn btn-sm btn-primary" onclick="ejecutarCaso(${caso.id})">Ejecutar</button>
            </td>
        `;
        tbody.appendChild(row);
    });
}

function showCasoPruebaForm() {
    if (requerimientos.length === 0) {
        alert('Primero debe crear al menos un requerimiento');
        return;
    }
    
    const codigo = prompt('Ingrese el código del caso de prueba:');
    const reqOptions = requerimientos.map(r => `${r.id}: ${r.codigo}`).join('\n');
    const reqId = prompt(`Seleccione el ID del requerimiento:\n${reqOptions}`);
    const pasos = prompt('Ingrese los pasos a seguir:');
    const datos = prompt('Ingrese los datos de entrada (opcional):');
    const esperado = prompt('Ingrese el resultado esperado:');
    
    if (codigo && reqId && pasos && esperado) {
        saveCasoPrueba({
            codigo: codigo,
            requerimiento_id: parseInt(reqId),
            pasos: pasos,
            datos_entrada: datos || '',
            resultado_esperado: esperado
        });
    }
}

async function saveCasoPrueba(casoData) {
    try {
        const response = await fetch('/api/casos-prueba', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(casoData)
        });
        
        if (response.ok) {
            loadCasosPrueba();
            loadDashboard();
            alert('Caso de prueba guardado exitosamente');
        } else {
            alert('Error al guardar el caso de prueba');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error al guardar el caso de prueba');
    }
}

async function ejecutarCaso(casoId) {
    const resultado = prompt('Ingrese el resultado obtenido:');
    const estado = confirm('¿El caso de prueba fue exitoso?') ? 'Aprobado' : 'Rechazado';
    
    if (resultado) {
        try {
            const response = await fetch(`/api/casos-prueba/${casoId}/ejecutar`, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    resultado_obtenido: resultado,
                    estado: estado
                })
            });
            
            if (response.ok) {
                loadCasosPrueba();
                loadDashboard();
                alert('Caso de prueba ejecutado exitosamente');
            } else {
                alert('Error al ejecutar el caso de prueba');
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Error al ejecutar el caso de prueba');
        }
    }
}

// Métricas
async function loadMetricas() {
    try {
        const response = await fetch('/api/metricas');
        metricas = await response.json();
        renderMetricas();
    } catch (error) {
        console.error('Error cargando métricas:', error);
    }
}

function renderMetricas() {
    const tbody = document.getElementById('metricas-table');
    tbody.innerHTML = '';
    
    metricas.forEach(metrica => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${metrica.tipo_prueba}</td>
            <td>${metrica.total_casos}</td>
            <td>${metrica.casos_aprobados}</td>
            <td>${metrica.casos_rechazados}</td>
            <td>${metrica.porcentaje_exito}%</td>
            <td>${metrica.tiempo_promedio ? metrica.tiempo_promedio + 's' : 'N/A'}</td>
        `;
        tbody.appendChild(row);
    });
}

function showMetricaForm() {
    const tipo = prompt('Ingrese el tipo de prueba (Unitarias, Integración, Carga, Estrés, Selenium):');
    const total = prompt('Ingrese el total de casos:');
    const aprobados = prompt('Ingrese los casos aprobados:');
    const rechazados = prompt('Ingrese los casos rechazados:');
    const tiempo = prompt('Ingrese el tiempo promedio (opcional):');
    
    if (tipo && total && aprobados && rechazados) {
        const totalNum = parseInt(total);
        const aprobadosNum = parseInt(aprobados);
        const rechazadosNum = parseInt(rechazados);
        const porcentaje = (aprobadosNum / totalNum * 100).toFixed(2);
        
        saveMetrica({
            tipo_prueba: tipo,
            total_casos: totalNum,
            casos_aprobados: aprobadosNum,
            casos_rechazados: rechazadosNum,
            porcentaje_exito: parseFloat(porcentaje),
            tiempo_promedio: tiempo ? parseFloat(tiempo) : null
        });
    }
}

async function saveMetrica(metricaData) {
    try {
        const response = await fetch('/api/metricas', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(metricaData)
        });
        
        if (response.ok) {
            loadMetricas();
            alert('Métrica guardada exitosamente');
        } else {
            alert('Error al guardar la métrica');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error al guardar la métrica');
    }
}

// Resultados
async function loadResultados() {
    try {
        const response = await fetch('/api/resultados-pruebas');
        resultados = await response.json();
        renderResultados();
    } catch (error) {
        console.error('Error cargando resultados:', error);
    }
}

function renderResultados() {
    const tbody = document.getElementById('resultados-table');
    tbody.innerHTML = '';
    
    resultados.forEach(resultado => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${resultado.tipo_prueba}</td>
            <td>${resultado.descripcion}</td>
            <td>${resultado.resultado}</td>
            <td>${resultado.severidad || 'N/A'}</td>
            <td>${new Date(resultado.fecha_ejecucion).toLocaleDateString()}</td>
        `;
        tbody.appendChild(row);
    });
}

function showResultadoForm() {
    const tipo = prompt('Ingrese el tipo de prueba:');
    const descripcion = prompt('Ingrese la descripción:');
    const resultado = prompt('Ingrese el resultado:');
    const severidad = prompt('Ingrese la severidad (Alta, Media, Baja):');
    
    if (tipo && descripcion && resultado) {
        saveResultado({
            tipo_prueba: tipo,
            descripcion: descripcion,
            resultado: resultado,
            severidad: severidad
        });
    }
}

async function saveResultado(resultadoData) {
    try {
        const response = await fetch('/api/resultados-pruebas', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(resultadoData)
        });
        
        if (response.ok) {
            loadResultados();
            alert('Resultado guardado exitosamente');
        } else {
            alert('Error al guardar el resultado');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error al guardar el resultado');
    }
}

// Productos
async function loadProductos() {
    try {
        const response = await fetch('/api/products');
        if (response.ok) {
            productos = await response.json();
            renderProductos();
        }
    } catch (error) {
        console.error('Error cargando productos:', error);
    }
}

function renderProductos() {
    const tbody = document.getElementById('productos-table');
    if (!tbody) return;
    
    tbody.innerHTML = '';
    
    productos.forEach(producto => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${producto.name}</td>
            <td>${producto.category}</td>
            <td>$${producto.price}</td>
            <td>${producto.stock}</td>
            <td><span class="badge ${producto.is_active ? 'bg-success' : 'bg-danger'}">${producto.is_active ? 'Activo' : 'Inactivo'}</span></td>
            <td>
                <button class="btn btn-sm btn-primary" onclick="editProduct(${producto.id})">Editar</button>
                <button class="btn btn-sm btn-danger" onclick="deleteProduct(${producto.id})">Eliminar</button>
            </td>
        `;
        tbody.appendChild(row);
    });
}

async function loadCategorias() {
    try {
        const response = await fetch('/api/categories');
        if (response.ok) {
            const categorias = await response.json();
            const select = document.getElementById('filter-categoria');
            if (select) {
                select.innerHTML = '<option value="">Todas las categorías</option>';
                categorias.forEach(cat => {
                    select.innerHTML += `<option value="${cat}">${cat}</option>`;
                });
            }
        }
    } catch (error) {
        console.error('Error cargando categorías:', error);
    }
}

function filterProductos() {
    const searchTerm = document.getElementById('search-productos')?.value.toLowerCase() || '';
    const categoria = document.getElementById('filter-categoria')?.value || '';
    
    let url = '/api/products?';
    if (searchTerm) url += `search=${encodeURIComponent(searchTerm)}&`;
    if (categoria) url += `category=${encodeURIComponent(categoria)}&`;
    
    fetch(url)
        .then(response => response.json())
        .then(data => {
            productos = data;
            renderProductos();
        })
        .catch(error => console.error('Error filtrando productos:', error));
}

function showProductoForm() {
    const name = prompt('Nombre del producto:');
    const description = prompt('Descripción:');
    const price = prompt('Precio:');
    const category = prompt('Categoría:');
    const stock = prompt('Stock inicial:');
    
    if (name && price && category) {
        saveProducto({
            name,
            description: description || '',
            price: parseFloat(price),
            category,
            stock: parseInt(stock) || 0
        });
    }
}

async function saveProducto(productoData) {
    try {
        const response = await fetch('/api/products', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(productoData)
        });
        
        if (response.ok) {
            loadProductos();
            loadCategorias();
            alert('Producto guardado exitosamente');
        } else {
            const error = await response.json();
            alert('Error: ' + (error.error || 'Error al guardar el producto'));
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error al guardar el producto');
    }
}

async function editProduct(productId) {
    const producto = productos.find(p => p.id === productId);
    if (!producto) return;
    
    const name = prompt('Nombre:', producto.name);
    const description = prompt('Descripción:', producto.description);
    const price = prompt('Precio:', producto.price);
    const category = prompt('Categoría:', producto.category);
    const stock = prompt('Stock:', producto.stock);
    
    if (name && price && category) {
        try {
            const response = await fetch(`/api/products/${productId}`, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    name,
                    description: description || '',
                    price: parseFloat(price),
                    category,
                    stock: parseInt(stock) || 0
                })
            });
            
            if (response.ok) {
                loadProductos();
                alert('Producto actualizado exitosamente');
            } else {
                alert('Error al actualizar el producto');
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Error al actualizar el producto');
        }
    }
}

async function deleteProduct(productId) {
    if (confirm('¿Está seguro de eliminar este producto?')) {
        try {
            const response = await fetch(`/api/products/${productId}`, {
                method: 'DELETE'
            });
            
            if (response.ok) {
                loadProductos();
                alert('Producto eliminado exitosamente');
            } else {
                alert('Error al eliminar el producto');
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Error al eliminar el producto');
        }
    }
}

// Usuarios
async function loadUsuarios() {
    try {
        const response = await fetch('/api/users');
        if (response.ok) {
            usuarios = await response.json();
            renderUsuarios();
        }
    } catch (error) {
        console.error('Error cargando usuarios:', error);
    }
}

function renderUsuarios() {
    const tbody = document.getElementById('usuarios-table');
    if (!tbody) return;
    
    tbody.innerHTML = '';
    
    usuarios.forEach(usuario => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${usuario.username}</td>
            <td>${usuario.email}</td>
            <td><span class="badge bg-info">${usuario.role}</span></td>
            <td><span class="badge ${usuario.is_active ? 'bg-success' : 'bg-danger'}">${usuario.is_active ? 'Activo' : 'Inactivo'}</span></td>
            <td>${usuario.created_at ? new Date(usuario.created_at).toLocaleDateString() : 'N/A'}</td>
            <td>
                <button class="btn btn-sm btn-primary" onclick="editUser(${usuario.id})">Editar</button>
                <button class="btn btn-sm btn-danger" onclick="deactivateUser(${usuario.id})">Desactivar</button>
            </td>
        `;
        tbody.appendChild(row);
    });
}

function showUsuarioForm() {
    const username = prompt('Username:');
    const email = prompt('Email:');
    const password = prompt('Password:');
    const role = prompt('Rol (admin, tester, user):', 'user');
    
    if (username && email && password) {
        saveUsuario({
            username,
            email,
            password,
            role: role || 'user'
        });
    }
}

async function saveUsuario(usuarioData) {
    try {
        const response = await fetch('/api/users', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(usuarioData)
        });
        
        if (response.ok) {
            loadUsuarios();
            alert('Usuario creado exitosamente');
        } else {
            const error = await response.json();
            alert('Error: ' + (error.error || 'Error al crear el usuario'));
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error al crear el usuario');
    }
}

function showLoginForm() {
    const username = prompt('Username:');
    const password = prompt('Password:');
    
    if (username && password) {
        login(username, password);
    }
}

async function login(username, password) {
    try {
        const response = await fetch('/api/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            credentials: 'include',
            body: JSON.stringify({ username, password })
        });
        
        if (response.ok) {
            const data = await response.json();
            currentUser = data.user;
            
            // Redirigir según el rol del usuario
            if (currentUser.role === 'admin') {
                alert(`¡Bienvenido Administrador ${currentUser.username}!`);
                showSection('admin-panel');
            } else {
                alert(`Bienvenido ${currentUser.username}!`);
                showSection('dashboard');
            }
            
            updateUIForLoggedUser();
        } else {
            const error = await response.json();
            alert('Error: ' + (error.error || 'Error al iniciar sesión'));
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error al iniciar sesión');
    }
}

async function logout() {
    try {
        const response = await fetch('/api/logout', {
            method: 'POST',
            credentials: 'include'
        });
        
        if (response.ok) {
            currentUser = null;
            alert('Sesión cerrada exitosamente');
            showSection('dashboard');
            updateUIForLoggedUser();
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error al cerrar sesión');
    }
}

function updateUIForLoggedUser() {
    // Actualizar UI según estado de login
    const userInfo = document.querySelector('.user-info');
    if (userInfo) {
        if (currentUser) {
            userInfo.innerHTML = `<span class="badge bg-success">Sesión: ${currentUser.username}</span>`;
        } else {
            userInfo.innerHTML = '<span class="badge bg-secondary">Sin sesión</span>';
        }
    }
}

async function editUser(userId) {
    const usuario = usuarios.find(u => u.id === userId);
    if (!usuario) return;
    
    const username = prompt('Username:', usuario.username);
    const email = prompt('Email:', usuario.email);
    const role = prompt('Rol:', usuario.role);
    
    if (username && email && role) {
        try {
            const response = await fetch(`/api/users/${userId}`, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    username,
                    email,
                    role
                })
            });
            
            if (response.ok) {
                loadUsuarios();
                alert('Usuario actualizado exitosamente');
            } else {
                alert('Error al actualizar el usuario');
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Error al actualizar el usuario');
        }
    }
}

async function deactivateUser(userId) {
    if (confirm('¿Está seguro de desactivar este usuario?')) {
        try {
            const response = await fetch(`/api/users/${userId}`, {
                method: 'DELETE'
            });
            
            if (response.ok) {
                loadUsuarios();
                alert('Usuario desactivado exitosamente');
            } else {
                alert('Error al desactivar el usuario');
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Error al desactivar el usuario');
        }
    }
}

