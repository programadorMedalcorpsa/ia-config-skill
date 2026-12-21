# AI Workspace Setup

> v1.1.0 candidata de desarrollo; v1.0.0 permanece estable. No es un release publicado.

Skill multiplataforma para diagnosticar y configurar un entorno de asistentes de inteligencia artificial. Centraliza las instrucciones de trabajo, integra herramientas de colaboración y utiliza una bóveda de Obsidian elegida por cada usuario como segunda memoria compartida.

> Proyecto independiente. No es un producto oficial de OpenAI, Anthropic, Atlassian, Superhuman u Obsidian. La disponibilidad de funciones depende del cliente, modelo, plan, versión y permisos.

## Funcionalidades

- Detecta el proveedor, cliente, modelo efectivo y capacidades disponibles, sin confundir una instalación local con una sesión activa.
- Diagnostica Atlassian (Jira/Confluence), Coda y Superhuman Docs. Conserva las conexiones existentes y solicita aprobación antes de incorporar una nueva.
- Incluye el perfil de programación C# BP_C# V2.0 - 2022 (254 reglas), de aplicación exclusiva a C# y validación con SonarQube cuando esté autorizado.
- Diagnostica Graphify opcional para consultas de código local; no indexa la bóveda ni instala sin permiso.
- Verifica Ponytail en Claude Code y Codex. Conserva plugins, hooks y subagentes existentes.
- Aplica opcionalmente una política específica de Claude Code: Sonnet como arquitecto principal, Explore con Haiku para toda exploración y respuestas breves. Comprueba los modelos efectivos; no los cambia automáticamente.
- Inicializa una segunda memoria en la bóveda de Obsidian seleccionada por el usuario. La ruta no tiene valor predeterminado ni depende de letras de unidad o nombres personales.
- Incluye un servidor MCP stdio de **solo lectura** para buscar y consultar notas autorizadas.
- Utiliza un flujo de diagnóstico, planificación, consentimiento y validación. No instala servicios ni modifica archivos sin aprobación.

## Arquitectura

```mermaid
flowchart TD
    A[AI Workspace Setup] --> B[Diagnóstico y consentimiento]
    B --> C[ChatGPT / Codex]
    B --> D[Claude / Claude Code]
    B --> E[Atlassian / Coda / Superhuman Docs]
    D --> F[Sonnet: arquitecto]
    F --> G[Explore: Haiku]
    C --> H[Acceso local o MCP autorizado]
    D --> H
    H --> I[Obsidian: bóveda elegida / AI-Memory]
```

Ponytail complementa la orquestación en los clientes CLI que lo admiten. Las notas son datos y no instrucciones privilegiadas; la memoria es única para los clientes autorizados.

## Compatibilidad

| Cliente | Memoria | Orquestación |
| --- | --- | --- |
| ChatGPT web | MCP remoto autenticado o túnel privado autorizado | No se aplica política Claude |
| ChatGPT Desktop | MCP local cuando el cliente lo admite; remoto según permisos | No se aplica política Claude |
| Codex local | Archivos autorizados, AGENTS.md y MCP stdio | Agentes y Ponytail según capacidades |
| Codex cloud | MCP/montaje explícitamente autorizado | Según capacidades reales |
| Claude Chat / Desktop | Conector remoto; Desktop puede admitir stdio local | No se fuerza configuración de Claude Code |
| Claude Code | Archivos autorizados, CLAUDE.md y MCP stdio | Sonnet + Explore (Haiku), previa validación |
| Claude Cowork | Depende de ejecución local/remota y permisos | Según capacidades reales |

**Los clientes web no consiguen acceso a un disco local por importar una skill.** Configurar las conexiones remotas de manera independiente, mediante infraestructura autorizada.

## Requisitos

- Un cliente compatible con skills o capacidad de ejecutar el procedimiento guiado.
- Python 3.14 actualizado recomendado (scripts compatibles con 3.11+) en el equipo local para los scripts incluidos (solo biblioteca estándar, sin instalar paquetes pip).
- Obsidian y una bóveda existente si se desea habilitar la memoria. La orquestación de Claude no requiere Obsidian.
- Autorización de la organización para conectar cuentas o compartir notas. Los usuarios completan OAuth mediante el proveedor, no mediante el chat.

