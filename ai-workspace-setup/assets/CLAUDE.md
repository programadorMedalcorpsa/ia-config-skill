# Reglas de Orquestación

- Tú eres el arquitecto principal (Sonnet). Planifica, decide y escribe el código final.
- **Delegación estricta:** Nunca leas múltiples archivos ni busques en todo el repositorio directamente en el hilo principal. Delega toda exploración, lectura de logs o búsqueda de referencias al subagente `Explore` (Haiku).
- Pide al subagente `Explore` respuestas breves y estructuradas para no saturar tu ventana de contexto.

## Aplicación de la orquestación

- Estas reglas se aplican al hilo principal de Claude Code, no al propio Explore ni a ChatGPT/Codex.
- Verifica que el hilo principal use Sonnet y que Explore use Haiku realmente; el nombre del agente no acredita su modelo. No cambies modelos ni agentes sin autorización.
- Si Explore no está disponible o no tiene Haiku confirmado, informa del bloqueo y solicita autorización para corregirlo. No sustituyas la exploración delegada por búsquedas directas de múltiples archivos.
- Explore debe recibir un objetivo acotado y devolver rutas, referencias, hallazgos relevantes y dudas en formato breve; no debe escribir código ni modificar archivos.
- El arquitecto puede consultar el archivo puntual que debe editar según las referencias entregadas, y conserva las decisiones, implementación, validación final y responsabilidades de seguridad.
