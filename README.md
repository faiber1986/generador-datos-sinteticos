# 📊 Synthetic Dataset Generator: Advanced Data Orchestrator

![Synthetic Data Banner](./assets/banner.png)

## 📌 Resumen Ejecutivo

Como experto con más de 20 años de trayectoria en el ciclo de vida del dato, he diseñado esta documentación para presentar una solución robusta y escalable en la generación de **Datos Sintéticos de Grado Empresarial**. 

El **Synthetic Dataset Generator** no es solo una herramienta de consulta; es una arquitectura de orquestación que permite a científicos de datos y desarrolladores de IA crear datasets estructurados (JSON/CSV) de alta fidelidad, eliminando las barreras de privacidad y la escasez de datos reales. Utilizando modelos de frontera (SOTA), la aplicación garantiza una coherencia semántica impecable en cada registro generado.

---

## ✨ Características Técnicas de Vanguardia

### 🔗 Integración Multi-LLM de Elite
La plataforma permite conmutar en tiempo real entre los motores de inferencia más potentes del mundo:
- **Claude 4.6 Sonnet (Anthropic)**: Precisión extrema en instrucciones complejas.
- **GPT-4o-mini (OpenAI)**: Balance óptimo entre velocidad y costo.
- **Gemini 2.5 Flash (Google)**: Rendimiento excepcional en procesamiento de alta velocidad.
- **OpenRouter (Nemotron)**: Acceso a modelos libres de alta gama.

### 🛠️ Esquemas Dinámicos (Dynamic Schema Definition)
A diferencia de generadores rígidos, esta solución permite definir **campos personalizados sobre cualquier dominio**, adaptándose a industrias tan diversas como Fintech, HealthTech o Logística.

### 📥 Exportación y Visualización
- **Dataframe Interactivo**: Vista previa inmediata de los datos generados.
- **Exportación CSV Nativa**: Descarga instantánea de activos de datos listos para entrenamiento de modelos o pruebas de concepto.

![UI Dashboard](./assets/dashboard.png)

---

## 🛠️ Stack Tecnológico & Arquitectura

| Módulo | Tecnología | Función |
| :--- | :--- | :--- |
| **Orquestador** | Python 3.x | Lógica central y manejo de API. |
| **Interface** | Gradio (Soft Theme) | UX/UI moderna y responsiva. |
| **Data Engine** | Pandas | Estructuración y manipulación de datasets. |
| **API Connectors** | Anthropic, OpenAI, Google SDK | Inferencia distribuida. |

---

## 🚀 Guía de Instalación y Despliegue

### 1. Clonar el Repositorio
```bash
git clone <tu-repositorio>
cd generador-datos-sinteticos
```

### 2. Configuración de Variables de Entorno
Copia el archivo de ejemplo y rellena tus claves de API:
```bash
cp .env.example .env
```
```env
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
GOOGLE_API_KEY=your_google_api_key_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

### 3. Instalación de Dependencias
```bash
pip install -r requirements.txt
```

## 🐳 Ejecución con Docker (Recomendado)

### Build
```bash
docker build -t generador-datos-sinteticos .
```

### Run
```bash
docker run -p 7860:7860 --env-file .env generador-datos-sinteticos
```

Luego abre http://localhost:7860 en tu navegador.

---

## 📖 Manual de Operación: Paso a Paso

### Paso 1: Configurar el Motor de IA
En el panel de **Configuración**, seleccione el modelo de su preferencia. Para datasets de alta precisión técnica, se recomienda **Claude 4.6 Sonnet**.

### Paso 2: Definir el Dominio y Estructura
- **Tema del Dataset**: Sea específico. Ej: *"Transacciones bancarias marcadas como fraude por patrón de geolocalización"*.
- **Campos**: Liste los nombres de las columnas separados por comas. Ej: `id_transaccion`, `monto`, `latitud`, `longitud`, `status_fraude`.

### Paso 3: Generación y Validación
Haga clic en **🚀 Generar Dataset**. La IA devolverá un objeto JSON estructurado que será transformado automáticamente en una tabla visual para su revisión inmediata.

### Paso 4: Exportación Final
Utilice el componente de **Descarga** para obtener el archivo `synthetic_data.csv` e integrarlo en su pipeline de datos.

---

## 💡 Casos de Uso & Ejemplos Reales

### 💳 Ejemplo: Fraude Financiero
- **Tema**: *Transacciones de tarjetas de crédito sospechosas en el extranjero.*
- **Campos**: `id_tarjeta`, `pais_origen`, `monto_usd`, `hora_transaccion`, `nivel_riesgo`.

### 🩺 Ejemplo: Pacientes de Salud
- **Tema**: *Pacientes con síntomas de gripe estacional y diagnósticos previos.*
- **Campos**: `paciente_id`, `edad`, `sintomas`, `medicamento_recetado`, `resultado`.

---

