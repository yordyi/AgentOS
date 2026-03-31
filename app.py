import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

DATA_FILE = Path(__file__).parent / "data" / "agents.json"


def load_agents():
    with open(DATA_FILE) as f:
        return json.load(f)


def save_agents(agents):
    with open(DATA_FILE, "w") as f:
        json.dump(agents, f, indent=2)


def find_agent(agents, agent_id):
    return next((a for a in agents if a["id"] == agent_id), None)


# --- Routes ---


@app.route("/")
def dashboard():
    agents = load_agents()
    stats = {
        "total": len(agents),
        "running": sum(1 for a in agents if a["status"] == "running"),
        "idle": sum(1 for a in agents if a["status"] == "idle"),
        "error": sum(1 for a in agents if a["status"] == "error"),
        "stopped": sum(1 for a in agents if a["status"] == "stopped"),
        "tasks_completed": sum(a["tasks_completed"] for a in agents),
        "tasks_failed": sum(a["tasks_failed"] for a in agents),
    }
    recent = sorted(agents, key=lambda a: a["last_active"], reverse=True)[:5]
    return render_template("dashboard.html", stats=stats, recent=recent)


@app.route("/agents")
def agent_list():
    agents = load_agents()
    return render_template("agents.html", agents=agents)


@app.route("/agents/new")
def agent_create_form():
    return render_template("agent_create.html")


@app.route("/agents", methods=["POST"])
def agent_create():
    agents = load_agents()
    tools = request.form.getlist("tools")
    new_agent = {
        "id": f"agent-{uuid.uuid4().hex[:8]}",
        "name": request.form["name"],
        "description": request.form.get("description", ""),
        "status": "idle",
        "model": request.form.get("model", "claude-sonnet-4-20250514"),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "last_active": datetime.now(timezone.utc).isoformat(),
        "tasks_completed": 0,
        "tasks_failed": 0,
        "config": {
            "max_tokens": int(request.form.get("max_tokens", 4096)),
            "temperature": float(request.form.get("temperature", 0.7)),
            "tools": tools,
        },
    }
    agents.append(new_agent)
    save_agents(agents)
    return redirect(url_for("agent_detail", agent_id=new_agent["id"]))


@app.route("/agents/<agent_id>")
def agent_detail(agent_id):
    agents = load_agents()
    agent = find_agent(agents, agent_id)
    if not agent:
        return "Agent not found", 404
    total = agent["tasks_completed"] + agent["tasks_failed"]
    success_rate = round(agent["tasks_completed"] / total * 100, 1) if total else 0
    return render_template("agent_detail.html", agent=agent, success_rate=success_rate)


@app.route("/agents/<agent_id>/start", methods=["POST"])
def agent_start(agent_id):
    agents = load_agents()
    agent = find_agent(agents, agent_id)
    if agent:
        agent["status"] = "running"
        agent["last_active"] = datetime.now(timezone.utc).isoformat()
        save_agents(agents)
    return redirect(url_for("agent_detail", agent_id=agent_id))


@app.route("/agents/<agent_id>/stop", methods=["POST"])
def agent_stop(agent_id):
    agents = load_agents()
    agent = find_agent(agents, agent_id)
    if agent:
        agent["status"] = "stopped"
        agent["last_active"] = datetime.now(timezone.utc).isoformat()
        save_agents(agents)
    return redirect(url_for("agent_detail", agent_id=agent_id))


@app.route("/agents/<agent_id>/delete", methods=["POST"])
def agent_delete(agent_id):
    agents = load_agents()
    agents = [a for a in agents if a["id"] != agent_id]
    save_agents(agents)
    return redirect(url_for("agent_list"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
