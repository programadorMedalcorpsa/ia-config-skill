# Detección y compatibilidad
Verificado documentalmente el 18-12-2026. Revalidar antes de aplicar pasos que cambien con versión/plan. No asumir que el cliente soporta algo por el nombre del modelo.

| Entorno activo | Cómo identificarlo | Acceso a memoria |
|---|---|---|
| ChatGPT Web | Metadatos del host o selector; herramientas/catálogo visibles | MCP privado mediante túnel OpenAI si disponible, o endpoint remoto autenticado autorizado; no rutas locales por defecto |
| ChatGPT Desktop | Verificar ejecución local o nube y configuración MCP del cliente | MCP stdio local si está disponible, o MCP remoto/túnel autorizado |
| Codex CLI / app local | Host explícito; `codex --version` confirma binario, selector de modelo del cliente confirma sesión | AGENTS.md global y acceso local permitido, MCP stdio |
| Codex cloud | Host y espacio remoto identificados; no confundir con máquina del usuario | MCP autorizado o montaje explícito; no E: local |
| Claude Chat web / Desktop | Host o selector de Claude; familia visible (Opus, Sonnet, Haiku, Fable u otra) | Conector remoto autorizado; Desktop permite además MCP stdio local según cliente |
| Claude Code / Code en Desktop | Host explícito; `claude --version`, `/model`, `/agents`, `/mcp` en sesión | CLAUDE.md global y acceso local autorizado, MCP stdio |
| Claude Cowork | Verificar si sesión local o nube y herramientas admitidas | local si realmente autorizado; en nube, conector remoto |

Claude Code admite alias de modelo y selección de sesión. Usar selector `/model` para determinar el modelo efectivo; valores del ambiente/configuración son indicios, no prueba del activo. La documentación de API enumera familias Opus, Sonnet, Haiku y Fable; no todos están disponibles para todos los planes, clientes o regiones. Usar IDs exactos únicamente cuando los exponga el cliente. Para OpenAI seguir su selector o metadatos, no una lista congelada ni equiparar ChatGPT a un único GPT.

## Distribución
- ChatGPT/Codex: instalar la skill como ZIP de una sola skill si el flujo de Skills del cliente lo admite. En Codex local también puede colocarse la carpeta completa en la ubicación de skills soportada por el cliente.
- Claude Code: extraer la carpeta `ai-workspace-setup` en `~/.claude/skills/` (o .claude/skills del proyecto) preservando SKILL.md y recursos. Invocar `/ai-workspace-setup`.
- Claude Chat/Desktop: si Skills personalizadas están habilitadas, cargar el ZIP (una carpeta con SKILL.md); si no se admiten scripts o no hay disco local, seguir pasos guiados en CLI. No afirmar que un ZIP concede acceso local.
- Si la instalación de la propia skill es necesaria, confirmar antes de cambiar archivos del usuario.

Fuentes oficiales:
- https://code.claude.com/docs/en/model-config
- https://platform.claude.com/docs/en/models/overview
- https://code.claude.com/docs/en/memory
- https://developers.openai.com/codex/guides/agents-md
- https://developers.openai.com/codex/mcp
- https://help.obsidian.md/Files+and+folders/Manage+vaults

## Python y arquitectura (21-12-2026)
Preferir Python 3.14.11 (o parche posterior verificado); CI prueba también 3.15.3. Scripts compatibles con 3.11+, pero evitar ramas o parches sin soporte: 3.11.18, 3.12.16 y 3.13.18 son referencias de seguridad publicadas en octubre; algunas ramas solo ofrecen código fuente, no instaladores oficiales nuevos. No compilar ni actualizar sin autorización. El diagnóstico es una comparación con la referencia de diciembre, no una certificación de seguridad ni una verificación en tiempo real. Para Graphify utilizar Python 3.14 aislado.
- En macOS, el diagnóstico distingue Apple Silicon nativo, proceso Intel bajo Rosetta, Intel físico y estado desconocido mediante platform y sysctl. Solo informa el proceso Python y el hardware observado; comprobar el cliente por separado.
- OpenAI anunció el fin del soporte oficial para ChatGPT Desktop, Codex CLI (incluido exec) y extensión IDE en Mac Intel el 15-01-2027. No significa que se desactiven las instalaciones existentes. Si el equipo es Apple Silicon y ejecuta un cliente Intel, recomendar versión nativa; en Intel, web para chat o equipo compatible; consultar TI. No afecta automáticamente a Claude.
Fuentes: https://blog.python.org/2026/12/python-3153-31411/ ; https://blog.python.org/2026/10/python-3152-31410-31318-31216-31118/ ; https://help.openai.com/en/articles/20001756-end-of-intel-mac-support-for-chatgpt-and-codex
