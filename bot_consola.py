"""
bot_consola.py — Simulador de Chatbot de Soporte Técnico Nivel 1
TPI — Organización Empresarial | TUP a Distancia | Comisión 25 | 2026
Alumno: Leonardo Emanuel Díaz

Ejecutar con: python bot_consola.py
Sin dependencias externas. Base de datos simulada en JSON.
"""

import json
import os
import datetime

# ─────────────────────────────────────────────
# BASE DE DATOS SIMULADA (en memoria / JSON)
# ─────────────────────────────────────────────

USUARIOS = {
    "1001": {"nombre": "Juan",    "apellido": "Pérez",      "sector": "Ventas"},
    "1002": {"nombre": "María",   "apellido": "Gómez",      "sector": "RRHH"},
    "1003": {"nombre": "Carlos",  "apellido": "Díaz",       "sector": "Sistemas"},
    "1004": {"nombre": "Laura",   "apellido": "Fernández",  "sector": "Administración"},
    "1005": {"nombre": "Martín",  "apellido": "López",      "sector": "Compras"},
    "1006": {"nombre": "Ana",     "apellido": "Rodríguez",  "sector": "Marketing"},
    "1007": {"nombre": "Diego",   "apellido": "Torres",     "sector": "Producción"},
}

BASE_CONOCIMIENTO = {
    "contraseña":  "Restablezca su contraseña desde el portal corporativo: https://portal.labelectrica.com/reset",
    "impresora":   "Verifique que la impresora esté encendida y conectada. Luego ejecute: Panel de Control → Dispositivos → Reinstalar impresora.",
    "internet":    "Reinicie el router desconectando el cable de alimentación 30 segundos. Si el problema persiste, verifique el cable de red.",
    "outlook":     "Cierre Outlook y ejecute: Panel de Control → Programas → Office → Reparar. Reinicie el equipo al finalizar.",
    "vpn":         "Verifique sus credenciales de acceso VPN. Si son correctas, desinstale y reinstale el cliente VPN corporativo.",
    "hardware":    "Reinicie el equipo y cierre las aplicaciones que no esté utilizando. Si el problema persiste, se generará un ticket.",
    "red":         "Verifique la conexión física del cable de red. Ejecute en CMD: ipconfig /release && ipconfig /renew",
}

CATEGORIAS = list(BASE_CONOCIMIENTO.keys())

TICKETS_FILE = "tickets.json"

# ─────────────────────────────────────────────
# GESTIÓN DE TICKETS (persistencia JSON)
# ─────────────────────────────────────────────

