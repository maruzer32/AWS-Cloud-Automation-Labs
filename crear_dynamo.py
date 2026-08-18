import boto3

# 1. Nos conectamos al simulador de DynamoDB en tu PC
dynamodb = boto3.client(
    'dynamodb',
    endpoint_url='http://localhost:4566',
    aws_access_key_id='test',
    aws_secret_access_key='test',
    region_name='us-east-1'
)

nombre_tabla = 'Usuarios_QA'

print(f"Creando tabla NoSQL: {nombre_tabla}...")

try:
    # 2. Definimos la estructura de la tabla (Solo definimos la Llave Primaria o 'id')
    dynamodb.create_table(
        TableName=nombre_tabla,
        KeySchema=[
            {'AttributeName': 'user_id', 'KeyType': 'HASH'}  # HASH significa Llave Primaria
        ],
        AttributeDefinitions=[
            {'AttributeName': 'user_id', 'AttributeType': 'S'} # 'S' significa que el ID será un String (Texto)
        ],
        ProvisionedThroughput={
            'ReadCapacityUnits': 5,
            'WriteCapacityUnits': 5
        }
    )
    print("¡Tabla creada exitosamente! 🎉")
except dynamodb.exceptions.ResourceInUseException:
    print("La tabla ya existía, procedemos a insertar datos.")

# 3. Insertamos un registro (Item) usando formato NoSQL
print("\nInsertando un nuevo usuario de prueba...")
dynamodb.put_item(
    TableName=nombre_tabla,
    Item={
        'user_id': {'S': 'USR-1001'},
        'nombre': {'S': 'Carlos QA'},
        'lenguajes': {'SS': ['Python', 'Java']}, # 'SS' es un Set de Strings (Arreglo)
        'estado': {'S': 'Activo'}
    }
)
print("¡Usuario guardado con éxito! 🚀")

# 4. Consultamos el registro para verificar como DBA
print("\nConsultando los datos guardados:")
resultado = dynamodb.get_item(
    TableName=nombre_tabla,
    Key={'user_id': {'S': 'USR-1001'}}
)

if 'Item' in resultado:
    print(f" -> ID: {resultado['Item']['user_id']['S']}")
    print(f" -> Nombre: {resultado['Item']['nombre']['S']}")
    print(f" -> Lenguajes: {resultado['Item']['lenguajes']['SS']}")
else:
    print("No se encontró el registro.")
