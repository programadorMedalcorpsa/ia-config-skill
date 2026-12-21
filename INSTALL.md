# Instalar AI Workspace Setup desde GitHub

**Estable:** v1.0.0; **candidata:** v1.1.0 solo para revisión. El ZIP de esta rama está en [downloads/skill.zip](downloads/skill.zip). Para uso general, descargar la versión aprobada desde Releases; no instalar una candidata en producción.

> Repositorio: https://github.com/programadorMedalcorpsa/ia-config-skill. Si es privado, inicia sesión y solicita acceso al propietario. Verifica qué release está disponible; el instalador también está en la carpeta `downloads/` del repositorio.

## 1. Preparación (solo el administrador del repositorio)

1. Verifica que el código fuente y `downloads/skill.zip` estén publicados en la rama aprobada.
2. En la raíz del repositorio, ejecuta:

   ```powershell
   py -3 tools/package_skill.py
   ```

   En macOS/Linux: `python3 tools/package_skill.py`. Esto crea `dist/skill.zip`. También puedes usar el `skill.zip` verificado que acompaña esta guía si corresponde exactamente a la versión publicada.
3. En GitHub, abre **Releases > Draft a new release**.
4. Crea el tag `v1.0.0` apuntando a la versión revisada de tu código (habitualmente `main`).
5. Escribe el título **AI Workspace Setup v1.0.0** y describe los cambios.
6. Adjunta `dist/skill.zip` (o la copia equivalente) como asset. **No uses los archivos automáticos Source code (zip) o Source code (tar.gz)** para importar la skill en ChatGPT o Claude Web: contienen todo el repositorio.
7. Publica el release y comparte su URL con tus compañeros:

   ```text
   https://github.com/programadorMedalcorpsa/ia-config-skill/releases/tag/v1.0.0
   ```

   Para indicar la última versión publicada, utiliza la página `/releases/latest`. Si el repositorio es privado, la descarga requiere acceso.
8. Comparte la guía [INSTALL.md](INSTALL.md) con tus compañeros.

## 2. ChatGPT Web o aplicación con Skills habilitadas

1. Abre el repositorio de GitHub o su release autorizado, si existe.
2. En **Assets**, descarga **skill.zip**. Si aún no se ha publicado el release, descarga [downloads/skill.zip](downloads/skill.zip) desde el repositorio. No lo descomprimas.
3. Inicia sesión en ChatGPT con tu cuenta de trabajo.
4. Abre **Complementos (Plugins) > Habilidades (Skills)** en la barra lateral/directorio de complementos.
5. Selecciona **Añadir > Subir desde tu ordenador**. Elige el archivo `skill.zip`.
6. Revisa el contenido, confirma la instalación y comprueba que aparezca una skill llamada **AI Workspace Setup** en Instaladas.
7. Inicia una conversación y escribe:

   ```text
   @ai-workspace-setup
   ```

   Si no aparece como selector, escribe «Usa la skill ai-workspace-setup para diagnosticar mi entorno».
8. Si no aparece la opción de carga, consulta las políticas de tu plan/workspace; pide al administrador habilitarla o comparte la skill mediante **Skills > Compartir** desde una cuenta autorizada. No intentes eludir restricciones de la organización.

La importación ZIP instala una copia. ChatGPT Web no instala automáticamente desde una URL de GitHub mediante el flujo documentado ni queda sincronizado con el repositorio. Para actualizar, consulta el nuevo release e importa la versión aprobada, evitando duplicados. En un workspace común, el propietario puede compartir la skill instalada para simplificar la distribución.

## 3. Claude Web / Desktop (Skills personalizadas)

