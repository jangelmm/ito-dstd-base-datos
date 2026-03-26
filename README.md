# Equipo 4: Seguridad de Datos - Plataforma México (Índices Delictivos)

## Objetivo de la Actividad
Construir una base de datos que permita registrar y consultar índices delictivos en México, simulando una plataforma nacional.  
La base debe estar normalizada hasta la **3ª Forma Normal (3NF)** y contener al menos 20,000 registros.

> Nota: Antes debes de tener instalado PostgreSQL, saber tu contraseña, su dirección y crear la tabla (desde postgresql) llamada `seguridad_delictiva`

## 1. Diagrama Entidad-Relación (Normalizado a 3NF)

```mermaid
erDiagram
    PERSONA {
        int id_persona PK
        string curp UK
        string nombre
        string apellido
        int edad
        string domicilio
    }
    GRAVEDAD {
        int id_gravedad PK
        string nivel
    }
    TIPO_DELITO {
        int id_tipo_delito PK
        string nombre
        int id_gravedad FK
    }
    DELITO {
        int id_delito PK
        string nombre
        int id_tipo_delito FK
    }
    ESTADO {
        int id_estado PK
        string nombre
    }
    CIUDAD {
        int id_ciudad PK
        string nombre
        int id_estado FK
    }
    COLONIA {
        int id_colonia PK
        string nombre
        int id_ciudad FK
    }
    ESTATUS {
        int id_estatus PK
        string nombre
    }
    REGISTRO {
        int id_registro PK
        int id_persona FK
        int id_delito FK
        int id_colonia FK
        int id_estatus FK
        date fecha
        time hora
        boolean reincidente
        int numero_delitos
        float peso_delito
        float indice_delictivo
    }

    PERSONA ||--o{ REGISTRO : "comete"
    DELITO ||--o{ REGISTRO : "registrado_en"
    COLONIA ||--o{ REGISTRO : "ocurre_en"
    ESTATUS ||--o{ REGISTRO : "tiene"
    TIPO_DELITO ||--o{ DELITO : "clasifica"
    GRAVEDAD ||--o{ TIPO_DELITO : "define"
    ESTADO ||--o{ CIUDAD : "contiene"
    CIUDAD ||--o{ COLONIA : "contiene"
```

## 2. Proceso Realizado

### 2.1 Proceso
1. Se generó un archivo **CSV no normalizado** con **20,000 registros** reales usando Faker (datos de todo México).
2. Se diseñó el modelo entidad-relación normalizado hasta **3ª Forma Normal**.
3. Se creó la base de datos en **PostgreSQL**.
4. Se insertaron los 20,000 registros respetando la normalización (sin redundancia).

### 2.2 Notas

Realiza lo siguiente... para poder ejecutar (se debe crear un entorno de ejecución)

```
sudo apt update
python3 -m venv venv
source venv/bin/activate
pip install faker

python3 script-generar-csv.py

pip install psycopg2-binary

python3 script-crear-db-normalizada.py 
```

> El tiempo de creación de toda la base de datos, es de solo unos segundos.

**Archivos entregados:**
- `generar_csv.py` → Genera el CSV no normalizado
- `datos_delictivos_no_normalizados.csv`
- `crear_base_datos.py` → Crea las tablas e inserta los datos
- `datos_delictivos_no_normalizados.csv` (20,000 registros)

## 3. Consultas Solicitadas por la Profesora (Raúl)

```sql
-- Raúl detenido dos veces en Puebla
-- Raúl detenido tres veces en Oaxaca
-- Tipos de delitos en los que fue detenido
```

*(Las consultas completas están en el archivo `consultas_raul.sql` o en la sección anterior de este documento)*

## 4. Conclusiones

- La base de datos está correctamente normalizada hasta 3NF, evitando redundancia de información.
- Se utilizaron datos realistas de todo México (32 estados).
- El modelo permite consultas complejas sobre reincidencia, ubicación geográfica y gravedad de delitos.
- Listo para ser usado como plataforma de índices delictivos.

---

**Fecha de entrega:** 25 de marzo de 2026

