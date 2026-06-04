# Guía de Comprobación: Agente Viral Master 🚀

Esta guía te ayudará a probar y verificar paso a paso que el sistema creado con **Microsoft Agent Framework** funciona correctamente.

---

## 📋 1. Preparativos y Requisitos

1. **Abre el archivo `.env`** que se ha generado en esta misma carpeta.
2. Remplaza los valores de prueba por tus claves reales:
   - `AZURE_OPENAI_API_KEY`: Tu clave de Azure OpenAI.
   - `AZURE_OPENAI_ENDPOINT`: La URL de tu recurso (ej. `https://tu-recurso.openai.azure.com/`).
   - `TAVILY_API_KEY`: Tu clave de la API de Tavily. Si no la pones, el script funcionará usando una "respuesta simulada" por defecto.
3. Asegúrate de que las dependencias están instaladas (esto ya lo hiciste en el paso anterior, pero aquí tienes el comando por si acaso):
   ```bash
   pip install agent-framework --pre requests python-dotenv
   ```

---

## 🏃‍♂️ 2. Ejecutar el Agente

Abre una terminal en esta misma carpeta (`c:\Users\Alumno_AI\Documents\n8n-codigo`) y ejecuta el siguiente comando:

```bash
python agente_viral_master.py
```

---

## 🕵️‍♀️ 3. ¿Qué deberías ver en pantalla? (Resultados Esperados)

Cuando el script esté funcionando, el flujo será el siguiente:

1. **Inicio:** Verás el mensaje `Iniciando generación de guion viral con Microsoft Agent Framework...`.
2. **Razonamiento Interno:** Dependiendo de cómo gestione los logs Microsoft Agent Framework, puede que veas algunos mensajes de depuración o de que el agente está llamando a la herramienta `search_in_tavily`.
3. **Guardado Exitoso:** Al terminar, aparecerá el mensaje: 
   `¡Proceso finalizado! El guion se ha guardado en: ...\guion_tiktok_viral.txt`.

---

## ✅ 4. Verificación del Archivo Final

Abre el archivo **`guion_tiktok_viral.txt`** que se acaba de crear en la carpeta.
Para confirmar que todo fue un éxito, el contenido debe cumplir estrictamente las siguientes reglas que le impusimos al LLM:

- [ ] **Sin formato:** No debe haber asteriscos (`**`), ni guiones, ni formato Markdown.
- [ ] **Sin etiquetas:** No debe contener palabras como "Hook", "Gancho", "Presentador" o marcas de tiempo como "(0-3s)".
- [ ] **Directo:** Debe ser un texto corrido, separado por saltos de línea, listo para ser leído frente a cámara.
- [ ] **Contenido:** Debe estar centrado en el tema `Novedad de fichajes 2026`.

---

## 🛠️ 5. Posibles Errores y Soluciones (Troubleshooting)

- **Error de "Unauthorized" (401):** Revisa que tu `AZURE_OPENAI_API_KEY` o tu endpoint estén correctamente escritos en el archivo `.env`.
- **Error de Modelo No Encontrado (404):** Verifica que el `model_id` (en el código dice `"gpt-4o-mini"`) coincide exactamente con el "Nombre del despliegue" (Deployment Name) que le diste al modelo en tu portal de Azure OpenAI.
- **El agente no busca en internet:** Si el agente se inventa la información en vez de buscar, revisa que la `TAVILY_API_KEY` sea válida. Si es la de prueba, verás que el texto que genera habla sobre "rumores de grandes fichajes", que es la frase simulada que pusimos en la herramienta.
