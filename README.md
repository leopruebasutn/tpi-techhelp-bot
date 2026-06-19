# TechHelp Bot — Simulador de Soporte Técnico Nivel 1

**TPI — Organización Empresarial | TUP a Distancia | Comisión 25 | 2026**  
Alumno: Leonardo Emanuel Díaz

---

## Descripción

Chatbot de consola que automatiza el proceso de soporte técnico nivel 1 de **Lab Electrica**.  
Implementa la lógica definida en el modelo BPMN 2.0, incluyendo dos gateways de decisión,
máquina de estados, base de conocimiento y gestión de tickets.

---

## Estructura del repositorio

```
tpi-techhelp-bot/
├── bot_consola.py      # Código principal del chatbot (sin dependencias externas)
├── bd_soporte.xlsx     # Base de datos simulada (Usuarios, Tickets, BaseConocimiento, Estados)
├── tickets.json        # Generado automáticamente al ejecutar el bot
├── As-Is.png           # Diagrama BPMN proceso actual
├── To-Be.png           # Diagrama BPMN proceso optimizado
└── README.md           # Este archivo
```

---

## Requisitos

- Python 3.8 o superior
- Sin dependencias externas (solo librería estándar: `json`, `os`, `datetime`)

---

## Cómo ejecutar

```bash
# Clonar el repositorio
git clone https://github.com/leopruebasutn/tpi-techhelp-bot.git
cd tpi-techhelp-bot

# Ejecutar el bot
python bot_consola.py
```

---

## Funcionalidades

| Funcionalidad | Descripción |
|---|---|
| Identificación de usuario | Valida el legajo contra la base de datos de empleados |
| Registro de incidente | Captura y valida la descripción del problema |
| Clasificación automática | Detecta la categoría por palabras clave |
| Gateway 1 — Base de conocimiento | Busca solución automática según categoría |
| Gateway 2 — Confirmación | Verifica si la solución resolvió el problema |
| Cierre automático | Cierra el caso sin intervención técnica |
| Generación de ticket | Crea y persiste el ticket si no se resuelve |
| Consulta de ticket | Permite consultar el estado de un ticket por ID |

---

## Legajos de prueba

| Legajo | Nombre | Sector |
|---|---|---|
| 1001 | Juan Pérez | Ventas |
| 1002 | María Gómez | RRHH |
| 1003 | Carlos Díaz | Sistemas |
| 1004 | Laura Fernández | Administración |
| 1005 | Martín López | Compras |
| 1006 | Ana Rodríguez | Marketing |
| 1007 | Diego Torres | Producción |

---

## Flujo del proceso (BPMN TO-BE)

```
INICIO
  └─→ IDENTIFICACIÓN (valida legajo)
        └─→ REGISTRO_INCIDENTE (descripción del problema)
              └─→ CLASIFICACIÓN (por palabras clave o menú)
                    └─→ CONSULTA_BC ── Gateway 1: ¿Existe solución?
                          ├── SÍ → Mostrar solución
                          │         └─→ VALIDACIÓN_SOLUCIÓN ── Gateway 2: ¿Resuelto?
                          │                   ├── SÍ → CIERRE_AUTOMÁTICO
                          │                   └── NO → GENERACIÓN_TICKET → FIN
                          └── NO → GENERACIÓN_TICKET → FIN
```

---

## Manejo de errores (Camino Infeliz)

| Error | Acción del sistema |
|---|---|
| Legajo no numérico | Rechaza el dato, solicita reingreso |
| Legajo inexistente | Informa error, hasta 3 intentos |
| Descripción vacía | Solicita reingreso |
| Descripción < 10 caracteres | Solicita descripción más detallada |
| Categoría no reconocida | Muestra menú de selección manual |
| Ticket ID inexistente | Informa que no existe, solicita verificar número |

---

## Herramientas utilizadas

- **Python 3** — Lenguaje de programación
- **JSON** — Persistencia de tickets (`tickets.json`)
- **Claude (Anthropic)** — Asistencia en diseño y documentación
- **GitHub Desktop** — Control de versiones

---

## Licencia

Proyecto académico — TUP a Distancia UTN 2026. Uso educativo.
