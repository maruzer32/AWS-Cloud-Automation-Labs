# 🚀 AWS Cloud Automation Labs (Local Deployment)

![AWS](https://shields.io)
![Docker](https://shields.io)
![Python](https://shields.io)
![LocalStack](https://shields.io)

Este repositorio contiene un conjunto de laboratorios prácticos orientados a la automatización de infraestructura en la nube utilizando **Python (`boto3`)**. Para garantizar un entorno elástico de costo $0, toda la arquitectura de Amazon Web Services (AWS) se despliega de forma simulada a nivel local mediante contenedores de **Docker Desktop** empleando **LocalStack (versión comunitaria v3.8.0)**.

El proyecto está diseñado con un fuerte enfoque analítico, aplicando conceptos de metodologías ágiles de calidad de software y gestión estructurada de bases de datos relacionales y NoSQL.

---

## 🛠️ Estructura del Laboratorio

El portafolio se compone de scripts independientes que interactúan de forma nativa con los servicios del clúster local:

| Archivo | Servicio AWS | Descripción Técnica |
| :--- | :--- | :--- |
| `crear_s3.py` | **Amazon S3** | Inicialización automatizada de un contenedor (*Bucket*) elástico para almacenamiento de datos de pruebas. |
| `mi_reporte_qa.txt` | **Amazon S3 Out** | Archivo físico de pruebas generado automáticamente y subido al almacenamiento de S3 mediante el SDK. |
| `crear_dynamo.py` | **Amazon DynamoDB** | Creación de esquemas e inserción inicial de elementos en formato NoSQL estructurados mediante clave-valor. |
| `datos_reales.py` | **Amazon DynamoDB** | Inyección masiva y robusta de un dataset simulado de 25 registros reales de tickets de fallas empresariales (Bugs de QA). |
| `filtrar_dynamo.py` | **Amazon DynamoDB** | Ejecución de filtros analíticos (*Scan Filters*) avanzados basados en criterios de severidad crítica para auditoría interna. |
| `crear_ec2.py` | **Amazon EC2** | Aprovisionamiento dinámico de potencia de cómputo simulada con IDs de recursos únicos en estado *Running*. |
| `limpiar_infra.py` | **Amazon EC2 Control** | Script de control de ciclo de vida encargado de localizar recursos activos y destruirlos de forma segura para optimización de memoria. |

---

## 🚀 Cómo Ejecutar los Scripts Localmente

### 1. Requisitos Previos
* **Docker Desktop** (Asegurarse de que el motor esté corriendo en redes privadas).
* **Python 3.x** instalado.
* Librería oficial de AWS para Python:
  ```bash
  pip install boto3
  ```

### 2. Levantar la Infraestructura Local de AWS
Abrir la terminal del sistema y ejecutar el contenedor oficial de LocalStack en su versión estable gratuita:
```bash
docker run --rm -it -p 4566:4566 -p 4510-4559:4510-4559 localstack/localstack:3.8.0
```

### 3. Ejecución y Observabilidad
Manteniendo la infraestructura encendida de fondo, se pueden correr los scripts de automatización desde el entorno de desarrollo:
```powershell
python datos_reales.py
python filtrar_dynamo.py
```

---

## 🤖 Enfoque de Aprendizaje Acelerado con IA

Este repositorio forma parte de mis proyectos independientes de reconversión técnica hacia el sector IT. Como profesional transparente, utilizo **Inteligencia Artificial Generativa avanzada como Co-Piloto estratégico** para simular escenarios corporativos complejos de DevOps y QA, depurar trazas de errores y diseñar metodologías eficientes de observabilidad y revisión de logs (códigos HTTP 200 OK) directamente sobre terminales de comandos.
