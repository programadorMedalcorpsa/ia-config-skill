# Conectores
Verificado documentalmente 18-12-2026. Redescubrir nombres/endpoints y disponibilidad antes de instalar. No registrar tokens en la memoria, argumentos, logs ni configuración generada por esta skill.

| Servicio | Identidad / endpoint oficial |
|---|---|
| Atlassian (Jira, Confluence, según permisos) | Atlassian; https://mcp.atlassian.com/v2/mcp |
| Coda legado | Coda; https://coda.io/apis/mcp |
| Superhuman Docs (no Superhuman Mail, ni Google Docs) | Superhuman Docs; https://docs.superhuman.com/apis/mcp |

Coda pasó a Superhuman Docs. El proveedor mantiene por ahora conexiones anteriores y prevé retirar el MCP legado. Detectar ambos; no instalar el legado además de Docs sin una necesidad real confirmada. Mantener conexión existente y ofrecer migración independiente con aprobación. No eliminar ni renombrar MCP existentes. Asegurar que los tres componentes tengan un estado de diagnóstico.

## ChatGPT (web/escritorio)
Buscar por nombre exacto en Plugins, preferir las herramientas ya expuestas. Si existe catálogo, consultar disponibilidad y pedir consentimiento antes de sugerir/instalar. Si aparece el botón de instalación, el usuario completa OAuth y selecciona acceso limitado. Si bloqueado, administrar con el dueño del workspace. No inventar IDs ni instalar desde otra sesión.

## Claude Chat, Desktop, Cowork
Buscar el conector oficial en el directorio de conectores; Atlassian y Superhuman Docs tienen configuraciones oficiales. Para Coda legado, usar catálogo si existe o conector personalizado con URL oficial solo si necesario y aprobado. Confirmar conexión OAuth y alcance; las capacidades pueden depender de plan y políticas. Los conectores remotos de Desktop se ejecutan desde la nube de Claude.

## Claude Code (terminal de usuario)
Primero `claude mcp list` y `/mcp`; no imprimir tokens ni configurar un duplicado por distinto alias. Planificar los comandos faltantes, confirmar y ejecutar uno por uno; `--scope user` comparte la conexión entre proyectos, confirmar este alcance; usar local si se necesita limitarlo.
```sh
claude mcp add --scope user --transport http atlassian https://mcp.atlassian.com/v2/mcp
claude mcp add --scope user --transport http SuperhumanDocs https://docs.superhuman.com/apis/mcp
# Solo si se confirma una necesidad de legado:
claude mcp add --scope user --transport http Coda https://coda.io/apis/mcp
```
Autenticar en `/mcp` o mecanismo que indique el cliente. Si ya hay un v1 de Atlassian, proponer migración oficial (no ejecutarla automáticamente). Preferir plugin oficial si ya disponible.

## Codex CLI / Desktop
Preferir plugin oficial cuando se encuentre; de otro modo comprobar `codex mcp --help` y `codex mcp list`, después:
```sh
codex mcp add atlassian --url https://mcp.atlassian.com/v2/mcp
codex mcp add SuperhumanDocs --url https://docs.superhuman.com/apis/mcp
# Solo legado confirmado:
codex mcp add Coda --url https://coda.io/apis/mcp
```
Si el cliente lo requiere, usar `codex mcp login <nombre>` y completar OAuth (si la versión no soporta login seguir ayuda vigente). Evitar configurar simultáneamente plugin y MCP duplicado.
## Prueba
En cada conexión listar herramientas y usar una prueba no destructiva mínima, por ejemplo identidad propia mediante whoami/atlassianUserInfo o búsqueda restringida especificada por el usuario. No enumerar documentos privados para diagnosticar. Confirmar conexión solo con resultado exitoso; distinguir registro, auth pendiente, error admin/rate limit. No ejecutar pruebas en cuentas ajenas.
## Fuentes
- https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/
- https://support.atlassian.com/atlassian-ai-gateway/docs/how-to-upgrade-from-atlassian-mcp-v1-to-atlassian-mcp-v2/
- https://help.coda.io/hc/en-us/articles/44722661982989-Connect-to-the-Coda-MCP
- https://help.superhuman.com/hc/en-us/articles/46210076980365-Connect-to-the-Superhuman-Docs-MCP
- https://help.superhuman.com/hc/en-us/articles/46210093285773-What-s-changing-Coda-becomes-Superhuman-Docs
- https://claude.com/marketplace/connectors/superhuman-docs
- https://code.claude.com/docs/en/mcp
- https://developers.openai.com/codex/mcp
