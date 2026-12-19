# Modelos, agentes y Ponytail
Fecha de verificación documental: 18-12-2026.
## Política de modelos
La elección es orientativa y debe respetar el catálogo del usuario, el presupuesto y las capacidades reales. Nunca cambiar el modelo, razonamiento, plan o permisos sin confirmación.
- Claude Haiku: exploración acotada, búsquedas, extracción y clasificación simple.
- Claude Sonnet: implementación, documentación, revisión y coordinación habitual.
- Claude Opus: razonamiento complejo, arquitectura, decisión crítica cuando sea necesario.
- Fable u otras familias: no asumir coste, disponibilidad ni superioridad; consultar catálogo vigente, evaluar para la tarea y pedir autorización antes de escalar.
- OpenAI: usar el modelo rápido/económico disponible para tareas simples y el modelo de razonamiento o coding adecuado para tareas complejas. No inventar equivalencias exactas entre proveedores.
- Para clientes distintos de Claude Code, preferir ejecución directa si delegar cuesta más que resolver; delegar solo si el host permite y usuario/configuración lo autorizan. Para Claude Code rige la delegación estricta siguiente. Consultar resultados breves y evitar cargar el mismo contexto varias veces.

## Reglas de orquestación del usuario (solo Claude Code)
Usar la plantilla [CLAUDE.md](../assets/CLAUDE.md) con las tres reglas originales y las condiciones de aplicación. El archivo estándar global es `~/.claude/CLAUDE.md` (Windows: `%USERPROFILE%\.claude\CLAUDE.md`), no `.claude.md`. Para ámbito de un proyecto usar su CLAUDE.md tras confirmación separada. No incluir estas reglas como instrucciones comunes de Obsidian ni en AGENTS.md.
- Confirmar Sonnet como modelo del hilo principal con el selector `/model`. Verificar Explore via `/agents` y su modelo efectivo vía `/tasks` si existe en la versión instalada. El Explore integrado puede heredar el modelo principal en versiones actuales; el usuario o proyecto puede definir Explore con `model: haiku`. Verificar overrides, selección por tarea y restricciones de modelos.
- Conservar el Explore personalizado existente si utiliza Haiku. Si no está disponible o usa otro modelo, proponer una corrección explícita para aprobación, sin sustituir agentes ni configurar modelos globalmente. No degradar la regla estricta a exploración desde el hilo principal.
- Para aplicar únicamente las reglas: desde la carpeta de esta skill en el equipo local, `py -3 scripts/workspace.py orchestrate` (Windows; `python3` en otros sistemas). Mostrar destino y plan; después de aprobación usar `orchestrate --apply`. El script conserva el contenido existente y crea respaldo si añade el bloque; si detecta reglas previas con título coincidente, informa y exige revisión, sin duplicarlas. No requiere inicializar la memoria.
- Validar en una sesión nueva, con una tarea no destructiva de exploración acotada: el hilo principal pide a Explore rutas y líneas relevantes en un resumen, verifica modelo Haiku, planifica y escribe el código final cuando corresponda. Si falla la prueba, informar y no afirmar que la delegación quedó configurada.

## Subagentes
Claude Code: consultar `/agents` y las definiciones en `~/.claude/agents`, `.claude/agents` y plugins activos cuando el acceso esté autorizado. Auditar nombres, roles, modelo/herencia, permisos y herramientas sin copiar secretos. Alias de modelos vigentes según la documentación; usar `inherit` si corresponde. No cambiar agentes existentes ni reescribir orquestador, hooks o memoria nativa. Proponer únicamente roles ausentes (explorador, ejecutor, revisor) si son útiles y solicitar aprobación para añadir cada rol con nombre no ocupado. Codex: usar sistema de subagentes disponible, verificar sus capacidades y configuración actual; no trasladar archivos de Claude de forma automática. Web/Desktop: no afirmar subagentes configurables si no están expuestos. Agentes simples no precisan reconsultar toda la memoria; pasar fragmento relevante autorizado al delegado. Un agente coordinador propone escrituras, ningún subagente las autoriza por sí mismo.

## Ponytail
Plugin tercero DietrichGebert/ponytail. Su objetivo es evitar complejidad de código y contexto; no garantiza un porcentaje de ahorro de tokens. Verificar en el menú/lista de plugins/hook y versión; detectar Node.js para hooks, nunca deducir que un archivo llamado ponytail implica activación. No instalarlo de nuevo si existe. Revisar código y procedencia de hooks, pedir aprobación antes de confiar en ellos, conservar reglas existentes. Las instrucciones de seguridad y calidad no se reducen.
Claude Code, en sesión interactiva, en dos pasos separados (si falta y se confirma):
```
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
```
Codex CLI local, comprobar `codex plugin --help` y la documentación de Ponytail; si la versión lo admite:
```sh
codex plugin marketplace add DietrichGebert/ponytail
codex plugin add ponytail@ponytail
```
Si `plugin add` no existe, usar UI `/plugins` para instalar desde el marketplace. Revisar `/hooks` y confiar explícitamente en hooks autorizados. Validar nueva sesión y estado; no instalar Node sin consentimiento. No tratar ChatGPT Web o Claude Chat como CLI.
Fuentes: https://github.com/DietrichGebert/ponytail/blob/main/INSTALL.md ; https://code.claude.com/docs/en/model-config ; https://code.claude.com/docs/en/sub-agents ; https://platform.claude.com/docs/en/models/overview
