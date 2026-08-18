import boto3

# 1. Nos conectamos al servicio EC2 local
ec2 = boto3.client(
    'ec2',
    endpoint_url='http://localhost:4566',
    aws_access_key_id='test',
    aws_secret_access_key='test',
    region_name='us-east-1'
)

print("Buscando servidores activos para proceder al apagado de la infraestructura...")
respuesta = ec2.describe_instances()

instancias_a_borrar = []

for reserva in respuesta['Reservations']:
    for ins in reserva['Instances']:
        # Solo apagamos las que estén corriendo o pendientes
        if ins['State']['Name'] in ['running', 'pending']:
            instancias_a_borrar.append(ins['InstanceId'])

if instancias_a_borrar:
    print(f"Se encontraron {len(instancias_a_borrar)} servidores encendidos.")
    print(f"Apagando y destruyendo instancias: {instancias_a_borrar}...")
    
    # 2. Enviamos la orden de destrucción masiva a AWS
    ec2.terminate_instances(InstanceIds=instancias_a_borrar)
    print("¡Orden de apagado enviada con éxito! 🛑")
else:
    print("No se encontraron servidores encendidos. Infraestructura limpia.")
