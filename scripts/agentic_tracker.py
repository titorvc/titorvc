import os
import json
import urllib.request
import subprocess
import datetime
import re

def get_recent_commits():
    base_dir = "/home/titorvc/Documents/Proyectos Desarrollo"
    commits = []
    
    if not os.path.exists(base_dir):
        return []
        
    for repo in os.listdir(base_dir):
        repo_path = os.path.join(base_dir, repo)
        if os.path.isdir(repo_path) and os.path.isdir(os.path.join(repo_path, ".git")):
            try:
                # Obtenemos los commits de las ultimas 24h
                result = subprocess.run(
                    ["git", "log", "--author=titorvc", "--since=24 hours ago", "--format=- %s (en " + repo + ")"],
                    cwd=repo_path,
                    capture_output=True,
                    text=True
                )
                if result.stdout.strip():
                    commits.append(result.stdout.strip())
            except Exception as e:
                pass
                
    return "\n".join(commits)

def generate_summary(commits_text):
    if not commits_text.strip():
        return "*Análisis de telemetría: No se registraron orquestaciones agénticas o cambios en el código local en las últimas 24 horas.*"
        
    env_file = "/home/titorvc/Documents/Proyectos Desarrollo/job_hunter_ai/.env"
    api_key = None
    if os.path.exists(env_file):
        with open(env_file, "r") as f:
            for line in f:
                if line.startswith("GROQ_API_KEY="):
                    api_key = line.split("=", 1)[1].strip().strip('"').strip("'")
                    break
                    
    if not api_key:
        return f"### Commits de Hoy:\n{commits_text}"
        
    prompt = f"""
    Eres un ingeniero de IA senior documentando actividad técnica.
    Toma esta lista de mensajes de 'git commit' recientes y escribe un reporte estricto y sobrio 
    (1-2 párrafos) destacando la arquitectura desarrollada y la orquestación de agentes.
    
    REGLAS ESTRICTAS:
    1. TONO: Completamente serio, técnico y sobrio.
    2. PROHIBIDO: No uses absolutamente NINGÚN emoji.
    3. ELEMENTO VISUAL: Debes incluir obligatoriamente un diagrama de Mermaid (usando ```mermaid ... ```) que explique visualmente el flujo de datos, la arquitectura o los módulos alterados basándote en los commits.
    4. NO alucinaciones. Mantente fiel a los commits.
    
    Commits:
    {commits_text}
    """
    
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0"
    }
    data = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": "You are a strict, senior technical writer. No emojis allowed."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2,
        "max_tokens": 4096
    }
    
    try:
        req = urllib.request.Request(url, headers=headers, data=json.dumps(data).encode("utf-8"))
        with urllib.request.urlopen(req) as response:
            response_data = json.loads(response.read().decode("utf-8"))
            content = response_data["choices"][0]["message"]["content"]
            with open("/home/titorvc/Documents/Proyectos Desarrollo/perfil_github/last_response.log", "w") as logf:
                logf.write(content)
            # Limpiar bloques <think> generados por Qwen (incluso si no tiene etiqueta de cierre)
            content_clean = re.sub(r"<think>.*?(?:</think>|$)", "", content, flags=re.DOTALL).strip()
            return content_clean
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        return f"### Commits de Hoy:\n{commits_text}\n\n*(Fallo en resumen IA: {e.code} - {error_body})*"
    except Exception as e:
        return f"### Commits de Hoy:\n{commits_text}\n\n*(Fallo en resumen IA: {e})*"

def update_readme(summary):
    readme_path = "/home/titorvc/Documents/Proyectos Desarrollo/perfil_github/README.md"
    if not os.path.exists(readme_path):
        return
        
    with open(readme_path, "r") as f:
        content = f.read()
        
    start_tag = "<!-- START_AGENTIC_ACTIVITY -->"
    end_tag = "<!-- END_AGENTIC_ACTIVITY -->"
    
    if start_tag in content and end_tag in content:
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        new_section = f"{start_tag}\n**📅 Última Sincronización:** {today}\n\n> {summary}\n{end_tag}"
        new_content = re.sub(rf"{start_tag}.*?{end_tag}", new_section, content, flags=re.DOTALL)
        
        with open(readme_path, "w") as f:
            f.write(new_content)

def push_changes():
    repo_path = "/home/titorvc/Documents/Proyectos Desarrollo/perfil_github"
    try:
        subprocess.run(["git", "add", "README.md"], cwd=repo_path, check=True)
        result = subprocess.run(["git", "diff", "--staged", "--quiet"], cwd=repo_path)
        if result.returncode != 0:
            today = datetime.datetime.now().strftime("%Y-%m-%d")
            subprocess.run(["git", "commit", "-m", f"docs: update Agentic Log ({today})"], cwd=repo_path, check=True)
            subprocess.run(["git", "pull", "--rebase"], cwd=repo_path, check=True)
            subprocess.run(["git", "push"], cwd=repo_path, check=True)
            print("Successfully updated and pushed README.")
        else:
            print("No changes to commit.")
    except Exception as e:
        print(f"Failed to push changes: {e}")

if __name__ == "__main__":
    commits = get_recent_commits()
    print("Found commits.")
    summary = generate_summary(commits)
    print("Generated summary.")
    update_readme(summary)
    push_changes()
