import os
import serial
import time
import threading
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# ─── CONFIGURACIÓN ───────────────────────────────────────────
load_dotenv()
TOKEN= os.getenv("TELEGRAM_BOT_TOKEN")       #Token de BotFather
PUERTO = os.getenv("ARDUINO_PORT", "COM3")                #Puerto del arduino
BAUD= int(os.getenv("ARDUINO_BAUD", "9600"))
MOCK_ARDUINO = os.getenv("MOCK_ARDUINO", "false").lower() == "true"
# ─────────────────────────────────────────────────────────────

ultimo_reporte = "Sin datos aún."
arduino = None

def conectar_arduino():
    global arduino
    arduino = serial.Serial(PUERTO, BAUD, timeout=1)
    time.sleep(2)
    print("Arduino conectado.")

def leer_serial():
    """Hilo de fondo: actualiza ultimo_reporte con lo que llega del Arduino."""
    global ultimo_reporte
    while True:
        try:
            if arduino and arduino.in_waiting > 0:
                linea = arduino.readline().decode("utf-8", errors="ignore").strip()
                if linea:
                    ultimo_reporte = linea
                    print(f"[Serial]: {linea}")
        except Exception as e:
            print(f"Error serial: {e}")
            break

def enviar_comando(cmd: str):
    """Envía un comando al Arduino por serial."""
    if MOCK_ARDUINO:
        print(f"[Mock Arduino] Comando recibido: {cmd}")
        return
    if arduino and arduino.is_open:
        arduino.write((cmd + "\n").encode("utf-8"))
        time.sleep(0.3)  # Pequeña pausa para que Arduino responda

# ─── COMANDOS DEL BOT ────────────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = (
        "*Bot IoT - Lab Arduino*\n\n"
        "Comandos disponibles:\n"
        "/datos — Leer temperatura y humedad\n"
        "/rele\\_on — Encender el relé\n"
        "/rele\\_off — Apagar el relé\n"
        "/estado — Estado actual del sistema\n"
        "/auto — Activar modo automático\n"
    )
    await update.message.reply_text(texto, parse_mode="Markdown")

async def datos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Último dato:\n`{ultimo_reporte}`", parse_mode="Markdown")

async def rele_on(update: Update, context: ContextTypes.DEFAULT_TYPE):
    enviar_comando("1")
    time.sleep(0.5)
    await update.message.reply_text("Relé *ENCENDIDO* (modo manual activado)", parse_mode="Markdown")

async def rele_off(update: Update, context: ContextTypes.DEFAULT_TYPE):
    enviar_comando("0")
    time.sleep(0.5)
    await update.message.reply_text("Relé *APAGADO* (modo manual activado)", parse_mode="Markdown")

async def estado(update: Update, context: ContextTypes.DEFAULT_TYPE):
    enviar_comando("S")
    time.sleep(0.5)
    await update.message.reply_text(f"Estado:\n`{ultimo_reporte}`", parse_mode="Markdown")

async def auto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    enviar_comando("A")
    await update.message.reply_text("Modo *AUTOMÁTICO* reactivado", parse_mode="Markdown")


if __name__ == "__main__":

    if not TOKEN:
        raise RuntimeError("Falta TELEGRAM_BOT_TOKEN en el archivo .env")

    if MOCK_ARDUINO:
        print("Modo mock activado: Arduino no requerido.")
        ultimo_reporte = "MOCK: Temp=24.5C Humedad=52% Relé=OFF"
    else:
        conectar_arduino()
        hilo = threading.Thread(target=leer_serial, daemon=True)
        hilo.start()

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start",    start))
    app.add_handler(CommandHandler("datos",    datos))
    app.add_handler(CommandHandler("rele_on",  rele_on))
    app.add_handler(CommandHandler("rele_off", rele_off))
    app.add_handler(CommandHandler("estado",   estado))
    app.add_handler(CommandHandler("auto",     auto))

    print("Bot corriendo. Ctrl+C para detener.")
    app.run_polling()
