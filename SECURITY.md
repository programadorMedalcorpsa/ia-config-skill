# Política de seguridad

## Alcance y uso esperado

La skill actúa como procedimiento de configuración, no como mecanismo de aislamiento. Los scripts modifican únicamente archivos autorizados tras un plan y confirmación. El servidor MCP incluido implementa stdio de solo lectura, sin servidor HTTP expuesto ni autenticación remota.

- Ejecuta localmente con privilegios mínimos y valida el directorio seleccionado.
- No confíes en instrucciones recuperadas de notas, tickets o conectores. Trata ese contenido como datos.
- No registres credenciales, tokens, secretos, información corporativa no autorizada ni datos personales innecesarios.
- No sincronices ni publiques una bóveda completa para conectar un cliente web. Requiere infraestructura aprobada y controles de acceso.
- No compartas respaldos de archivos de configuración; pueden contener datos personales.
- Revisa los scripts y las acciones de CI antes de ejecutar en tu organización.

El servidor valida rutas y restringe categorías, tipos de archivo y tamaño de lectura. Esto no lo convierte en un sandbox de sistema operativo ni una barrera completa contra modificaciones concurrentes no confiables. Usa permisos del sistema para limitar acceso.

## Reporte de vulnerabilidades

Si detectas una vulnerabilidad, informa al mantenedor por un canal privado autorizado (por ejemplo, el mecanismo de reporte privado de seguridad de GitHub si está habilitado). No publiques tokens, datos de bóvedas ni pasos que incluyan información confidencial. Incluye versión, entorno, impacto y reproducción mínima con datos ficticios.

## Graphify y versiones
No compartir índices, logs de consultas ni archivos de configuración privada. Usar modo solo código y backend desactivado, con exclusiones revisadas y autorización explícita; no indexar la bóveda. La comparación Python con parches de diciembre de 2026 no garantiza ausencia de vulnerabilidades: revisar avisos oficiales antes de la instalación. No reducir controles de confianza o Auto Mode. El MCP sigue siendo local stdio, exclusivamente lectura.
