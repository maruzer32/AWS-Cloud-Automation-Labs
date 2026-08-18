import boto3

# 1. Conexión al simulador local de AWS
dynamodb = boto3.client(
    'dynamodb',
    endpoint_url='http://localhost:4566',
    aws_access_key_id='test',
    aws_secret_access_key='test',
    region_name='us-east-1'
)

nombre_tabla = 'Tickets_QA_Enterprise'

print("Filtrando base de datos NoSQL...")
print("Buscando bugs con Severidad: [Critica] 🚨\n")

# 2. Ejecutamos un escaneo con una expresión de filtrado (Equivalente al WHERE en SQL)
respuesta = dynamodb.scan(
    TableName=nombre_tabla,
    FilterExpression="severidad = :sev_val",
    ExpressionAttributeValues={
        ":sev_val": {"S": "Critica"} # Definimos que busque el texto "Critica"
    }
)

# 3. Imprimimos los reportes críticos encontrados
print(f"¡Se encontraron {respuesta['Count']} tickets CRÍTICOS pendientes!")

for item in respuesta['Items']:
    print(f"\n[ALERTA: {item['bug_id']['S']}]")
    print(f" -> Módulo: {item['modulo']['S']}")
    print(f" -> Tester que lo reportó: {item['tester_asignado']['S']}")
    
    # Aquí se ve la magia: Si el bug crítico tiene datos extras (como un error de Java o puerto HTTP), lo muestra
    if 'clase_error' in item:
        print(f" -> Clase de Error de Programación: {item['clase_error']['S']}")
    if 'codigo_http' in item:
        print(f" -> Código HTTP Caído: {item['codigo_http']['N']}")
    if 'CVE' in item:
        print(f" -> Vulnerabilidad de Seguridad: {item['CVE']['S']}")
