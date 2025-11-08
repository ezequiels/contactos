# Especificación Técnica - Libreta de Contactos Multiusuario API

## Resumen
Esta especificación describe el diseño técnico de un sistema backend para una libreta de contactos multiusuario. El sistema contará con una API RESTful desarrollada en FastAPI, con autenticación y autorización basadas en OAuth2 y JWT, almacenamiento en base de datos relacional, y escalabilidad mediante caching con Redis. Este documento cubre tres fases de desarrollo: MVP API, arquitectura contenedores, y soporte futuro para app móvil multiplataforma.

---

## Fase 1: API Backend

### Tecnologías Principales
- Framework: FastAPI (Python)
- Autenticación: OAuth2 con Password Flow y tokens JWT
- Base de Datos: PostgreSQL (relacional)
- Cache: Redis para escalabilidad futura

### Modelo de Datos

| Entidad | Atributos Clave                                   | Descripción                              |
|---------|-------------------------------------------------|------------------------------------------|
| Usuario | id, username, email, hashed_password, created_at| Usuarios del sistema autenticados       |
| Contacto| id, user_id, nombre, segundo_nombre, apellido, fecha_nacimiento, direccion, telefono, email | Contactos en la libreta de cada usuario |
| Relación| id, usuario_id, contacto_id, estado, fecha_creacion | Relaciones entre usuarios/contactos, con estado (pendiente, aceptada, bloqueada) |

- El campo `estado` en relaciones puede tener valores: `pendiente` (solicitud enviada), `aceptada` (amistad establecida), `bloqueada`.
- Se permite que usuarios agreguen mutuamente contactos para reflejar la relación bidireccional.

### Seguridad y Autenticación
- Contraseñas almacenadas con hashing seguro (bcrypt).
- Tokens JWT generados y validados en cada request para rutas protegidas.
- OAuth2 Password flow para login y refresh tokens para mantener sesión activa.
- Uso obligatorio de HTTPS para transporte seguro.

### Endpoints Clave (REST)
| Método | Ruta                | Descripción                         |
|--------|---------------------|-----------------------------------|
| POST   | /token              | Login y obtención de JWT           |
| GET    | /contactos/         | Listar contactos del usuario       |
| POST   | /contactos/         | Crear nuevo contacto               |
| POST   | /relaciones/        | Enviar solicitud de amistad       |
| PUT    | /relaciones/{id}    | Aceptar o bloquear solicitud       |
| DELETE | /contactos/{id}     | Eliminar contacto                 |

---

## Fase 2: Arquitectura y Contenedores Docker

### Esquema Arquitectura (README.md)
+-------------+ +-------------+ +-------------+
| Frontend | <----> | FastAPI | <----> | PostgreSQL |
| (React) | | API | | Database |
+-------------+ +-------------+ +-------------+
^
|
+-------+
| Redis |
| Cache |
+-------+


### Contenedores Docker
- Frontend: Servidor React (en container separado)
- Backend: FastAPI API server
- Base de datos: PostgreSQL container
- Cache: Redis container

---

## Fase 3: Aplicación Móvil

- Framework: React Native o Flutter para soporte iOS y Android.
- Comunicación: Consumo de API con autenticación JWT.
- Funcionalidades: Gestión de contactos, solicitud y aceptación de amistades, notificaciones en tiempo real.

---

## Escalabilidad, Seguridad y Portabilidad

### Redis Caching
- Cache para solicitudes frecuentes (listas de contactos, estados de solicitudes).
- Mejora la latencia y reduce carga de la base de datos en etapas de crecimiento.

### Seguridad
- OAuth2 y JWT proporcionan control de acceso robusto.
- Encriptación de datos sensibles.
- Protección contra ataques comunes (CSRF, XSS, etc.)

### Alta Disponibilidad
- Kubernetes para despliegue con replicas y autoescalado.
- Monitoreo y alertas para mantener salud del sistema.

### Portabilidad de Datos
- API para exportar/importar contactos en formato JSON o CSV.
- Facilita migraciones y copias de seguridad.