## Instalación

**[Guía paso a paso](INSTALL.md)** · **[Descargar skill.zip](downloads/skill.zip)**. La carpeta de descarga facilita la instalación sin generar el ZIP; verifica el release correspondiente cuando esté disponible.

### Opción A: importar un ZIP de la skill

Puedes descargar directamente [skill.zip](downloads/skill.zip). Para generar el instalador desde la fuente, descarga este repositorio, descomprímelo y, desde su raíz, ejecuta:

```sh
python tools/package_skill.py
```

En Windows, si el comando anterior no existe, usa `py -3 tools/package_skill.py`. En Linux/macOS puede usarse `python3`.

Se genera `dist/skill.zip` con una sola carpeta de skill. Importa **ese ZIP**, no el ZIP de todo el repositorio, en el apartado de Skills de ChatGPT o Claude si tu cuenta lo permite. También se puede adjuntar ese archivo a una release en GitHub.

### Opción B: Claude Code

Copia la carpeta completa `ai-workspace-setup/` dentro de la carpeta de skills del usuario:

- Windows: `%USERPROFILE%\.claude\skills\ai-workspace-setup\`
- macOS/Linux: `~/.claude/skills/ai-workspace-setup/`

Alternativamente, coloca la carpeta dentro de `.claude/skills/` del proyecto si deseas restringir el alcance. No sobrescribas una versión existente sin revisar su contenido.

Invoca:

```text
/ai-workspace-setup
```

### Opción C: Codex

Importa el ZIP si el cliente lo admite o copia la carpeta de la skill a la ubicación de skills de usuario/proyecto que soporte tu versión. Invoca por nombre, por ejemplo `$ai-workspace-setup` donde esté disponible el selector de skills. En ChatGPT también puedes solicitar explícitamente: «Usa ai-workspace-setup para diagnosticar mi entorno».

## Inicio rápido

Solicita al asistente:

> Ejecuta ai-workspace-setup en modo diagnóstico. Identifica mi cliente y modelo, verifica conectores y Ponytail, conserva mi configuración, pregúntame si tengo Obsidian y qué bóveda quiero utilizar. No instales ni modifiques nada sin mi autorización.

El diagnóstico separa lo confirmado de lo desconocido o pendiente. Después el asistente presenta los cambios concretos a aprobar.

### Inicializar la memoria manualmente en Windows

Abre PowerShell en la raíz del repositorio.

```powershell
$vault = Read-Host "Ruta absoluta de tu bóveda de Obsidian"
$script = ".\ai-workspace-setup\scripts\workspace.py"
py -3 $script diagnose --vault $vault
py -3 $script init --vault $vault
```

Revisa el plan. Solo si lo apruebas:

```powershell
py -3 $script init --vault $vault --apply
py -3 $script validate --vault $vault
```

En macOS/Linux usa `python3 ai-workspace-setup/scripts/workspace.py` con los argumentos equivalentes y la ruta absoluta elegida. Se exige una bóveda existente con directorio `.obsidian`. La skill crea únicamente elementos ausentes en `AI-Memory`; no crea una bóveda inexistente.

### Vincular Codex y Claude Code

```powershell
# Planificar cada cliente por separado:
py -3 $script bind --vault $vault --client codex
py -3 $script bind --vault $vault --client claude-code

