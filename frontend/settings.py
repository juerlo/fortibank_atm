"""Persistent settings and UI translations for the FortiBank ATM.

Settings are stored in a plain-text settings.txt file next to this module so
the secret admin menu can persist language, timezone, backend IP and admin PIN
across reboots.
"""
import os

SETTINGS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "settings.txt")

DEFAULTS = {
    "language": "es",
    "timezone": "America/Mexico_City",
    "backend_ip": "192.168.241.11",
    "admin_pin": "0000",
    "saver_timeout": "120",
    "screenoff_timeout": "0",
    "screen_on_time": "",
    "screen_off_time": "",
    "muted": "0",
    "resolution": "1024x600",
    "safe_left": "0",
    "safe_top": "0",
    "safe_right": "0",
    "safe_bottom": "0",
}

# key -> (Spanish, English)
TRANSLATIONS = {
    "ins_title": ("Deslice para seleccionar su tarjeta", "Swipe to select your card"),
    "ins_sub": ("(Deslice izquierda/derecha y presione una tarjeta)",
                "(Swipe left/right and press a card)"),
    "pin_title": ("Ingrese su NIP de 4 dígitos", "Enter your 4-digit PIN"),
    "menu_title": ("Seleccione una operación", "Select an operation"),
    "menu_withdraw": ("RETIRO DE EFECTIVO", "CASH WITHDRAWAL"),
    "menu_balance": ("CONSULTA DE SALDO", "BALANCE INQUIRY"),
    "menu_cancel": ("CANCELAR Y RETIRAR TARJETA", "CANCEL AND EJECT CARD"),
    "amt_title": ("Seleccione la cantidad a retirar", "Select withdrawal amount"),
    "amt_back": ("REGRESAR", "GO BACK"),
    "res_again": ("OTRO MOVIMIENTO", "ANOTHER TRANSACTION"),
    "res_eject": ("RETIRAR TARJETA", "EJECT CARD"),

    # Runtime (code-driven) strings
    "proc_withdraw": ("Procesando transacción segura...", "Processing secure transaction..."),
    "proc_balance": ("Consultando su saldo...", "Checking your balance..."),
    "timer": ("Tiempo restante: %ss", "Time remaining: %ss"),
    "iso_proc": ("[SYS] Conectando al Core Bancario (%s)...", "[SYS] Connecting to Banking Core (%s)..."),
    "disp_count": ("Contando billetes...", "Counting bills..."),
    "disp_count_sub": ("Por favor espere", "Please wait"),
    "disp_deliver": ("Entregando su dinero", "Dispensing your money"),
    "disp_take": ("Por favor, tome su efectivo", "Please take your cash"),
    "res_success": ("Operación Exitosa", "Operation Successful"),
    "res_declined": ("Operación Declinada", "Operation Declined"),
    "res_delivered": ("Dinero entregado", "Cash dispensed"),
    "res_balance": ("Saldo Disponible: $%s MXN", "Available Balance: $%s MXN"),
    "iso_traffic": ("Tráfico SASE Inspeccionado", "SASE Traffic Inspected"),

    # Card animation / transaction results
    "card_reading": ("Leyendo Tarjeta...", "Reading Card..."),
    "card_eject": ("Por favor, retire su tarjeta", "Please remove your card"),
    "declined": ("Transacción Declinada", "Transaction Declined"),
    "conn_error": ("Error de conexión ZTNA", "ZTNA connection error"),
    "out_of_service": ("Fuera de Servicio", "Out of Service"),
    "saver_hint": ("Toque la pantalla para continuar", "Touch the screen to continue"),

    # Screensaver / display configuration
    "admin_saver_btn": ("SALVAPANTALLAS", "SCREENSAVER"),
    "saver_cfg_title": ("Salvapantallas y Pantalla", "Screensaver & Display"),
    "saver_start_lbl": ("Iniciar salvapantallas:", "Start screensaver:"),
    "screenoff_lbl": ("Apagar pantalla:", "Turn screen off:"),
    "saver_off": ("No", "Off"),
    "saver_cfg_back": ("VOLVER", "BACK"),

    # Screen on/off schedule (time of day)
    "admin_time_btn": ("HORARIO PANTALLA", "SCREEN SCHEDULE"),
    "time_cfg_title": ("Horario de Pantalla", "Screen Schedule"),
    "time_on_lbl": ("Encender a las:", "Turn on at:"),
    "time_off_lbl": ("Apagar a las:", "Turn off at:"),
    "time_edit_on": ("EDITAR ENCENDIDO", "EDIT ON"),
    "time_edit_off": ("EDITAR APAGADO", "EDIT OFF"),
    "time_clear": ("DESACTIVAR", "DISABLE"),
    "time_saved": ("Hora guardada", "Time saved"),
    "time_cleared": ("Horario desactivado", "Schedule disabled"),
    "time_invalid": ("Hora inválida (HH:MM)", "Invalid time (HH:MM)"),
    "time_hint": ("Ingrese 4 dígitos HHMM", "Enter 4 digits HHMM"),
    "time_back": ("VOLVER", "BACK"),

    # Admin menu
    "admin_menu_title": ("Menú de Administración", "Administration Menu"),
    "admin_backend_lbl": ("Backend IP:", "Backend IP:"),
    "admin_frontend_ip": ("IP Frontend:", "Frontend IP:"),
    "admin_save_btn": ("GUARDAR", "SAVE"),
    "admin_change_pin": ("CAMBIAR NIP", "CHANGE PIN"),
    "admin_reset_balance": ("RESET SALDOS", "RESET BALANCES"),
    "admin_resetting": ("Reseteando saldos...", "Resetting balances..."),
    "admin_reset_ok": ("Saldos reseteados (%d tarjetas)", "Balances reset (%d cards)"),
    "admin_reset_fail": ("Error al resetear: %s", "Reset failed: %s"),
    "admin_mute_btn": ("SILENCIO", "MUTE"),
    "admin_muted": ("Sonido silenciado", "Sound muted"),
    "admin_unmuted": ("Sonido activado", "Sound on"),
    "resolution_lbl": ("Resolución:", "Resolution:"),
    "resolution_restart": ("Reiniciar para aplicar", "Restart to apply"),
    "admin_frame_btn": ("MARCO", "FRAME"),
    "frame_title": ("Ajuste de Marco", "Frame Adjustment"),
    "frame_hint": ("Mueva los bordes del área visible", "Move the visible-area edges"),
    "frame_left_m": ("Izq −", "Left −"),
    "frame_left_p": ("Izq +", "Left +"),
    "frame_right_m": ("Der −", "Right −"),
    "frame_right_p": ("Der +", "Right +"),
    "frame_top_m": ("Arr −", "Top −"),
    "frame_top_p": ("Arr +", "Top +"),
    "frame_bottom_m": ("Ab −", "Bottom −"),
    "frame_bottom_p": ("Ab +", "Bottom +"),
    "frame_reset": ("RESETEAR", "RESET"),
    "frame_back": ("VOLVER", "BACK"),
    "admin_poweroff": ("APAGAR", "POWER OFF"),
    "admin_reboot": ("REINICIAR", "REBOOT"),
    "admin_close": ("CERRAR", "CLOSE"),
    "admin_pin_clear": ("BORRAR", "CLEAR"),
    "admin_pin_enter": ("ENTRAR", "ENTER"),
    "admin_pin_cancel": ("CANCELAR", "CANCEL"),
    "admin_pin_verify_title": ("PIN de Administrador", "Administrator PIN"),
    "admin_pin_new_title": ("Nuevo PIN de 4 dígitos", "New 4-digit PIN"),
    "admin_pin_confirm_title": ("Confirme el nuevo PIN", "Confirm new PIN"),
    "admin_pin_mismatch": ("Los PIN no coinciden", "PINs do not match"),
    "admin_pin_incorrect": ("PIN incorrecto", "Incorrect PIN"),
    "admin_pin_incomplete": ("NIP incompleto", "Incomplete PIN"),
    "admin_ip_title": ("Configurar Backend IP", "Set Backend IP"),
    "admin_ip_invalid": ("IP inválida (0-255 por campo)", "Invalid IP (0-255 per field)"),
    "admin_ip_clear": ("BORRAR", "CLEAR"),
    "admin_ip_enter": ("ENTRAR", "ENTER"),
    "admin_ip_cancel": ("CANCELAR", "CANCEL"),
    "admin_test_btn": ("PROBAR", "TEST"),
    "admin_testing": ("Probando conexión...", "Testing connection..."),
    "admin_test_ok": ("✓ Conexión OK", "✓ Connection OK"),
    "admin_test_http": ("HTTP %s", "HTTP %s"),
    "admin_test_fail": ("Sin conexión (%s)", "No connection (%s)"),
}


