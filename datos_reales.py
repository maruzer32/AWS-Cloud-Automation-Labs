import boto3
import time

# 1. Conexión al simulador local de AWS
dynamodb = boto3.client(
    'dynamodb',
    endpoint_url='http://localhost:4566',
    aws_access_key_id='test',
    aws_secret_access_key='test',
    region_name='us-east-1'
)

nombre_tabla = 'Tickets_QA_Enterprise'

# 2. Creación de la Tabla (Llave primaria: bug_id)
print(f"Instanciando tabla robusta NoSQL: {nombre_tabla}...")
try:
    dynamodb.create_table(
        TableName=nombre_tabla,
        KeySchema=[{'AttributeName': 'bug_id', 'KeyType': 'HASH'}],
        AttributeDefinitions=[{'AttributeName': 'bug_id', 'AttributeType': 'S'}],
        ProvisionedThroughput={'ReadCapacityUnits': 10, 'WriteCapacityUnits': 10}
    )
    print("¡Tabla creada en el clúster local! Esperando inicialización...")
    time.sleep(2) # Pausa técnica para asegurar que se cree bien en Docker
except dynamodb.exceptions.ResourceInUseException:
    print("La tabla ya existe en el contenedor Docker. Reutilizando estructura...")

# 3. Dataset "Gordito" con 25 registros reales de QA / Testing
tickets = [
    {"id": "BUG-001", "modulo": "Login", "severidad": "Critica", "reabierto": "False", "intentos": "1", "tags": ["auth", "bloqueante"], "tester": "Carlos QA"},
    {"id": "BUG-002", "modulo": "Pagos", "severidad": "Critica", "reabierto": "True", "intentos": "3", "tags": ["stripe", "dinero"], "tester": "Ana BaseDatos"},
    {"id": "BUG-003", "modulo": "Carrito", "severidad": "Alta", "reabierto": "False", "intentos": "1", "tags": ["frontend"], "tester": "Carlos QA", "navegador": "Chrome"},
    {"id": "BUG-004", "modulo": "Perfil", "severidad": "Baja", "reabierto": "False", "intentos": "1", "tags": ["ui", "cosmetico"], "tester": "Laura Dev"},
    {"id": "BUG-005", "modulo": "Reportes", "severidad": "Media", "reabierto": "True", "intentos": "2", "tags": ["backend", "pdf"], "tester": "Carlos QA", "query_fallido": "SELECT * FROM logs"},
    {"id": "BUG-006", "modulo": "Login", "severidad": "Alta", "reabierto": "False", "intentos": "1", "tags": ["oauth", "google"], "tester": "Laura Dev"},
    {"id": "BUG-007", "modulo": "Pagos", "severidad": "Critica", "reabierto": "False", "intentos": "1", "tags": ["seguridad", "inyeccion"], "tester": "Ana BaseDatos", "CVE": "CVE-2026-9999"},
    {"id": "BUG-008", "modulo": "Filtros", "severidad": "Baja", "reabierto": "False", "intentos": "1", "tags": ["ux"], "tester": "Carlos QA"},
    {"id": "BUG-009", "modulo": "Notificaciones", "severidad": "Media", "reabierto": "False", "intentos": "2", "tags": ["email", "smtp"], "tester": "Laura Dev"},
    {"id": "BUG-010", "modulo": "Pagos", "severidad": "Alta", "reabierto": "True", "intentos": "4", "tags": ["paypal"], "tester": "Ana BaseDatos"},
    {"id": "BUG-011", "modulo": "Registro", "severidad": "Critica", "reabierto": "False", "intentos": "1", "tags": ["api", "java"], "tester": "Carlos QA", "clase_error": "NullPointerException"},
    {"id": "BUG-012", "modulo": "Carrito", "severidad": "Media", "reabierto": "False", "intentos": "1", "tags": ["stock"], "tester": "Laura Dev"},
    {"id": "BUG-013", "modulo": "Historial", "severidad": "Alta", "reabierto": "False", "intentos": "2", "tags": ["performance", "index"], "tester": "Ana BaseDatos", "tiempo_ms": "8500"},
    {"id": "BUG-014", "modulo": "Ajustes", "severidad": "Baja", "reabierto": "False", "intentos": "1", "tags": ["idioma"], "tester": "Carlos QA"},
    {"id": "BUG-015", "modulo": "Login", "severidad": "Alta", "reabierto": "True", "intentos": "2", "tags": ["token", "jwt"], "tester": "Laura Dev"},
    {"id": "BUG-016", "modulo": "Checkout", "severidad": "Critica", "reabierto": "False", "intentos": "1", "tags": ["banco", "visa"], "tester": "Ana BaseDatos"},
    {"id": "BUG-017", "modulo": "Buscador", "severidad": "Media", "reabierto": "False", "intentos": "1", "tags": ["elastic", "regex"], "tester": "Carlos QA"},
    {"id": "BUG-018", "modulo": "Descargas", "severidad": "Alta", "reabierto": "False", "intentos": "3", "tags": ["s3", "timeout"], "tester": "Laura Dev"},
    {"id": "BUG-019", "modulo": "Soporte", "severidad": "Baja", "reabierto": "False", "intentos": "1", "tags": ["chat"], "tester": "Carlos QA"},
    {"id": "BUG-020", "modulo": "API Gateway", "severidad": "Critica", "reabierto": "True", "intentos": "3", "tags": ["cors", "network"], "tester": "Ana BaseDatos", "codigo_http": "504"},
    {"id": "BUG-021", "modulo": "Dashboard", "severidad": "Media", "reabierto": "False", "intentos": "1", "tags": ["charts"], "tester": "Laura Dev"},
    {"id": "BUG-022", "modulo": "Login", "severidad": "Baja", "reabierto": "False", "intentos": "1", "tags": ["recuerdame"], "tester": "Carlos QA", "navegador": "Firefox"},
    {"id": "BUG-023", "modulo": "Inventario", "severidad": "Alta", "reabierto": "False", "intentos": "2", "tags": ["concurrencia"], "tester": "Ana BaseDatos"},
    {"id": "BUG-024", "modulo": "Cupones", "severidad": "Media", "reabierto": "True", "intentos": "2", "tags": ["descuento"], "tester": "Laura Dev"},
    {"id": "BUG-025", "modulo": "Envios", "severidad": "Critica", "reabierto": "False", "intentos": "1", "tags": ["maps", "api"], "tester": "Carlos QA"}
]