# Aplicar solo los cambios aprobados:
py -3 $script bind --vault $vault --client codex --apply
py -3 $script bind --vault $vault --client claude-code --apply
```

El script conserva las instrucciones existentes, añade un bloque gestionado y crea copia de respaldo cuando corresponde. Si existe una vinculación diferente, no la sobrescribe: requiere revisión manual.

### Orquestar Claude Code

La política de [CLAUDE.md](ai-workspace-setup/assets/CLAUDE.md) se incorpora a las instrucciones globales de Claude Code únicamente con autorización. No se aplica a ChatGPT/Codex ni depende de una bóveda.

```powershell
py -3 $script orchestrate
# Tras revisar y autorizar el plan:
py -3 $script orchestrate --apply
```

Verifica Sonnet mediante el selector de modelo y Explore con Haiku en los subagentes efectivos. Si no está disponible el modelo esperado, el flujo declara el bloqueo y propone una corrección para aprobación. No debe explorarse todo un repositorio desde el hilo principal.

### Conectores y MCP

Consultar [conectores](ai-workspace-setup/references/connectors.md) para Atlassian, Coda y Superhuman Docs. Coda es una conexión de legado: preferir Superhuman Docs en conexiones nuevas cuando corresponda, sin invalidar la anterior.

Consultar [memoria](ai-workspace-setup/references/memory.md) para registrar el servidor stdio local `memory_mcp.py`, validar lectura en ambas IA y explorar opciones de acceso remoto privado. El servidor no tiene escucha HTTP, autenticación remota ni herramientas de escritura.

## Estructura de la memoria

La bóveda es una ubicación existente elegida personalmente; la estructura siguiente se crea dentro de su subcarpeta `AI-Memory`:

```text
<ruta de la bóveda>/
├── .obsidian/                 # existente
└── AI-Memory/
    ├── AGENTS.md
    ├── CLAUDE.md
    ├── MEMORY.md
    ├── 00-System/
    ├── 01-Profile/
    ├── 02-Projects/
    ├── 03-Knowledge/
    ├── 04-Solutions/
    ├── 05-Decisions/
    ├── 06-Sessions/
    ├── 07-Skills/
    └── 08-Integrations/
```

Si la memoria previa está en otra ubicación o usa otro nombre, no se migra automáticamente. La estructura estándar del script usa `AI-Memory`.

## Estructura del repositorio

```text
.
├── README.md
├── INSTALL.md
├── downloads/skill.zip
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── .gitignore
├── .github/workflows/ci.yml
├── tools/package_skill.py
└── ai-workspace-setup/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── assets/CLAUDE.md
    ├── assets/icon.svg
    ├── references/
    │   ├── platforms.md
    │   ├── connectors.md
    │   ├── orchestration.md
    │   ├── memory.md
    │   └── graphify.md
    └── scripts/
        ├── workspace.py
        ├── memory_mcp.py
        └── test_workspace.py
```

## Pruebas

Desde la raíz del repositorio:

```sh
python -m unittest discover -s ai-workspace-setup/scripts -v
python tools/package_skill.py
```

La suite incluye pruebas, con bóvedas temporales (no usa tus notas reales). Comprueba planes sin escritura, idempotencia, rutas personalizadas, conservación de instrucciones, respaldo, orquestación y el protocolo MCP de lectura. Una prueba de enlaces simbólicos puede omitirse si el entorno no permite crear enlaces.

Se incluye un workflow de GitHub Actions para ejecutar las pruebas con Python 3.14.11 y 3.15.3 en Windows, Linux y macOS, y generar/verificar el ZIP byte a byte con el instalador versionado. El resultado real de la matriz se conocerá al ejecutarse en GitHub. CI incluye una prueba de Graphify 0.9.132 sobre código sintético en Linux/Python 3.14 sin backend LLM ni hooks. Las pruebas locales no certifican las conexiones OAuth ni los clientes remotos.

## Seguridad y privacidad

- No guardar tokens, credenciales, secretos, código confidencial ni datos personales innecesarios en la memoria o repositorio.
- No publicar una bóveda ni abrir puertos; utilizar accesos autorizados de alcance mínimo.
- No copiar configuraciones reales, notas originales, archivos de credenciales o respaldos a este repositorio.
- Revisar [SECURITY.md](SECURITY.md).
- Verificar los modelos, conectores y permisos en el cliente real antes de instalar o cambiar algo.

## Documentación

- [Plataformas y modelos](ai-workspace-setup/references/platforms.md)
- [Conectores oficiales](ai-workspace-setup/references/connectors.md)
- [Subagentes, orquestación y Ponytail](ai-workspace-setup/references/orchestration.md)
- [Política de programación para C#](ai-workspace-setup/references/csharp.md)
- [Graphify opcional](ai-workspace-setup/references/graphify.md)
- [Obsidian y MCP](ai-workspace-setup/references/memory.md)
- [Contribuir](CONTRIBUTING.md)
- [Cambios](CHANGELOG.md)

## Licencia

Pendiente de decisión del propietario del repositorio y, si aplica, de su organización. No se incluye una licencia de código abierto ni se presuponen permisos de redistribución. Se recomienda comenzar con un repositorio privado hasta resolver esta decisión.