def translate(lang, key):
    """Return the translated string for key (defaults to Spanish)."""
    entry = TRANSLATIONS.get(key)
    if entry is None:
        return key
    return entry[0] if lang == "es" else entry[1]


class Settings:
    """Load/save a simple key=value text file with app settings."""

    def __init__(self, path=SETTINGS_FILE):
        self.path = path
        self.data = dict(DEFAULTS)
        self.load()

    def load(self):
        if not os.path.exists(self.path):
            return
        with open(self.path, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                key = key.strip()
                if key in self.data:
                    self.data[key] = value.strip()

    def save(self):
        with open(self.path, "w", encoding="utf-8") as fh:
            fh.write("# FortiBank ATM settings (auto-generated)\n")
            for key in DEFAULTS:
                fh.write("{0}={1}\n".format(key, self.data[key]))

    def get(self, key, default=None):
        return self.data.get(key, DEFAULTS.get(key, default))

    def set(self, key, value, persist=True):
        self.data[key] = value
        if persist:
            self.save()

    @property
    def language(self):
        return self.data["language"]

    @property
    def timezone(self):
        return self.data["timezone"]

    @property
    def backend_ip(self):
        return self.data["backend_ip"]

    @property
    def admin_pin(self):
        return self.data["admin_pin"]

    @property
    def saver_timeout(self):
        try:
            return int(self.data.get("saver_timeout", DEFAULTS["saver_timeout"]))
        except (TypeError, ValueError):
            return int(DEFAULTS["saver_timeout"])

    @property
    def screenoff_timeout(self):
        try:
            return int(self.data.get("screenoff_timeout", DEFAULTS["screenoff_timeout"]))
        except (TypeError, ValueError):
            return int(DEFAULTS["screenoff_timeout"])

    @property
    def screen_on_time(self):
        return self.data.get("screen_on_time", DEFAULTS["screen_on_time"])

    @property
    def screen_off_time(self):
        return self.data.get("screen_off_time", DEFAULTS["screen_off_time"])

    def backend_url(self):
        return "http://{0}:8000/api/withdraw".format(self.data["backend_ip"])
