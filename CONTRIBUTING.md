# Contribuir

1. Crea una rama para el cambio propuesto.
2. Mantén SKILL.md breve y coloca instrucciones específicas en references/.
3. Respeta el diagnóstico sin escritura, la aprobación explícita, la preservación de configuraciones y la ruta de bóveda elegida por el usuario.
4. Añade pruebas con directorios temporales. No uses información real, credenciales, cuentas corporativas o datos de terceros.
5. Ejecuta:
   ```sh
   python -m unittest discover -s ai-workspace-setup/scripts -v
   python tools/package_skill.py
   ```
6. Revisa el diff, documentación y fuentes oficiales pertinentes; explica qué clientes se probaron y qué queda pendiente.
7. Abre un pull request con alcance, riesgos, resultados y capturas/ejemplos anonimizados si fueran útiles.

No publiques la configuración personal o una nota de memoria para reproducir un problema.