print("\nInsertando 25 registros en lotes NoSQL...")
for t in tickets:
    # Construimos el mapeo dinámico de atributos requeridos
    item_nosql = {
        'bug_id': {'S': t['id']},
        'modulo': {'S': t['modulo']},
        'severidad': {'S': t['severidad']},
        'reabierto': {'BOOL': t['reabierto'] == "True"},
        'intentos_verificacion': {'N': t['intentos']}, # 'N' es para Números
        'tags': {'SS': t['tags']},                     # 'SS' es Set de Strings (Arreglo)
        'tester_asignado': {'S': t['tester']}
    }
    
    # Aquí aplicamos la magia NoSQL: Si tiene campos extras específicos, los metemos sobre la marcha
    if 'navegador' in t: item_nosql['navegador'] = {'S': t['navegador']}
    if 'query_fallido' in t: item_nosql['query_fallido'] = {'S': t['query_fallido']}
    if 'CVE' in t: item_nosql['CVE'] = {'S': t['CVE']}
    if 'clase_error' in t: item_nosql['clase_error'] = {'S': t['clase_error']}
    if 'tiempo_ms' in t: item_nosql['tiempo_ms'] = {'N': t['tiempo_ms']}
    if 'codigo_http' in t: item_nosql['codigo_http'] = {'N': t['codigo_http']}

    dynamodb.put_item(TableName=nombre_tabla, Item=item_nosql)

print("¡Inyección masiva completada! 25 registros guardados exitosamente. 🚀")

# 4. Escaneo Clásico de la base de datos (Equivalente al SELECT * FROM de SQL)
print("\n--- EJECUTANDO ESCANEO DE AUDITORÍA (MUESTRA REAL) ---")
escaneo = dynamodb.scan(TableName=nombre_tabla)

print(f"Total de registros encontrados físicamente: {escaneo['Count']}")
print("\nImprimiendo los primeros 3 registros para observar la flexibilidad del esquema:")

for item in escaneo['Items'][:3]:
    print(f"\n[Ticket: {item['bug_id']['S']}]")
    print(f" -> Módulo afectado: {item['modulo']['S']}")
    print(f" -> Severidad: {item['severidad']['S']}")
    print(f" -> Tester: {item['tester_asignado']['S']}")
    print(f" -> Etiquetas (Array): {item['tags']['SS']}")
    
    # Condicionales para campos dinámicos que no todos tienen
    if 'navegador' in item:
        print(f" -> ¡Campo Extra detectado! Navegador: {item['navegador']['S']}")
    if 'clase_error' in item:
        print(f" -> ¡Campo Extra de Programación! Error Java: {item['clase_error']['S']}")
    if 'query_fallido' in item:
        print(f" -> ¡Campo Extra de DBA! SQL Caído: {item['query_fallido']['S']}")
