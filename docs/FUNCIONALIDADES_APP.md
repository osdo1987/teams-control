# Descripción de Funcionalidades - Teams Control App

## 📋 Índice
1. [Visión General](#visión-general)
2. [Roles de Usuario](#roles-de-usuario)
3. [Módulos y Funcionalidades](#módulos-y-funcionalidades)
   - [Autenticación y Gestión de Usuarios](#autenticación-y-gestión-de-usuarios)
   - [Gestión de Atletas](#gestión-de-atletas)
   - [Gestión de Grupos](#gestión-de-grupos)
   - [Control de Asistencia](#control-de-asistencia)
   - [Gestión de Pagos](#gestión-de-pagos)
   - [Tests y Evaluaciones Físicas](#tests-y-evaluaciones-físicas)
   - [Planes de Entrenamiento](#planes-de-entrenamiento)
   - [Dashboard y Estadísticas](#dashboard-y-estadísticas)
   - [Landing Page Personalizada](#landing-page-personalizada)
   - [Gestión de Clubes (Super Admin)](#gestión-de-clubes-super-admin)
4. [Características Técnicas](#características-técnicas)

---

## Visión General

**Teams Control App** es una plataforma integral de gestión para clubes y academias deportivas. La aplicación permite administrar atletas, entrenadores, grupos de entrenamiento, asistencia, pagos, evaluaciones físicas y planes de entrenamiento desde una interfaz unificada.

### Stack Tecnológico
- **Backend**: Flask (Python) con SQLAlchemy ORM
- **Frontend**: React con Vite
- **Base de Datos**: PostgreSQL/MySQL (según configuración)
- **Autenticación**: JWT (JSON Web Tokens)
- **Despliegue**: Docker + Nginx

---

## Roles de Usuario

### 1. SUPER_ADMIN
- Acceso global a todos los clubes del sistema
- Gestión completa de clubes, usuarios y configuraciones
- Visualización de estadísticas globales
- Control de permisos y roles

### 2. ADMIN
- Administrador de un club específico
- Gestión completa de atletas, entrenadores, grupos, pagos, asistencia y tests
- Configuración de permisos del club
- Acceso a dashboard con métricas del club
- Gestión de landing page del club

### 3. TRAINER (Entrenador)
- Gestión de grupos asignados
- Control de asistencia de sus grupos
- Registro de tests físicos
- Visualización de planes de entrenamiento
- Acceso a su perfil personal

### 4. ATHLETE (Atleta)
- Visualización de su perfil personal
- Consulta de su asistencia
- Consulta de sus pagos
- Visualización de sus tests físicos
- Acceso a planes de entrenamiento asignados

---

## Módulos y Funcionalidades

### Autenticación y Gestión de Usuarios

#### Funcionalidades:
- **Login/Logout** con JWT
- **Registro de usuarios** (por ADMIN o auto-registro para atletas)
- **Gestión de perfiles de usuario** con datos personales completos:
  - Información de identificación (documento, email, teléfono)
  - Datos personales (nombre, apellido, género, fecha de nacimiento)
  - Información de contacto (dirección, barrio, teléfono fijo, WhatsApp)
  - Datos médicos básicos (tipo de sangre, seguro)
- **Gestión de entrenadores** con perfil extendido:
  - Datos personales y de contacto
  - Información de pago (banco, cuenta, salario, frecuencia de pago)
  - Datos de educación (nivel académico, institución, título, certificaciones)
  - Experiencia laboral (años de experiencia, clubes anteriores, biografía)
  - Información contractual (fecha de contratación, tipo de contrato, estado)
- **Activación/Desactivación** de usuarios (soft delete)
- **Asignación de roles** (ADMIN, TRAINER, ATHLETE, SUPER_ADMIN)
- **Asignación a clubes**

#### Endpoints principales:
- `POST /api/auth/login` - Inicio de sesión
- `POST /api/auth/register` - Registro de usuario
- `GET /api/auth/users` - Listar usuarios
- `GET /api/auth/users/<id>` - Obtener usuario
- `PUT /api/auth/users/<id>` - Actualizar usuario
- `DELETE /api/auth/users/<id>` - Desactivar usuario
- `PATCH /api/auth/users/<id>/reactivate` - Reactivar usuario
- `GET /api/auth/trainers` - Listar entrenadores

---

### Gestión de Atletas

#### Funcionalidades:
- **Registro completo de atletas** con:
  - Datos de usuario (identificación, nombre, email, teléfono)
  - Datos deportivos (fecha de nacimiento, dirección, foto)
  - **Información médica**:
    - Tipo de sangre
    - Alergias
    - Enfermedades físicas
    - Enfermedades médicas
    - Discapacidades físicas
    - Contacto de emergencia (nombre, teléfono, parentesco, contacto alterno)
  - **Información académica**:
    - Institución educativa
    - Grado/Semestre
    - Nivel académico
  - **Datos de acudiente/tutor**:
    - Información del padre (apellidos, nombres, direcciones, teléfono)
    - Información de la madre (apellidos, nombres, direcciones, teléfono)
    - Datos del acudiente (nombre, parentesco, teléfono, email)
- **Asignación a grupos** de entrenamiento
- **Transferencia entre grupos** con historial
- **Búsqueda y filtrado** por club, estado, grupo
- **Activación/Desactivación** de atletas
- **Consulta de perfil propio** (para atletas)

#### Endpoints principales:
- `GET /api/athletes` - Listar atletas
- `POST /api/athletes` - Crear atleta
- `GET /api/athletes/profile` - Obtener mi perfil (atleta)
- `PUT /api/athletes/profile` - Actualizar mi perfil (atleta)
- `GET /api/athletes/<id>` - Obtener atleta por ID
- `PUT /api/athletes/<id>` - Actualizar atleta
- `DELETE /api/athletes/<id>` - Desactivar atleta
- `PATCH /api/athletes/<id>/reactivate` - Reactivar atleta

---

### Gestión de Grupos

#### Funcionalidades:
- **Creación de grupos** con:
  - Nombre y descripción
  - Categoría (ej: Sub-15, Juvenil, Adulto)
  - **Horario detallado**:
    - Días de la semana (ej: Lunes, Miércoles, Viernes)
    - Hora de inicio y fin
    - Bloques de horario múltiples (JSON)
    - Resumen corto del horario
  - **Información de entrenamiento**:
    - Lugar de entrenamiento (cancha, gimnasio, etc.)
    - Nivel (Principiante, Intermedio, Avanzado, Competitivo)
    - Temporada (ej: "2026 - Primer Semestre")
    - Cupo máximo
    - Cuota mensual
  - **Asignación de entrenadores** (múltiples por grupo)
- **Asignación de atletas** a grupos
- **Cambio de atletas** entre grupos con historial
- **Visualización de miembros** del grupo
- **Historial de cambios** de grupo por atleta
- **Filtrado por categoría, estado, nivel**
- **Activación/Desactivación** de grupos

#### Endpoints principales:
- `GET /api/groups` - Listar grupos
- `POST /api/groups` - Crear grupo (solo ADMIN)
- `POST /api/groups/<group_id>/assign` - Asignar atleta a grupo
- `GET /api/groups/<group_id>/athletes` - Ver miembros del grupo
- `GET /api/groups/history/athlete/<athlete_id>` - Historial de grupos de un atleta
- `POST /api/groups/change-athlete` - Cambiar atleta de grupo
- `PUT /api/groups/<id>` - Actualizar grupo
- `DELETE /api/groups/<id>` - Desactivar grupo
- `PATCH /api/groups/<id>/reactivate` - Reactivar grupo

---

### Control de Asistencia

#### Funcionalidades:
- **Registro de asistencia masiva** por grupo:
  - Marcar múltiples atletas en una sola operación
  - Estados: PRESENTE, AUSENTE, EXCUSADO
  - Notas adicionales por registro
- **Consulta de asistencia**:
  - Por atleta (historial completo)
  - Por grupo (todos los registros)
  - Por rango de fechas
- **Verificación de asistencia** tomada en una fecha específica
- **Estadísticas de asistencia**:
  - Porcentaje de asistencia por grupo
  - Tendencia mensual (últimos 6 meses)
  - Desglose por estado (presentes, ausentes, excusados)
  - Asistencia semanal (últimos 7 días)
- **Alertas de deserción** basadas en ausencias consecutivas

#### Endpoints principales:
- `POST /api/attendance/group/<group_id>/bulk` - Registro masivo de asistencia
- `GET /api/attendance/athlete/<athlete_id>` - Asistencia de un atleta
- `GET /api/attendance/group/<group_id>` - Asistencia de un grupo
- `GET /api/attendance/group/<group_id>/check/<date>` - Verificar si ya se tomó asistencia
- `GET /api/attendance/group/<group_id>/stats` - Estadísticas de asistencia del grupo
- `GET /api/attendance/group/<group_id>/range` - Asistencia por rango de fechas

---

### Gestión de Pagos

#### Funcionalidades:
- **Registro de pagos** con:
  - Monto y fecha de pago
  - Fecha de vencimiento
  - Estado (PAGADO, PENDIENTE, VENCIDO)
  - Método de pago (efectivo, transferencia, etc.)
  - Descripción
- **Consulta de pagos**:
  - Por atleta (historial completo)
  - Todos los pagos del club (ADMIN)
  - Global (SUPER_ADMIN)
- **Actualización y eliminación** de registros de pago
- **Cálculo automático** de:
  - Total recaudado del mes
  - Total pendiente por cobrar
  - Eficiencia de cobro (porcentaje)
  - Tendencia de ingresos (últimos 6 meses)
- **Alertas de morosidad** con lista de atletas con pagos pendientes
- **Distribución de pagos** (pagados, pendientes, vencidos)

#### Endpoints principales:
- `POST /api/payments` - Registrar pago (solo ADMIN)
- `GET /api/payments/athlete/<athlete_id>` - Pagos de un atleta
- `GET /api/payments` - Listar todos los pagos
- `PUT /api/payments/<id>` - Actualizar pago
- `DELETE /api/payments/<id>` - Eliminar pago

---

### Tests y Evaluaciones Físicas

#### Funcionalidades:
- **Gestión de plantillas de tests**:
  - Creación de tests personalizados
  - Categorización de tests (velocidad, fuerza, resistencia, etc.)
  - Unidad de medida (segundos, metros, kg, etc.)
  - Indicador de si "mayor es mejor" o "menor es mejor"
  - Tests predefinidos del sistema
- **Sesiones de test**:
  - Agrupación de tests por fecha y entrenador
  - Notas de la sesión
- **Registro de resultados**:
  - Valor numérico del test
  - Notas adicionales
  - Fecha del test
  - Asignación a atleta y sesión
- **Historial de tests** por atleta:
  - Evolución en el tiempo
  - Filtrado por plantilla
  - Comparación entre períodos
- **Estadísticas de tests**:
  - Total de tests realizados
  - Atletas evaluados
  - Tests por categoría
  - Tendencia general (mejorando, empeorando, igual)
  - Comparación con el grupo
- **Progreso de tests**:
  - Por grupo
  - Por plantilla
  - Por rango de fechas

#### Endpoints principales:
- `GET /api/tests/templates` - Listar plantillas de tests
- `POST /api/tests/templates` - Crear plantilla
- `PUT /api/tests/templates/<id>` - Actualizar plantilla
- `DELETE /api/tests/templates/<id>` - Eliminar plantilla
- `GET /api/tests/results` - Listar resultados
- `POST /api/tests/results` - Registrar resultado
- `DELETE /api/tests/results/<id>` - Eliminar resultado
- `GET /api/tests/athletes/<id>/history` - Historial de tests de un atleta
- `GET /api/tests/sessions` - Listar sesiones de test
- `POST /api/tests/sessions` - Crear sesión
- `GET /api/tests/stats` - Estadísticas de tests
- `GET /api/tests/progress` - Progreso de tests
- `GET /api/tests/athletes/<id>/stats` - Estadísticas de tests de un atleta

---

### Planes de Entrenamiento

#### Funcionalidades:
- **Creación de planes de entrenamiento**:
  - Nombre y descripción
  - Estructura jerárquica:
    - **Plan** → **Ciclos** → **Sesiones** → **Ejercicios**
  - Ordenamiento de elementos
- **Gestión de ciclos**:
  - Nombre y descripción
  - Orden dentro del plan
- **Gestión de sesiones**:
  - Nombre y notas
  - Orden dentro del ciclo
- **Gestión de ejercicios**:
  - Nombre del ejercicio
  - Series y repeticiones
  - Peso
  - Duración (segundos)
  - Tiempo de descanso (segundos)
  - Notas adicionales
  - Orden dentro de la sesión
- **Asignación de planes**:
  - A grupos completos
  - A atletas individuales
  - Fecha de inicio y fin
  - Estado (ACTIVO, COMPLETADO, CANCELADO)
- **Consulta de planes**:
  - Por club
  - Por atleta
  - Por grupo
- **Activación/Desactivación** de planes

#### Endpoints principales:
- `GET /api/training-plans` - Listar planes
- `GET /api/training-plans/<id>` - Obtener plan
- `POST /api/training-plans` - Crear plan
- `PUT /api/training-plans/<id>` - Actualizar plan
- `DELETE /api/training-plans/<id>` - Desactivar plan
- `PATCH /api/training-plans/<id>/reactivate` - Reactivar plan
- `POST /api/training-plans/<id>/assign` - Asignar plan
- `DELETE /api/training-plans/assignments/<id>` - Eliminar asignación
- `GET /api/training-plans/athlete/<athlete_id>` - Planes de un atleta

---

### Dashboard y Estadísticas

#### Dashboard del Administrador:
- **KPIs principales**:
  - Total de atletas activos
  - Ingresos del mes (recaudado)
  - Pendiente por cobrar
  - Tasa de asistencia (porcentaje)
  - Eficiencia de cobro
  - Total de grupos y evaluaciones físicas
- **Sesiones de entrenamiento del día**:
  - Horario de cada grupo
  - Entrenador asignado
  - Lugar de entrenamiento
  - Número de atletas
- **Acciones rápidas**:
  - Tomar asistencia
  - Registrar pago
  - Cargar test físico
  - Ver planes de entrenamiento
- **Alertas**:
  - Atletas en riesgo de deserción (por ausencias)
  - Atletas morosos (pagos pendientes)
- **Estado de cuentas**:
  - Gráfico de distribución (recaudado vs pendiente)
  - Lista de atletas morosos
  - Resumen financiero mensual
- **Tests físicos recientes**:
  - Tabla con últimos resultados
  - Tendencia de mejora/empeoramiento

#### Dashboard del Super Admin:
- **Estadísticas globales**:
  - Total de clubes
  - Distribución de usuarios por club (admins, entrenadores, atletas)
  - Total de pagos y montos
  - Clubes recientes
- **Métricas de suscripción**:
  - Clubes activos vs expirados
  - Proyección de ingresos
  - Tipos de plan (BASIC, FLEXIBLE)

#### Endpoints principales:
- `GET /api/stats/dashboard` - Dashboard del club (ADMIN/TRAINER)
- `GET /api/stats/global` - Estadísticas globales (SUPER_ADMIN)

---

### Landing Page Personalizada

#### Funcionalidades:
- **Página de aterrizaje pública** por club:
  - Información del club (nombre, deporte, logo, colores)
  - Mensaje de bienvenida personalizado
  - Lista de características del club
  - Formulario de registro de atletas
  - Diseño personalizado con colores de marca
- **Gestión de contenido** (ADMIN):
  - Título y subtítulo
  - Descripción
  - Características (lista de beneficios)
  - Imágenes (hero, galería)
  - Testimonios
  - Estadísticas del club
  - Información de contacto
- **Subida de imágenes**:
  - Conversión a Base64
  - Almacenamiento en base de datos
  - Soporte para PNG, JPG, JPEG, GIF, WEBP, SVG
  - Límite de 5MB por imagen
- **Acceso público** por slug del club (sin autenticación)

#### Endpoints principales:
- `GET /api/landing/landing/<club_slug>` - Obtener landing page pública
- `GET /api/landing/landing/manage` - Obtener landing para edición
- `PUT /api/landing/landing/manage` - Crear/actualizar landing
- `DELETE /api/landing/landing/manage` - Eliminar landing
- `POST /api/landing/landing/upload-image` - Subir imagen

---

### Gestión de Clubes (Super Admin)

#### Funcionalidades:
- **CRUD completo de clubes**:
  - Crear club
  - Ver detalles del club
  - Actualizar información
  - Desactivar/Reactivar club
- **Configuración de club**:
  - Nombre y slug (URL-friendly)
  - Descripción y deporte
  - Colores de marca (color primario)
  - Logo del club
  - Mensaje de bienvenida
  - Mostrar/ocultar características
- **Gestión de suscripciones**:
  - Estado (ACTIVA, INACTIVA, TRIAL, EXPIRADA)
  - Tipo de plan (BASIC, FLEXIBLE)
  - Fecha de fin de suscripción
- **Gestión de permisos**:
  - Permisos por rol (ADMIN, TRAINER, ATHLETE)
  - Módulos accesibles por rol:
    - Dashboard
    - Grupos
    - Atletas
    - Usuarios
    - Entrenadores
    - Pagos
    - Asistencia
    - Tests
    - Planes de entrenamiento
    - Landing page
    - Permisos
- **Subida de logos**:
  - Conversión a Base64
  - Almacenamiento en base de datos
- **Visualización de estadísticas** por club:
  - Total de usuarios
  - Total de grupos
  - Total de atletas

#### Endpoints principales:
- `GET /api/clubs` - Listar clubes
- `GET /api/clubs/<id>` - Detalles de club
- `GET /api/clubs/public/<slug>` - Información pública de club
- `POST /api/clubs` - Crear club
- `PUT /api/clubs/<id>` - Actualizar club
- `DELETE /api/clubs/<id>` - Desactivar club
- `PATCH /api/clubs/<id>/reactivate` - Reactivar club
- `GET /api/clubs/<id>/permissions` - Obtener permisos del club
- `PUT /api/clubs/<id>/permissions` - Actualizar permisos
- `GET /api/clubs/my-permissions` - Mis permisos (usuario autenticado)
- `POST /api/clubs/upload-logo` - Subir logo

---

### Categorías

#### Funcionalidades:
- **Creación de categorías** por club (ej: Sub-15, Juvenil, Adulto)
- **Asociación a grupos** de entrenamiento
- **Activación/Desactivación** de categorías
- **Filtrado** por club

#### Endpoints principales:
- `GET /api/categories` - Listar categorías
- `POST /api/categories` - Crear categoría
- `DELETE /api/categories/<id>` - Desactivar categoría
- `PATCH /api/categories/<id>/reactivate` - Reactivar categoría

---

### Registro Público de Atletas

#### Funcionalidades:
- **Formulario de registro público** (sin autenticación):
  - Selección de club
  - Datos personales del atleta
  - Información de contacto
  - Datos del acudiente (opcional)
  - Información médica básica (opcional)
  - Información académica (opcional)
  - Foto de perfil (subida como Base64)
- **Validaciones**:
  - Número de identificación único por club
  - Email único en el sistema
  - Contraseña mínima de 6 caracteres
- **Estandarización automática** de datos:
  - Nombres propios (capitalización)
  - Teléfonos (limpieza de caracteres)
  - Emails (minúsculas)
  - Textos (normalización)
- **Confirmación de registro** con credenciales de acceso

#### Endpoints principales:
- `GET /api/registration/clubs` - Listar clubes disponibles para registro
- `POST /api/registration/upload-photo` - Subir foto de perfil (Base64)
- `POST /api/registration/register` - Registrar atleta

---

## Características Técnicas

### Seguridad
- Autenticación mediante JWT (JSON Web Tokens)
- Contraseñas hasheadas con bcrypt
- Validación de roles por endpoint
- Protección de rutas sensibles
- Validación de permisos por club

### Base de Datos
- Modelos relacionales con SQLAlchemy
- Soft deletes (desactivación lógica) en usuarios, grupos, clubes, categorías
- Relaciones:
  - Usuario → Atleta/Entrenador (uno a uno)
  - Club → Usuarios, Grupos, Categorías (uno a muchos)
  - Grupo ↔ Entrenadores, Atletas (muchos a muchos)
  - Atleta → Acudientes, Info Médica, Info Académica, Asistencia, Pagos, Tests (uno a muchos)
  - Plan de Entrenamiento → Ciclos → Sesiones → Ejercicios (jerárquico)

### Internacionalización
- Interfaz en español
- Formato de moneda en COP (pesos colombianos)
- Formato de fechas en español

### UI/UX
- Diseño responsive (móvil y escritorio)
- Temas de color personalizables por club
- Gráficos interactivos (Recharts)
- Notificaciones toast
- Navegación por roles
- Dashboard con métricas visuales

### Integración
- API RESTful con Flask
- Comunicación frontend-backend mediante servicios API
- Soporte para Docker y despliegue en producción
- Nginx como proxy inverso

---

## Resumen de Módulos por Rol

| Módulo | SUPER_ADMIN | ADMIN | TRAINER | ATHLETE |
|--------|:-----------:|:-----:|:--------:|:-------:|
| Gestión de Clubes | ✅ | ❌ | ❌ | ❌ |
| Gestión de Usuarios | ✅ | ✅ | ❌ | ❌ |
| Gestión de Atletas | ✅ | ✅ | ✅ | ❌ |
| Gestión de Grupos | ✅ | ✅ | ✅ | ❌ |
| Control de Asistencia | ✅ | ✅ | ✅ | 👁️ |
| Gestión de Pagos | ✅ | ✅ | ❌ | 👁️ |
| Tests y Evaluaciones | ✅ | ✅ | ✅ | 👁️ |
| Planes de Entrenamiento | ✅ | ✅ | ✅ | 👁️ |
| Dashboard | ✅ | ✅ | ✅ | ❌ |
| Landing Page | ✅ | ✅ | ❌ | ❌ |
| Permisos | ✅ | ✅ | ❌ | ❌ |

**Leyenda**: ✅ Acceso completo | 👁️ Solo consulta | ❌ Sin acceso

---

*Documento generado el 30 de junio de 2026*