def cargar_tickets():
    if os.path.exists(TICKETS_FILE):
        with open(TICKETS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def guardar_tickets(tickets):
    with open(TICKETS_FILE, "w", encoding="utf-8") as f:
        json.dump(tickets, f, ensure_ascii=False, indent=2)

def crear_ticket(legajo, categoria, descripcion):
    tickets = cargar_tickets()
    ticket_id = len(tickets) + 1
    ticket = {
        "id": ticket_id,
        "legajo": legajo,
        "categoria": categoria.capitalize(),
        "descripcion": descripcion,
        "prioridad": "Alta" if categoria in ["contraseña", "vpn", "internet"] else "Media",
        "estado": "Abierto",
        "fecha": datetime.datetime.now().strftime("%d/%m/%Y %H:%M"),
    }
    tickets.append(ticket)
    guardar_tickets(tickets)
    return ticket_id

def consultar_ticket(ticket_id):
    tickets = cargar_tickets()
    for t in tickets:
        if t["id"] == ticket_id:
            return t
    return None

# ─────────────────────────────────────────────
# UTILIDADES DE INTERFAZ
# ─────────────────────────────────────────────

def bot(mensaje):
    print(f"\n  🤖 BOT: {mensaje}\n")

def separador():
    print("  " + "─" * 60)

def clasificar_incidente(descripcion):
    """Detecta la categoría del incidente por palabras clave."""
    desc = descripcion.lower()
    palabras_clave = {
        "contraseña":  ["contraseña", "password", "clave", "acceso", "login", "olvidé"],
        "impresora":   ["impresora", "imprimir", "imprime", "printer"],
        "internet":    ["internet", "conexión", "conectar", "wifi", "red", "navegar"],
        "outlook":     ["outlook", "correo", "email", "mail"],
        "vpn":         ["vpn", "remoto", "tunnel", "acceso remoto"],
        "hardware":    ["lento", "cuelga", "freezea", "tarda", "cpu", "memoria", "pantalla"],
        "red":         ["red", "lan", "switch", "cable", "ip", "ping"],
    }
    for categoria, palabras in palabras_clave.items():
        if any(p in desc for p in palabras):
            return categoria
    return None

# ─────────────────────────────────────────────
# MÁQUINA DE ESTADOS — FLUJO PRINCIPAL
# ─────────────────────────────────────────────

def ejecutar_bot():
    os.system("cls" if os.name == "nt" else "clear")
    print("\n" + "═" * 64)
    print("   TECHHELP BOT — Sistema de Soporte Técnico Nivel 1")
    print("   Lab Electrica | TPI Organización Empresarial 2026")
    print("═" * 64)

    estado = "INICIO"
    legajo = None
    usuario = None
    descripcion = None
    categoria = None

    # ── ESTADO: INICIO ──────────────────────────────────────────
    bot("¡Bienvenido al sistema de soporte técnico!\n  Por favor, ingrese su número de LEGAJO para continuar.")
    separador()

    # ── ESTADO: IDENTIFICACIÓN ──────────────────────────────────
    estado = "IDENTIFICACIÓN"
    intentos = 0
    while True:
        entrada = input("  👤 Usted: ").strip()

        # Camino infeliz: entrada vacía
        if not entrada:
            bot("⚠️  Debe ingresar un valor. Por favor, ingrese su número de legajo.")
            continue

        # Camino infeliz: legajo no numérico
        if not entrada.isdigit():
            intentos += 1
            bot(f"⚠️  Debe ingresar un número válido (solo dígitos). Intento {intentos}/3.")
            if intentos >= 3:
                bot("Se superó el límite de intentos. La sesión fue cerrada por seguridad.")
                return
            continue

        # Camino infeliz: legajo no existe
        if entrada not in USUARIOS:
            intentos += 1
            bot(f"⚠️  El legajo {entrada} no existe en el sistema. Verifique e intente nuevamente. Intento {intentos}/3.")
            if intentos >= 3:
                bot("Se superó el límite de intentos. Comuníquese con RRHH para verificar su legajo.")
                return
            continue

        # Identificación exitosa
        legajo = entrada
        usuario = USUARIOS[legajo]
        break

    # ── ESTADO: REGISTRO_INCIDENTE ──────────────────────────────
    estado = "REGISTRO_INCIDENTE"
    bot(f"✅ Bienvenido/a, {usuario['nombre']} {usuario['apellido']} — Sector: {usuario['sector']}.\n"
        f"  ¿En qué le podemos ayudar hoy?\n"
        f"  Describa el problema que está experimentando:")
    separador()

    intentos = 0
    while True:
        descripcion = input("  👤 Usted: ").strip()

        # Camino infeliz: descripción vacía
        if not descripcion:
            bot("⚠️  Debe ingresar una descripción del problema.")
            continue

        # Camino infeliz: descripción demasiado corta
        if len(descripcion) < 10:
            intentos += 1
            bot(f"⚠️  La descripción es demasiado corta (mínimo 10 caracteres). Intento {intentos}/3.\n"
                f"  Por favor, sea más específico para poder ayudarlo mejor.")
            if intentos >= 3:
                bot("No se pudo registrar el incidente correctamente. Intente nuevamente más tarde.")
                return
            continue
        break

    # ── ESTADO: CLASIFICACIÓN ───────────────────────────────────
    estado = "CLASIFICACIÓN"
    bot("🔍 Analizando su consulta...")
    categoria = clasificar_incidente(descripcion)

    if not categoria:
        # No se reconoció la categoría — mostrar menú
        bot("No pude identificar automáticamente la categoría del problema.\n"
            "  Por favor, seleccione una de las siguientes opciones:\n\n"
            + "\n".join([f"  [{i+1}] {c.capitalize()}" for i, c in enumerate(CATEGORIAS)])
            + "\n\n  Ingrese el número correspondiente:")
        separador()

        while True:
            sel = input("  👤 Usted: ").strip()
            if not sel.isdigit() or not (1 <= int(sel) <= len(CATEGORIAS)):
                bot(f"⚠️  Opción inválida. Ingrese un número del 1 al {len(CATEGORIAS)}.")
                continue
            categoria = CATEGORIAS[int(sel) - 1]
            break

    bot(f"📋 Incidente clasificado como: {categoria.upper()}")

    # ── ESTADO: CONSULTA_BC (Gateway 1) ─────────────────────────
    estado = "CONSULTA_BC"
    separador()

    if categoria in BASE_CONOCIMIENTO:
        solucion = BASE_CONOCIMIENTO[categoria]
        bot(f"✨ Encontré una solución en nuestra base de conocimiento:\n\n"
            f"  ➤ {solucion}\n\n"
            f"  ¿El problema fue RESUELTO con estos pasos? (si / no)")
        separador()

        # ── ESTADO: VALIDACIÓN_SOLUCIÓN (Gateway 2) ─────────────
        estado = "VALIDACIÓN_SOLUCIÓN"
        intentos = 0
        while True:
            respuesta = input("  👤 Usted: ").strip().lower()

            if respuesta in ["si", "sí", "s", "yes", "y"]:
                # ── ESTADO: CIERRE_AUTOMÁTICO ────────────────────
                estado = "CIERRE_AUTOMÁTICO"
                bot("✅ ¡Perfecto! El caso fue cerrado exitosamente.\n"
                    f"  Resumen: {usuario['nombre']} {usuario['apellido']} | Categoría: {categoria.capitalize()}\n"
                    "  ¡Que tenga un buen día! Para nuevas consultas, inicie el bot nuevamente.")
                separador()
                return

            elif respuesta in ["no", "n"]:
                # Solución no fue efectiva → generar ticket
                break

            else:
                intentos += 1
                bot(f"⚠️  Respuesta no reconocida. Por favor ingrese 'si' o 'no'. Intento {intentos}/3.")
                if intentos >= 3:
                    bot("No se pudo confirmar la resolución. Se generará un ticket automáticamente.")
                    break

    # ── ESTADO: GENERACIÓN_TICKET ────────────────────────────────
    estado = "GENERACIÓN_TICKET"
    ticket_id = crear_ticket(legajo, categoria, descripcion)

    bot(f"🎫 Se generó el ticket #{ticket_id:04d} correctamente.\n\n"
        f"  ╔══════════════════════════════════════╗\n"
        f"  ║  TICKET #{ticket_id:04d}                        ║\n"
        f"  ║  Usuario : {usuario['nombre']} {usuario['apellido']:<20} ║\n"
        f"  ║  Sector  : {usuario['sector']:<26} ║\n"
        f"  ║  Categoría: {categoria.capitalize():<24} ║\n"
        f"  ║  Estado  : Abierto                   ║\n"
        f"  ╚══════════════════════════════════════╝\n\n"
        "  Un técnico especializado revisará su caso y se comunicará\n"
        "  con usted a la brevedad por correo corporativo.\n"
        "  ¡Gracias por su paciencia!")
    separador()


# ─────────────────────────────────────────────
# MENÚ PRINCIPAL
# ─────────────────────────────────────────────

def menu_principal():
    while True:
        print("\n" + "═" * 64)
        print("   TECHHELP BOT — Menú Principal")
        print("═" * 64)
        print("  [1] Reportar un incidente")
        print("  [2] Consultar estado de un ticket")
        print("  [3] Salir")
        separador()

        opcion = input("  Seleccione una opción: ").strip()

        if opcion == "1":
            ejecutar_bot()

        elif opcion == "2":
            bot("Ingrese el número de ticket a consultar:")
            separador()
            entrada = input("  👤 Usted: ").strip()

            # Camino infeliz: no es número
            if not entrada.isdigit():
                bot("⚠️  El número de ticket debe ser un valor numérico válido.")
                continue

            ticket = consultar_ticket(int(entrada))

            if ticket:
                bot(f"📋 Información del Ticket #{ticket['id']:04d}:\n\n"
                    f"  • Usuario   : Legajo {ticket['legajo']}\n"
                    f"  • Categoría : {ticket['categoria']}\n"
                    f"  • Descripción: {ticket['descripcion']}\n"
                    f"  • Prioridad : {ticket['prioridad']}\n"
                    f"  • Estado    : {ticket['estado']}\n"
                    f"  • Fecha     : {ticket['fecha']}")
            else:
                # Camino infeliz: ticket inexistente
                bot(f"⚠️  No existe ningún ticket con el número {entrada}. Verifique el número e intente nuevamente.")

        elif opcion == "3":
            print("\n  Hasta pronto. ¡Que tenga un buen día!\n")
            break

        else:
            bot("⚠️  Opción no válida. Por favor ingrese 1, 2 o 3.")


if __name__ == "__main__":
    menu_principal()
