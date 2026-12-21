# Segunda memoria en Obsidian
Fecha de verificación documental: 18-12-2026. Obsidian almacena notas en una carpeta local denominada bóveda. Esta skill no necesita instalar plugins dentro de Obsidian, ni acceder a todo el vault. Confirmar ubicación, dueño y alcance.

## Inicializar
En el **equipo del usuario**, usar Python 3.14 actualizado recomendado (scripts compatibles con 3.11+). Si no está instalado, ofrecer la instalación oficial y pedir aprobación. En Windows, PowerShell: sustituir ruta y carpeta de la skill por valores reales. La ruta de la bóveda no tiene un valor predeterminado: cada usuario elige una ruta absoluta existente, incluida otra unidad o carpeta con espacios. Si tiene varias bóvedas, confirmar una sola para la memoria compartida.
```powershell
$vault = Read-Host "Ruta absoluta de la bóveda"
$script = "C:\ruta\ai-workspace-setup\scripts\workspace.py"
py -3 $script diagnose --vault $vault
py -3 $script init --vault $vault
# Solo tras ver el plan y autorizarlo:
py -3 $script init --vault $vault --apply
py -3 $script validate --vault $vault
```
En macOS/Linux llamar `python3 /ruta/.../workspace.py` con argumentos equivalentes; nunca ejecutar el ejemplo literal sin validar rutas. Se exige directorio existente con .obsidian. No se crea una bóveda inexistente. Crea solo AI-Memory y notas ausentes, conserva las existentes. Si hay memoria con otro nombre o en otra bóveda, no inicializar: usar la ruta existente mediante configuración manual/MCP adaptado con aprobación; script estándar limita a AI-Memory.
  
## Vincular clientes locales
Para cada cliente habilitado, ejecutar primero el modo plan; confirmar ruta y cambio exacto antes de aplicar. No ejecutar desde un contenedor remoto. No reemplazar una vinculación distinta ni tocar agentes.
```powershell
py -3 $script bind --vault $vault --client codex
py -3 $script bind --vault $vault --client claude-code
# Tras consentimiento explícito por cada cliente:
py -3 $script bind --vault $vault --client codex --apply
py -3 $script bind --vault $vault --client claude-code --apply
```
Vincula en instrucciones globales de usuario (CODEX_HOME/AGENTS.md o AGENTS.override.md activo, ~/.claude/CLAUDE.md). Los archivos ya existentes se preservan byte por byte y se crea respaldo al añadir el bloque. Verificar que en un proyecto distinto la nueva sesión lee MEMORY.md. El bloque no amplía permisos del sandbox; conceder únicamente acceso a AI-Memory mediante mecanismo del cliente si hace falta. Si se cargan instrucciones más específicas o hay límite, resolver manualmente sin relajar seguridad. Cerrar otras sesiones/editor al aplicar para evitar concurrencia. Para deshacer, con aprobación eliminar solo el bloque delimitado (o restaurar copia si no hubo cambios posteriores); no borrar la memoria. No usar copia antigua sobre nuevos cambios.

## MCP local de solo lectura incluido
`scripts/memory_mcp.py` sirve `memory_search` y `memory_read` vía stdio JSON-RPC, sin dependencias adicionales, sin red y sin escritura. Restringe a MEMORY.md y categorías 01–07 Markdown, excluye configuración, enlaces/junctions, traversal y archivos grandes; limita la consulta a 2.000 notas, aprox. 4 MiB de lectura y 10 resultados. No es un sandbox de sistema operativo: ejecutarlo como usuario de bajo privilegio, con carpeta solo lectura si posible, sin modificaciones concurrentes no confiables. Revisar el índice y contenido antes de compartir, pues las notas pueden incluir información privada. El script no comprueba sensibilidad semántica. La escritura se hace únicamente por cliente local autorizado y con aprobación; web/desktop vía este MCP **no pueden escribir**.

1. Guardar la carpeta de la skill en ubicación permanente y verificar intérprete absoluto de Python (`py -3 -c "import sys; print(sys.executable)"` en Windows).
2. Revisar el código y mostrar configuración, exigir confirmación. Usar nombre nuevo solo si no existe entrada equivalente. Ejemplo PowerShell (ajustar variables):
```powershell
$python = "C:\ruta\python.exe"
$server = "C:\ruta\ai-workspace-setup\scripts\memory_mcp.py"
codex mcp add obsidian-memory -- $python $server --vault $vault
claude mcp add --scope user --transport stdio obsidian-memory -- $python $server --vault $vault
```
3. Claude Desktop: abrir configuración de MCP local (Windows habitualmente %APPDATA%\Claude\claude_desktop_config.json; macOS ~/Library/Application Support/Claude/claude_desktop_config.json, verificar con interfaz). Tras respaldo y confirmación, combinar SOLO nueva entrada en mcpServers, conservar otras entradas y validar JSON. No reemplazar archivo completo. Ejemplo:
```json
{
  "mcpServers": {
    "obsidian-memory": {
      "command": "C:\\ruta\\python.exe",
      "args": ["C:\\ruta\\ai-workspace-setup\\scripts\\memory_mcp.py", "--vault", "RUTA_ABSOLUTA_DE_LA_BOVEDA_CONFIRMADA"]
    }
  }
}
```
Sustituir `RUTA_ABSOLUTA_DE_LA_BOVEDA_CONFIRMADA` por la ruta real elegida y escapar correctamente las barras invertidas si el sistema es Windows; no guardar el marcador literal. No imponer letra de unidad, nombre de bóveda ni carpeta personal.

