<h1 align="center">Roberto</h1>
<h3 align="center">Data & AI Engineer</h3>

I am a Data Engineer focused on building robust data pipelines and integrating AI solutions into production environments. I work on designing and maintaining data architectures that connect traditional ETL/ELT processes with modern automation.

* **Data Engineering:** Building and maintaining scalable data pipelines using Apache Airflow, dbt, PostgreSQL, and Google BigQuery.
* **AI Integration:** Implementing local LLM workflows (Ollama), semantic search (pgvector), and data scraping.
* **Automation:** Streamlining operations with Apache Kafka, n8n, and Python microservices.

---

### Tech Stack

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Apache_Airflow-017CEE?style=for-the-badge&logo=Apache-Airflow&logoColor=white" alt="Airflow"/>
  <img src="https://img.shields.io/badge/Apache_Kafka-231F20?style=for-the-badge&logo=apache-kafka&logoColor=white" alt="Kafka"/>
  <img src="https://img.shields.io/badge/dbt-FF694B?style=for-the-badge&logo=dbt&logoColor=white" alt="dbt"/>
  <img src="https://img.shields.io/badge/n8n-FF6D5A?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n"/>
  <img src="https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL"/>
  <img src="https://img.shields.io/badge/Google_BigQuery-4285F4?style=for-the-badge&logo=google-cloud&logoColor=white" alt="BigQuery"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Fedora-294172?style=for-the-badge&logo=fedora&logoColor=white" alt="Fedora"/>
</p>

---

### Professional Metrics

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=titorvc&show_icons=true&theme=tokyonight&hide_border=true" alt="GitHub Stats" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=titorvc&layout=compact&theme=tokyonight&hide_border=true" alt="Top Languages" />
</p>

---

### Data Streams & Visualizations

<p align="center">
  <img src="dist_local/ai_cognitive_filter.gif" width="32%" alt="AI Cognitive Filter" />
  <img src="dist_local/n8n_telemetry.gif" width="32%" alt="n8n Telemetry" />
  <img src="dist_local/agency_pipeline.gif" width="32%" alt="Agency Pipeline" />
</p>

---

### Recent Technical Achievements
<!-- START_ACHIEVEMENTS -->

### job_hunter_ai
- Configured .gitignore to secure project structure and prevent sensitive data exposure.
- Streamlined project setup and optimized file management.

<!-- END_ACHIEVEMENTS -->

---

### 🧠 Daily Agentic Development Log
<!-- START_AGENTIC_ACTIVITY -->
**📅 Última Sincronización:** 2026-08-23

> El ciclo de desarrollo reciente en la rama `perfil_github` consolida una arquitectura de orquestación agéntica centrada en el script Agentic Tracker, el cual gestiona el enrutamiento de solicitudes hacia la API de inferencia de Groq. La infraestructura implementa un mecanismo de selección dinámica de modelos, alternando entre `qwen3.6-27b` y `llama-3.1-8b-instant` según los parámetros de carga y latencia. Para optimizar el consumo de recursos y respetar los límites de cuota, se ha parametrizado un administrador de tokens que ajusta dinámicamente el valor de `max_tokens` entre 4096 y 8192. Este flujo garantiza que la generación de respuestas se mantenga dentro de los umbrales operativos definidos sin comprometer la capacidad de procesamiento del modelo seleccionado.

La etapa de post-procesamiento constituye el núcleo de control de calidad del sistema. Se ha implementado una pipeline de validación que emplea expresiones regulares para identificar y extraer bloques de razonamiento interno (`think blocks`), asegurando que la salida final cumpla con directrices estrictas de formato y tono sobrio. Cada iteración del agente desencadena una sincronización automática de estados y una actualización estructurada del Agentic Log, lo que establece un ciclo de monitoreo continuo y trazable. La arquitectura resultante prioriza el determinismo en la generación, la eficiencia en el uso de la API y la transparencia operativa mediante el registro sistemático de cada transacción agéntica.

```mermaid
graph TD
    A[Agentic Tracker Script] --> B{Model Router / Groq API}
    B -->|qwen3.6-27b| C[Qwen Inference]
    B -->|llama-3.1-8b-instant| D[Llama Inference]
    C --> E[Token Allocation Manager]
    D --> E
    E -->|max_tokens: 4096-8192| F[Raw Generation]
    F --> G[Post-Processing Pipeline]
    G -->|Regex Extraction| H[Strip Think Blocks]
    H --> I[Enforce Sober Tone & Formatting]
    I --> J[Agentic Log & State Sync]
    J --> A
```
<!-- END_AGENTIC_ACTIVITY -->
