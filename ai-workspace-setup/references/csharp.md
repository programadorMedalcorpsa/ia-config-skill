# Política de programación y revisión — solo C#

Perfil de origen: **BP_C# V2.0 - 2022** (SonarQube, lenguaje `cs`, repositorio `csharpsquid`). El [XML original](csharp-quality-profile.xml) conserva las 254 reglas, prioridades, impactos y parámetros aportados por el propietario. No convierte el perfil de 2022 en la política predeterminada de ninguna instancia SonarQube ni implica que todas sus reglas sigan activas en versiones posteriores.

## Activación

- Aplicar al generar, modificar, refactorizar o revisar archivos C# (.cs) y a componentes C# confirmados por el usuario o por evidencia del proyecto (.csproj, compilador). Un .sln por sí solo no prueba que todo el repositorio sea C#. En proyectos mixtos, limitar el perfil al código C#; no aplicar a SQL, JavaScript, Python, VB.NET u otros lenguajes.
- Esta referencia es común para ChatGPT/Codex y Claude. En Claude Code, Explore (Haiku) inspecciona código, diagnósticos y reglas de forma acotada; Sonnet conserva las decisiones, la implementación y la verificación final. Codex usa el mismo perfil sin imponer la orquestación de Claude.
- Durante la configuración inicial preguntar si el proyecto contiene C# y si el usuario quiere habilitar la política persistente. Proponer añadir un enlace al archivo instalado `references/csharp.md` en AGENTS.md (Codex) o CLAUDE.md (Claude Code) del proyecto, previa autorización separada; comprobar acceso a la ruta desde el cliente y conservar instrucciones existentes. Sin ruta local, usar la skill por nombre en la sesión. No introducir reglas específicas de C# en las instrucciones generales de otros lenguajes. No modificar la bóveda ni activar analizadores o conectores por defecto.

## Antes, durante y después de programar

1. Identificar versión de C#, framework .NET, convenciones existentes, alcance autorizado, reglas activas y restricciones de compatibilidad; evitar modernizar framework o dependencias sin permiso.
2. Leer esta guía y consultar solo los IDs pertinentes del XML. Utilizar el catálogo oficial de reglas C# o los diagnósticos del analizador autorizado para identificar significado, excepciones y vigencia. Nunca inventar definiciones, reportar cumplimiento total sin análisis ni tratar un hotspot como vulnerabilidad confirmada.
3. Escribir código sencillo, comprobable y seguro; priorizar cambios mínimos alineados al alcance, sin aumentar deuda. Evitar credenciales codificadas, SQL construido con datos no confiables (usar parámetros), validaciones omitidas, recursos sin liberar, excepciones ocultas, comparaciones incorrectas y complejidad innecesaria. Mantener compatibilidad pública y comportamiento esperado. Revisar accesos, criptografía, TLS, XML y cargas de archivos cuando proceda.
4. Priorizar BLOCKER y CRITICAL del perfil, después MAJOR, MINOR e INFO. No silenciar reglas con pragmas, exclusiones o cambios de severidad para lograr aprobación; documentar falsos positivos, excepciones o reglas obsoletas y solicitar revisión humana. No corregir deuda preexistente fuera del alcance sin autorización.
5. Ejecutar compilación y pruebas disponibles del proyecto (por ejemplo, para proyectos SDK compatibles, `dotnet build` y `dotnet test` con el SDK y configuración existentes). No instalar SDK/analyzers, restaurar dependencias de orígenes nuevos, cambiar Quality Profiles, ejecutar escáner conectado o enviar código fuera del entorno sin permiso. Si se dispone de SonarQube autorizado, validar perfil efectivo, resultados del análisis y Quality Gate; presentar incidencias nuevas por ID, severidad original, archivo/línea, evidencia y solución. Diferenciar análisis estático real de revisión asistida; si falta analizador, decir «validación SonarQube pendiente».

## Parámetros explícitos del perfil

| Regla | Parámetro | Valor original |
|---|---|---|
| S107 | max | 7 |
| S110 | max | 5 |
| S1479 | maximum | 30 |
| S2068 | credentialWords | password, passwd, pwd, passphrase |
| S2342 | format | `^([A-Z]{1,3}[a-z0-9]+)*([A-Z]{2})?$` |
| S2342 | flagsAttributeFormat | `^([A-Z]{1,3}[a-z0-9]+)*([A-Z]{2})?s$` |
| S2436 | max | 2 |
| S2436 | maxMethod | 3 |
| S3776 | threshold | 15 |
| S3776 | propertyThreshold | 3 |
| S5693 | fileUploadSizeLimit | 8000000 |

Los valores son los del perfil aportado, no valores predeterminados de la versión actual del analizador. Las excepciones semánticas de cada regla dependen de su implementación. Verificar el umbral de carga en bytes y no confundir el parámetro de revisión con una configuración automática de la aplicación.

## Consultas eficientes (sin herramientas externas)

Desde la raíz de la skill:
```sh
python scripts/csharp_profile.py
python scripts/csharp_profile.py --rule S107 --rule S3776
python scripts/csharp_profile.py --priority BLOCKER
python scripts/csharp_profile.py --type VULNERABILITY
```
No ejecuta SonarQube, no analiza archivos fuente, no conecta a red y no modifica archivos. Si no hay terminal, consultar el XML por ID. Usar el catálogo [SonarSource C#](https://rules.sonarsource.com/csharp/) para obtener el significado de una regla concreta. No cargar las 254 reglas completas en cada conversación; solo las relevantes y los resultados del análisis.

## Integración SonarQube opcional

El XML es un respaldo importable sujeto a compatibilidad del servidor y del analizador; no importarlo automáticamente. Comprobar reglas retiradas, cambios de parámetros e impactos y preservar el perfil original. Con autorización de administrador, revisar la importación en una instancia de prueba mediante Quality Profiles > Restore. Un nombre existente puede actualizar el perfil; no restaurar sobre uno productivo sin su respaldo y aprobación. Asociar al proyecto C# y cambiar Quality Gate o perfil por defecto solo previa aprobación independiente. En Visual Studio/Codex/Claude revisar el resultado del analizador autorizado; SonarQube for IDE en modo conectado puede alinear reglas soportadas y configuración del proyecto sin garantizar cobertura total. El perfil no es un Quality Gate ni prueba conformidad de un programa.

Fuentes: https://docs.sonarsource.com/sonarqube-server/2025.6/quality-standards-administration/managing-quality-profiles/creating-a-quality-profile ; https://docs.sonarsource.com/sonarqube-for-visual-studio/connect-your-ide/connected-mode ; https://rules.sonarsource.com/csharp/
