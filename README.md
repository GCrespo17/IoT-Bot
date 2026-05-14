# IoT Telegram Bot

Bot de Telegram para controlar y consultar el estado de un sistema IoT basado en Arduino.

El bot permite enviar comandos desde Telegram para leer datos, encender o apagar un rele, consultar el estado del sistema y activar el modo automatico.

## Funcionalidades

- `/start`: muestra la lista de comandos disponibles.
- `/datos`: muestra el ultimo dato recibido desde Arduino.
- `/rele_on`: enciende el rele en modo manual.
- `/rele_off`: apaga el rele en modo manual.
- `/estado`: solicita el estado actual del sistema.
- `/auto`: reactiva el modo automatico.

## Requisitos

- Python 3.13 o superior.
- Un bot de Telegram creado con BotFather.
- Arduino conectado por puerto serial, excepto cuando se usa modo mock.

Dependencias principales:

- `python-telegram-bot`
- `pyserial`
- `python-dotenv`

## Configuracion

El proyecto usa un archivo `.env` para manejar la configuracion.

Crea un archivo `.env` en la raiz del proyecto con este contenido:

```env
TELEGRAM_BOT_TOKEN=tu_token_de_botfather
ARDUINO_PORT=COM3
ARDUINO_BAUD=9600
MOCK_ARDUINO=true
```

### Variables

`TELEGRAM_BOT_TOKEN`

Token del bot de Telegram generado por BotFather.

`ARDUINO_PORT`

Puerto serial donde esta conectado el Arduino.

Ejemplo en Windows:

```env
ARDUINO_PORT=COM3
```

Ejemplos en Linux:

```env
ARDUINO_PORT=/dev/ttyACM0
```

```env
ARDUINO_PORT=/dev/ttyUSB0
```

`ARDUINO_BAUD`

Velocidad de comunicacion serial. Por defecto se usa `9600`.

`MOCK_ARDUINO`

Permite probar el bot sin conectar un Arduino fisico.

Activa modo mock:

```env
MOCK_ARDUINO=true
```

Usa Arduino real:

```env
MOCK_ARDUINO=false
```

## Modo Mock

El modo mock permite probar el bot desde Telegram sin tener Arduino conectado.

Para activarlo:

```env
MOCK_ARDUINO=true
```

Cuando esta activo:

- El bot no intenta conectarse al puerto serial.
- Los comandos enviados al Arduino se imprimen en consola.
- `/datos` y `/estado` pueden responder con datos simulados.
- Se pueden probar los comandos principales desde Telegram.

Salida esperada al iniciar:

```text
Modo mock activado: Arduino no requerido.
Bot corriendo. Ctrl+C para detener.
```

Ejemplo de salida al usar comandos:

```text
[Mock Arduino] Comando recibido: 1
[Mock Arduino] Comando recibido: 0
[Mock Arduino] Comando recibido: S
[Mock Arduino] Comando recibido: A
```

## Ejecucion

Si usas `uv`:

```bash
uv run python main.py
```

Si usas Python directamente:

```bash
python main.py
```

## Prueba desde Telegram

Con el bot corriendo, abre el chat del bot en Telegram y envia:

```text
/start
```

Luego prueba:

```text
/datos
/rele_on
/rele_off
/estado
/auto
```

## Uso con Arduino Real

Cuando tengas el Arduino conectado, cambia el archivo `.env`:

```env
MOCK_ARDUINO=false
```

Configura el puerto correcto.

Windows:

```env
ARDUINO_PORT=COM3
```

Linux:

```env
ARDUINO_PORT=/dev/ttyACM0
```

Despues reinicia el bot.
