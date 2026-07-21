# Endpoint Detection Lab

Simulador benigno de telemetría y motor de detección para practicar Blue Team sin ejecutar malware.

## Eventos ficticios
- Inicios de sesión fallidos.
- Creación de procesos simulados.
- Cambios de archivos dentro de un directorio de laboratorio.
- Conexiones hacia dominios reservados como `.invalid`.

## Uso
```bash
python3 src/generate_events.py > data/events.jsonl
python3 src/detect.py data/events.jsonl
```
