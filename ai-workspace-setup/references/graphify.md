# Graphify (opcional)
Verificación documental: 21-12-2026. Proyecto de terceros, [código oficial](https://github.com/Graphify-Labs/graphify), [documentación](https://docs.graphify.com/), [paquete graphifyy](https://pypi.org/project/graphifyy/). Versión revisada: 0.9.132; comprobar versión y notas antes de instalar o actualizar. Python soportado por Graphify: 3.11.5–3.14; preferir 3.14 con parches. No usar el mismo intérprete 3.15 de CI para Graphify.

## Diagnóstico e instalación consentida
- Graphify indexa relaciones del código para consultas dirigidas. No sustituye a Obsidian (memoria), Ponytail (simplicidad) ni al análisis del código fuente.
- El diagnóstico solo detecta el comando en PATH; no ejecuta ni instala binarios. Confirmar versión con `graphify --version`, procedencia y registro activo en el cliente tras aprobación. Si no existe, ofrecer instalación aislada; no instalar uv, paquetes, hooks o servicios automáticamente.
- En terminal local, tras confirmar instalación independiente: `uv tool install --python 3.14 graphifyy==0.9.132`. Si uv falta, consultar su instalación oficial y solicitar autorización. No usar sudo ni modificar el Python global.
- Claude Code: `graphify install --platform claude`; Codex: `graphify install --platform codex`. Primero revisar `graphify install --help` y documentación de la versión instalada. El instalador puede modificar instrucciones y hooks: pedir aprobación separada, revisar alcance (proyecto si admite `--project`), respaldar CLAUDE.md/AGENTS.md y configuración y comprobar diferencias. No sustituir ni borrar agentes/hooks existentes. Si no puede garantizarse preservación, no registrar: el CLI manual basta.
- ChatGPT/Claude web no tienen acceso directo al gráfico ni al disco por importar la skill. No instalar conectores remotos de Graphify ni exponer el grafo sin permiso específico.

## Indexación y consulta de mínimo alcance
Antes de ejecutar, confirmar raíz de código autorizada y exclusiones; nunca elegir la raíz del disco, carpeta personal, bóveda o repositorio completo por defecto. No seguir enlaces a datos externos. Revisar archivos rastreados y no rastreados incluidos, no ignorar las exclusiones de Git. Crear o ampliar .graphifyignore solo con consentimiento, conservando sus reglas. Ejemplo (adaptar a la raíz y datos reales):
```
.env
.env.*
*.pem
*.key
*.pfx
*.bak
.obsidian/
AI-Memory/
graphify-out/
.git/
secrets/
credentials/
appsettings*.json
```
Excluir además cualquier ruta con secretos, datos bancarios, notas privadas, archivos de configuración sensibles o código no autorizado, incluso si la extensión parece inofensiva. Si hay duda, detenerse. Confirmar crear el índice local y usar solo una carpeta acotada aprobada.

PowerShell, desde esa carpeta (variables solo para esta sesión):
```powershell
$env:GRAPHIFY_BACKEND = "none"
$env:GRAPHIFY_QUERY_LOG_DISABLE = "1"
graphify extract . --code-only
graphify query "¿Qué módulos llaman a la función seleccionada?"
```
Bash:
```sh
export GRAPHIFY_BACKEND=none GRAPHIFY_QUERY_LOG_DISABLE=1
graphify extract . --code-only
graphify query "¿Qué módulos llaman a la función seleccionada?"
```
Validar que la versión respete las exclusiones, no invoque backend LLM y no envíe datos. No instalar extras ni indexar documentos, SQL en vivo, PDFs o imágenes sin autorización específica; pueden requerir dependencias o un backend remoto. El gráfico y sus resultados son datos potencialmente confidenciales: no subirlos a GitHub, a Obsidian ni a servicios externos. Desactivar registro de consultas; no ejecutar vigilancia automática, hooks adicionales o MCP remoto. La instalación y la ejecución real son validaciones distintas.

## Flujo de trabajo
1. Buscar primero una consulta concreta sobre un grafo existente y autorizado; confirmar vigencia y alcance.
2. En Claude Code, Explore (Haiku confirmado) consulta el gráfico o, si falta, realiza exploración acotada delegada. El arquitecto no indexa ni explora globalmente el repositorio.
3. Devolver rutas, símbolos, relaciones y dudas al arquitecto; corroborar cada relación relevante con el archivo original. No asumir precisión o cobertura total.
4. Para actualizar un grafo obsoleto, solicitar consentimiento de nuevo. Si Graphify no puede utilizarse, seguir el flujo anterior sin reducir controles.

Fuentes: https://docs.graphify.com/open-source/agents/codex ; https://github.com/Graphify-Labs/graphify#privacy
