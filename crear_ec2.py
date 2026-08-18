import boto3

# 1. Nos conectamos al servicio de cómputo EC2 en tu PC
ec2 = boto3.client(
    'ec2',
    endpoint_url='http://localhost:4566',
    aws_access_key_id='test',
    aws_secret_access_key='test',
    region_name='us-east-1'
)

print("Solicitando aprovisionamiento de un servidor virtual en la nube local...")

# 2. Ordenamos la creación de una instancia EC2 (servidor virtual)
instancias = ec2.run_instances(
    ImageId='ami-df5de2b8',    # ID simulado del Sistema Operativo (ej. Ubuntu Linux)
    InstanceType='t2.micro',   # El tamaño del servidor (t2.micro entra en la capa gratis)
    MinCount=1,
    MaxCount=1
)

id_servidor = instancias['Instances'][0]['InstanceId']
print(f"¡Servidor lanzado exitosamente! ID Asignado: {id_servidor} 🖥️")

# 3. Listamos los servidores virtuales activos para verificar
print("\nVerificando estado de los servidores en tu infraestructura:")
respuesta = ec2.describe_instances()

for reserva in respuesta['Reservations']:
    for ins in reserva['Instances']:
        print(f" -> Servidor: {ins['InstanceId']} | Tipo: {ins['InstanceType']} | Estado: {ins['State']['Name']}")
