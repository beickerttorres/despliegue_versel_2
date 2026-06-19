# Reservas — Gestión de Proyectos y Tareas

Aplicación web para la gestión de proyectos y tareas con autenticación de usuarios, roles (admin/usuario) y dashboard con gráficos.

## Stack Tecnológico

- **Backend:** Django 6.0 + Python 3.14
- **Base de datos:** PostgreSQL (Supabase) con conexión pooler (PgBouncer)
- **Frontend:** Bootstrap 5 + Chart.js
- **Almacenamiento:** Supabase Storage (S3-compatible)
- **Deploy:** Vercel (serverless)

## Modelo de Datos

```
┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│    User     │       │   Profile   │       │   Project   │
│─────────────│       │─────────────│       │─────────────│
│ username    │──1:1──│ user        │       │ nombre      │
│ email       │       │ rol         │       │ descripcion │
│ password    │       │ (admin/     │       │ creador ────│──FK→ User
│             │       │  usuario)   │       │ created_at  │
└─────────────┘       └─────────────┘       │ updated_at  │
      │                                      └─────────────┘
      │                                            │1
      │                                            │
      │1                                           │N
      │                                            ▼
      │                                      ┌─────────────┐
      └───────────────────FK─────────────────│    Task     │
                                             │─────────────│
                                             │ titulo      │
                                             │ descripcion │
                                             │ proyecto ───│──FK→ Project
                                             │ asignado_a──│──FK→ User
                                             │ estado      │
                                             │ prioridad   │
                                             │ fecha_venc. │
                                             │ created_at  │
                                             │ updated_at  │
                                             └─────────────┘
```

## Requisitos de Complejidad

1. ✅ **Autenticación de usuarios** — login, registro, logout, perfil
2. ✅ **Relaciones entre entidades** — User ↔ Profile (1:1), User ↔ Project (1:N), User ↔ Task (1:N), Project ↔ Task (1:N)
3. ✅ **Roles de usuario** — admin (ve todo) / usuario (ve solo sus proyectos/tareas)
4. ✅ **Filtros y búsqueda** — por estado, prioridad, proyecto y texto libre

## Instalación Local

```bash
# 1. Clonar el repositorio
git clone <repo-url>
cd reservas

# 2. Crear y activar entorno virtual
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Configurar variables de entorno
cp .env.example .env
# Editar .env con tus credenciales

# 5. Migrar base de datos
python manage.py migrate

# 6. Crear superusuario
python manage.py createsuperuser

# 7. Iniciar servidor
python manage.py runserver
```

## Variables de Entorno

| Variable | Descripción |
|----------|-------------|
| `SECRET_KEY` | Clave secreta de Django |
| `DATABASE_URL` | Connection string de Supabase (pooler, puerto 6543) |
| `DEBUG` | `True` para desarrollo, `False` en producción |
| `ALLOWED_HOSTS` | Hosts permitidos separados por coma |
| `AWS_ACCESS_KEY_ID` | (Opcional) Access key de Supabase Storage |
| `AWS_SECRET_ACCESS_KEY` | (Opcional) Secret key de Supabase Storage |
| `AWS_STORAGE_BUCKET_NAME` | (Opcional) Bucket de Supabase Storage |
| `AWS_S3_ENDPOINT_URL` | (Opcional) Endpoint S3 de Supabase |

## Deploy en Vercel

```bash
npm i -g vercel
vercel login
vercel
```

En el dashboard de Vercel:
1. Conectar el repositorio de GitHub
2. Configurar las variables de entorno (DATABASE_URL, SECRET_KEY, DEBUG=False)
3. Correr migraciones: `python manage.py migrate` apuntando a la DB de Supabase

## Capturas de Pantalla

(Pendiente — agregar después del deploy)

## Licencia

MIT
# despliegue_versel_2