1. Descarga el mismo `skill.zip` desde **Assets** del release de GitHub o [downloads/skill.zip](downloads/skill.zip) si no hay release disponible.
2. Abre [Claude](https://claude.ai/) con la cuenta de trabajo.
3. Comprueba que la ejecución de código y Skills personalizadas estén habilitadas y permitidas por la organización.
4. Abre **Complementos (Plugins) > Agregar > Cargar complemento**. En interfaces anteriores, utiliza **Personalizar (Customize) > Habilidades (Skills) > + > Cargar una habilidad**.
5. Selecciona `skill.zip` sin extraerlo. Comprueba que **ai-workspace-setup** esté disponible y habilitada.
6. En Claude solicita:

   ```text
   Usa la skill ai-workspace-setup para diagnosticar y configurar mi entorno.
   ```

7. Ejecuta primero el diagnóstico sin cambios y revisa las solicitudes de autorización.

Si la carga está deshabilitada, solicita autorización al administrador. Una skill cargada en Claude Web no otorga acceso al disco local. Cuando tu versión de Claude Code sincronice skills habilitadas desde claude.ai, comprueba primero `/skills` y evita instalar una copia local adicional con el mismo nombre.

## 4. Claude Code: instalación desde el repositorio

Este método no requiere construir el ZIP. Requiere Git, Claude Code instalado y acceso al repositorio. Instala la carpeta completa, no solo SKILL.md.

### Windows (PowerShell)

1. Abre PowerShell y descarga la versión aprobada mediante Git:

   ```powershell
   $repo = "https://github.com/programadorMedalcorpsa/ia-config-skill.git"
   $version = "main" # Cambiar al tag aprobado (por ejemplo, v1.0.0) cuando exista.
   $clone = Join-Path $env:TEMP ("ai-workspace-setup-" + [guid]::NewGuid())
   git clone --depth 1 --branch $version --single-branch $repo $clone
   if ($LASTEXITCODE -ne 0) { throw "No se pudo clonar la versión autorizada" }
   ```

   Para un repositorio privado, completa la autenticación de Git con el método aprobado por TI. No incluyas tokens en la URL.
2. Revisa la carpeta descargada, consulta el README y copia la skill a la ubicación personal de Claude Code (disponible en todos tus proyectos):

   ```powershell
   $source = Join-Path $clone "ai-workspace-setup"
   $skills = Join-Path $HOME ".claude\skills"
   $target = Join-Path $skills "ai-workspace-setup"

   if (!(Test-Path -LiteralPath (Join-Path $source "SKILL.md") -PathType Leaf)) {
       throw "No se encontró la skill esperada"
   }
   if (Test-Path -LiteralPath $target) {
       throw "Ya existe una copia. Revisa y respalda antes de actualizar."
   }
   New-Item -ItemType Directory -Path $skills -Force | Out-Null
   Copy-Item -LiteralPath $source -Destination $target -Recurse
   Get-Item -LiteralPath (Join-Path $target "SKILL.md")
   ```

   Si prefieres que esté disponible solo en un proyecto, cambia el destino a `.claude/skills/ai-workspace-setup` dentro de ese proyecto tras confirmar el alcance.
3. Abre Claude Code en tu proyecto:

   ```powershell
   claude
   ```

4. Comprueba la skill con `/skills` (cuando esté disponible) y ejecútala:

   ```text
   /ai-workspace-setup
   ```

### macOS / Linux

```bash
repo="https://github.com/programadorMedalcorpsa/ia-config-skill.git"
version=main # Cambiar al tag aprobado cuando exista.
clone="$(mktemp -d)"
git clone --depth 1 --branch "$version" --single-branch "$repo" "$clone" || exit 1
source_dir="$clone/ai-workspace-setup"
target="$HOME/.claude/skills/ai-workspace-setup"
test -f "$source_dir/SKILL.md" || { echo "No se encontró SKILL.md"; exit 1; }
# Revisar primero el código y contenido descargado.
read -r -p "¿Instalar la skill revisada? [s/N] " confirm
test "$confirm" = "s" || exit 0
test ! -e "$target" || { echo "Ya existe; revisar y respaldar antes de actualizar."; exit 1; }
mkdir -p "$HOME/.claude/skills"
cp -R "$source_dir" "$target"
```

Inicia una sesión de Claude Code y ejecuta `/ai-workspace-setup`. Si el shell no admite `read -p`, ejecuta el ejemplo con Bash.

## 5. Codex local (opcional)

Si utilizas Codex en vez de ChatGPT Web y tu cliente admite `$skill-installer`, solicita:

```text
$skill-installer Instala la skill ai-workspace-setup desde el repositorio HTTPS de GitHub autorizado, ruta ai-workspace-setup/, rama main o tag de release aprobado. Revisa los archivos y confirma el destino antes de instalar.
```

Indica la URL https://github.com/programadorMedalcorpsa/ia-config-skill. Si el instalador no está disponible, usa las instrucciones de instalación manual y la ubicación de skills admitida por tu versión de Codex. Verifica que aparezca la skill. No interpretes este método como una instalación directa desde GitHub en ChatGPT Web.

## 6. Primera ejecución: igual para todos

Solicita:

> Ejecuta ai-workspace-setup en modo diagnóstico. Identifica mi proveedor, cliente y modelo. Verifica Atlassian, Coda y Superhuman Docs, Ponytail y subagentes cuando correspondan. Pregúntame si tengo Obsidian y qué bóveda deseo usar. No instales, vincules ni modifiques nada hasta que autorice el plan.

El flujo esperado es:

1. Detectar el entorno y verificar el modelo real (si no es visible, pedir confirmación).
2. Auditar conexiones. Mantener las existentes; Coda legado no se duplica automáticamente con Superhuman Docs.
3. Para Claude Code, conservar sus subagentes, validar Sonnet como arquitecto y Explore ejecutándose con Haiku, y revisar Ponytail. Mostrar el plan antes de agregar reglas a CLAUDE.md.
4. Preguntar si Obsidian está instalado. Si lo está, pedir **la ruta absoluta personalizada de la bóveda**; no hay ruta predeterminada.
5. Validar que la bóveda exista y tenga un directorio .obsidian. Proponer AI-Memory dentro de la ruta elegida. Si reutiliza una memoria previa, evitar migraciones o duplicados automáticos.
6. Solicitar autorización para inicializar, vincular o configurar cada componente. Completar OAuth en el proveedor directamente, nunca compartir credenciales en chat.
7. Verificar lectura desde los clientes autorizados. Mostrar pendiente si el entorno web no tiene un conector remoto privado y autenticado, o si falta acceso.

La configuración local de Obsidian se realiza en el equipo del usuario. Las versiones web necesitan una integración de acceso remoto autorizada; el servidor MCP incluido solo permite lectura.

## 7. Actualizaciones y conservación de la configuración

- ChatGPT o Claude Web: descargar el ZIP del nuevo release, revisar sus notas y usar el mecanismo de actualización/reimportación del cliente. No duplicar la skill.
- Claude Code local: conservar la copia anterior hasta revisar el nuevo tag. Crear respaldo de la carpeta skill fuera de las ubicaciones que cargan skills, y sustituir únicamente esa carpeta después de aprobar. No sobrescribir CLAUDE.md, configuraciones MCP, agentes, hooks ni la memoria.
- Al ejecutar una versión nueva, usar primero el diagnóstico. No recrear la bóveda ni repetir autenticaciones sin necesidad.
- Una copia importada localmente no se actualiza automáticamente por cambiar el repositorio.

## Documentación oficial

- GitHub Releases: https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository
- ChatGPT Skills: https://help.openai.com/es-419/articles/20001066-skills-in-chatgpt
- Claude Skills: https://support.claude.com/es/articles/12512180-usar-habilidades-en-claude
- Claude Code Skills: https://code.claude.com/docs/en/skills
- Codex Skills: https://learn.chatgpt.com/docs/build-skills

La disponibilidad de menús y capacidades puede variar según versión, plan y políticas. La instalación y autenticación en las cuentas de los compañeros deben comprobarse allí.

## Novedades de la candidata v1.1.0
Validar primero el intérprete local: Python 3.14.11 o parche posterior comprobado. La matriz CI cubre también 3.15.3. Graphify es optativo y utiliza un entorno separado con 3.14. Leer [guía Graphify](ai-workspace-setup/references/graphify.md), preparar la instalación, registro y alcance de indexación por separado; no ejecutar sin aprobación. Mantener la bóveda elegida, los conectores y subagentes previos. Verificar [orquestación y Auto Mode](ai-workspace-setup/references/orchestration.md) y [arquitectura](ai-workspace-setup/references/platforms.md) antes de actualizar. Para verificar el ZIP desde el código fuente: `python tools/package_skill.py --check`.
