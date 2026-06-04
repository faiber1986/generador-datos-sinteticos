import os
import json
import pandas as pd
import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI
import anthropic
import google.generativeai as genai

# Cargar variables de entorno
load_dotenv()

# --- Configuración de Clientes ---
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
anthropic_client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# OpenRouter
openrouter_client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

# --- Clase Generadora ---

class SyntheticDatasetGenerator:
    def __init__(self, model_choice):
        self.model_choice = model_choice

    def generate(self, topic, fields, count=5):
        prompt = f"""
        Genera un dataset sintético sobre el siguiente tema: "{topic}".
        El dataset debe tener exactamente {count} registros.
        Los campos obligatorios para cada registro son: {fields}.
        
        Responde ÚNICAMENTE con un objeto JSON válido que contenga una lista bajo la clave "data".
        Cada elemento de la lista debe ser un objeto con los campos solicitados.
        No incluyas explicaciones, fragmentos de código Markdown ni texto adicional. Solo el JSON.
        """
        
        system_message = "Eres un experto en generación de datos sintéticos estructurados en formato JSON."
        
        try:
            if self.model_choice == "OpenAI (GPT-4o-mini)":
                response = openai_client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": system_message},
                        {"role": "user", "content": prompt}
                    ],
                    response_format={"type": "json_object"}
                )
                raw_content = response.choices[0].message.content
                
            elif self.model_choice == "Anthropic (Claude 4.6 Sonnet)":
                response = anthropic_client.messages.create(
                    model="claude-sonnet-4-6",
                    max_tokens=2000,
                    system=system_message,
                    messages=[{"role": "user", "content": prompt}]
                )
                raw_content = response.content[0].text
                
            elif self.model_choice == "Google (Gemini 2.5 Flash)":
                model = genai.GenerativeModel("models/gemini-2.5-flash")
                response = model.generate_content(f"{system_message}\n\n{prompt}")
                raw_content = response.text
                
            elif self.model_choice == "OpenRouter (Free)":
                response = openrouter_client.chat.completions.create(
                    model="nvidia/nemotron-3-super-120b-a12b:free",
                    messages=[
                        {"role": "system", "content": system_message},
                        {"role": "user", "content": prompt}
                    ]
                )
                raw_content = response.choices[0].message.content
            
            # Limpiar la respuesta por si acaso trae markdown
            cleaned_json = self._clean_json_response(raw_content)
            data_dict = json.loads(cleaned_json)
            return data_dict.get("data", [])
        
        except Exception as e:
            print(f"Error generativo: {e}")
            return [{"Error": str(e)}]

    def _clean_json_response(self, text):
        """Elimina bloques de código markdown si existen."""
        text = text.strip()
        if text.startswith("```json"):
            text = text[7:]
        if text.endswith("```"):
            text = text[:-3]
        return text.strip()

# --- Lógica de la UI ---

def handle_generation(topic, fields, count, model_choice):
    generator = SyntheticDatasetGenerator(model_choice)
    data = generator.generate(topic, fields, count)
    df = pd.DataFrame(data)
    
    # Guardar a temporal para descarga
    csv_path = "synthetic_data.csv"
    df.to_csv(csv_path, index=False)
    
    return df, csv_path

# --- Interfaz Gradio ---

with gr.Blocks(theme=gr.themes.Soft(), title="Generador de Datos Sintéticos") as demo:
    gr.Markdown("# 📊 Generador de Datos Sintéticos")
    gr.Markdown("Escribe un tema y los campos que deseas, y la IA generará un dataset para ti.")
    
    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### ⚙️ Configuración")
            model_selector = gr.Dropdown(
                choices=[
                    "OpenAI (GPT-4o-mini)", 
                    "Anthropic (Claude 4.6 Sonnet)", 
                    "Google (Gemini 2.5 Flash)",
                    "OpenRouter (Free)"
                ],
                value="OpenAI (GPT-4o-mini)",
                label="Seleccionar Modelo"
            )
            count_slider = gr.Slider(minimum=1, maximum=50, value=10, step=1, label="Número de Registros")
            
        with gr.Column(scale=2):
            topic_input = gr.Textbox(
                label="Tema del Dataset", 
                placeholder="Ej. Transacciones bancarias fraudulentas, Reseñas de productos médicos..."
            )
            fields_input = gr.Textbox(
                label="Campos (separados por coma)", 
                value="id, fecha, usuario, descripcion, categoria",
                placeholder="Ej. id, nombre, email, puntuacion, comentario"
            )
            generate_btn = gr.Button("🚀 Generar Dataset", variant="primary")
            
    with gr.Row():
        output_table = gr.Dataframe(label="Vista Previa del Dataset", interactive=False)
        
    with gr.Row():
        download_btn = gr.File(label="Descargar CSV")

    generate_btn.click(
        fn=handle_generation,
        inputs=[topic_input, fields_input, count_slider, model_selector],
        outputs=[output_table, download_btn]
    )

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860, css="footer {visibility: hidden}")
