import os
import asyncio
import requests
from dotenv import load_dotenv
from agent_framework import Agent
from agent_framework.openai import OpenAIChatCompletionClient

# Cargar variables de entorno desde el archivo .env (forzando sobrescribir las del sistema local)
load_dotenv(override=True)

# =====================================================================
# 1. TEMA DE ENTRADA (Simula el nodo "Tema de Entrada" y "Iniciar Idea")
# =====================================================================
# Aquí definimos el tema del que queremos que trate el video.
tema_interes = "Novedad de fichajes 2026"

# =====================================================================
# 2. HERRAMIENTA DE BÚSQUEDA (Simula "Search in Tavily")
# =====================================================================
# Creamos una función en Python puro. Microsoft Agent Framework convierte
# estas funciones automáticamente en "tools" que el Agente puede usar.
def search_in_tavily(query: str) -> str:
    """Busca en internet usando la API de Tavily para obtener noticias recientes."""
    api_key = os.environ.get("TAVILY_API_KEY", "TU_TAVILY_API_KEY")
    
    if api_key == "TU_TAVILY_API_KEY":
        return f"Resultados simulados sobre: {query}. Hay muchos rumores sobre grandes fichajes para la temporada 2026."
    
    url = "https://api.tavily.com/search"
    payload = {
        "api_key": api_key,
        "query": query,
        "search_depth": "basic",
        "include_answer": True
    }
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        return response.json().get("answer", "No se encontró respuesta detallada.")
    return f"Error en búsqueda: {response.text}"

# =====================================================================
# 3. CREACIÓN DEL AGENTE Y EJECUCIÓN (Microsoft Agent Framework)
# =====================================================================
async def main():
    # Mensaje de sistema estricto (del nodo n8n)
    system_message = """Eres un redactor de guiones para TikTok. Tu único objetivo es escribir el texto final que el presentador va a leer textualmente frente a la cámara. 

PROHIBIDO: No incluyas títulos, subtítulos, marcas de tiempo (0-5s), ni palabras como "Hook", "Gancho", "Introducción", "Presentador", "Visual" o "Notas".
PROHIBIDO: No uses asteriscos (**), guiones, hashtags, comillas escapadas ni ningún formato Markdown.
PROHIBIDO: No incluyas instrucciones de edición de vídeo entre paréntesis.

OUTPUT REQUERIDO: Devuelve EXCLUSIVAMENTE los párrafos de texto corrido, redactados en un lenguaje natural, directo y muy dinámico, separados únicamente por un salto de línea normal. El usuario debe poder copiar el texto y leerlo directamente sin tener que borrar ninguna anotación técnica."""

    # 3.1 CONFIGURACIÓN DEL CLIENTE LLM (Simula "Azure OpenAI Chat Model")
    # Utilizamos el OpenAIChatCompletionClient que usa el endpoint estándar de chat/completions
    client = OpenAIChatCompletionClient(
        model=os.environ.get("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini"),
        # Configuración para Azure OpenAI:
        api_key=os.environ.get("AZURE_OPENAI_API_KEY", "TU_API_KEY"),
        azure_endpoint=os.environ.get("AZURE_OPENAI_ENDPOINT", "TU_ENDPOINT"),
        api_version=os.environ.get("AZURE_OPENAI_API_VERSION", "2024-02-01")
    )

    # 3.2 CREACIÓN DEL AGENTE (Simula "Agente Viral Master")
    agente_viral = Agent(
        client=client,
        name="Agente_Viral_Master",
        instructions=system_message,
        tools=[search_in_tavily] # Le pasamos nuestra función como herramienta
    )

    # 3.3 INICIO DEL WORKFLOW
    prompt_principal = f"""Investiga qué tendencias, polémicas o noticias recientes hay en internet sobre el tema: "{tema_interes}". Basándote en lo que encuentres, diseña una idea de video corto (TikTok/Reels) que sea muy enganchante. Incluye un gancho (hook) para los primeros 3 segundos y una estructura de guion rápida."""

    print("Iniciando generación de guion viral con Microsoft Agent Framework...")
    
    # Ejecutamos el agente de forma asíncrona (await agent.run)
    # MAF se encarga automáticamente de orquestar la llamada al LLM y la ejecución de la herramienta
    resultado = await agente_viral.run(prompt_principal)
    
    # Extraemos la respuesta final en texto
    guion_final = resultado.text

    # =====================================================================
    # 4. GUARDADO DEL RESULTADO (Simula "Create file from text")
    # =====================================================================
    nombre_archivo = "guion_tiktok_viral.txt"
    with open(nombre_archivo, "w", encoding="utf-8") as file:
        file.write(guion_final)

    print(f"\n¡Proceso finalizado! El guion se ha guardado en: {os.path.abspath(nombre_archivo)}")

if __name__ == "__main__":
    # Microsoft Agent Framework utiliza asyncio
    asyncio.run(main())