4. ChatGPT Desktop (si el entorno local permite MCP): Settings > MCP servers > Add server > STDIO; introducir command y args equivalentes y verificar en sesión nueva. Si es ejecución en nube, no asumir que llega al disco.
5. En los clientes, comprobar listado de herramientas; invocar memory_read("MEMORY.md"). Para validar lectura cruzada comparar mismo índice y una nota autorizada, no revelar el contenido innecesariamente. Una lectura no demuestra escritura. El servidor implementa un subconjunto MCP stdio (inicialización, ping, tools/list, tools/call) probado a nivel protocolo; si el cliente exige características adicionales, dejar pendiente y usar SDK MCP/gateway aprobado. No crear falsos estados "conectado".

## ChatGPT Web: túnel privado, si disponible
No publicar la bóveda ni abrir puertos. La documentación OpenAI Secure MCP Tunnel permite un servidor stdio local mediante túnel saliente privado. Requiere acceso y permisos separados del workspace ChatGPT y organización Platform, aprobación de TI, cliente oficial tunnel-client, tunnel_id y clave de ejecución gestionada fuera del chat. Confirmar si la organización permite compartir esos datos y los costes/alcance. Solo si se aprueba, seguir guía oficial para crear un perfil local stdio apuntando a comando Python anterior (ruta absoluta y argumentos --vault, con quoting correcto del sistema); ejecutar doctor y run. No incrustar claves ni escribirlas en la bóveda. En ChatGPT Plugins > Add custom MCP server elegir Tunnel si se habilita, seleccionar perfil/túnel autorizado y probar lectura. Si falta permiso, no intentar túnel público o alternativo; informar estado pendiente.
  
## Claude Web/Cowork en la nube
Requiere conector remoto HTTPS aprobado por la organización, con autenticación y acceso mínimo, o túnel MCP de Anthropic si disponible en el plan/organización. El stdio incluido no es por sí solo servidor cloud; hace falta infraestructura gestionada que traduzca/proporcione el transporte remoto autenticado y controle acceso a los mismos archivos autorizados, o un mecanismo de sincronización/replicación permitido. Confirmar si la organización aporta tal servicio; no publicar ni sincronizar todo el vault por defecto. Configurar el conector en Connectors según instrucciones oficiales y probar lectura con el mismo índice. Si no existe esa infraestructura, ofrecer Codex local + Claude Code/Desktop como alternativa funcional sobre los mismos archivos; web queda pendiente. No prometer escritura remota.
  
## Calificación
- **Inicializada**: validación estructura correcta.
- **Vinculada**: bloque guardado o MCP registrado, todavía no prueba acceso.
- **Verificada local**: lectura real desde cada cliente objetivo.
- **Compartida**: ambos proveedores consultaron el mismo contenido actual.
- **Cloud pendiente**: no hay túnel/HTTPS autenticado disponible o no se ha probado.
  
Fuentes oficiales:
- https://help.obsidian.md/Files+and+folders/Manage+vaults
- https://developers.openai.com/codex/guides/agents-md
- https://developers.openai.com/codex/mcp
- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/mcp
- https://developers.openai.com/api/docs/guides/secure-mcp-tunnels
- https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
- https://support.claude.com/es/articles/11175166-introduccion-a-los-conectores-personalizados-con-mcp-remoto

## Compatibilidad MCP 1.1.0
El servidor stdio admite discovery sin handshake para MCP 2026-07-28: `server/discover`, versión en `params._meta["io.modelcontextprotocol/protocolVersion"]` y resultado final `resultType: complete`. Rechaza revisiones modernas desconocidas con -32022 y lista de versiones. Mantiene el handshake `initialize` de 2025-11-25 y revisiones anteriores compatibles (2025-06-18, 2025-03-26, 2024-11-05). No agrega servicios HTTP, sincronización ni escritura. Validar con el cliente real antes de afirmar interoperabilidad.
Fuente: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
