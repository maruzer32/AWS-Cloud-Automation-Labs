import boto3

# Nos conectamos al simulador local
s3 = boto3.client(
    's3',
    endpoint_url='http://localhost:4566',
    aws_access_key_id='test',
    aws_secret_access_key='test',
    region_name='us-east-1'
)

nombre_contenedor = 'mi-primer-contenedor-de-pruebas'
nombre_archivo_local = 'mi_reporte_qa.txt'
nombre_en_la_nube = 'reportes/primer_intento.txt'

# 1. Creamos un archivo de texto físico en tu PC para la prueba
print("Generando archivo de texto local...")
with open(nombre_archivo_local, 'w', encoding='utf-8') as f:
    f.write("¡Hola! Este es un reporte de pruebas automáticas subido a AWS local.")

# 2. Subimos el archivo al contenedor S3 de tu PC
print(f"Subiendo {nombre_archivo_local} a la nube local...")
s3.upload_file(nombre_archivo_local, nombre_contenedor, nombre_en_la_nube)
print("¡Archivo subido exitosamente! 🚀")

# 3. Listamos los archivos dentro del contenedor para verificar
print("\nArchivos guardados en tu contenedor:")
objetos = s3.list_objects_v2(Bucket=nombre_contenedor)
if 'Contents' in objetos:
    for obj in objetos['Contents']:
        print(f" -> Archivo encontrado: {obj['Key']} (Tamaño: {obj['Size']} bytes)")
else:
    print(" El contenedor está vacío.")
