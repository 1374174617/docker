from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
from typing import Dict
from .ipmi import IPMIManager

app = FastAPI(title="Multi-IPMI Manager")

# Load node configuration
with open("nodes.json", "r", encoding="utf-8") as f:
    NODES = {node["id"]: node for node in json.load(f)}

class PowerAction(BaseModel):
    action: str  # on, off, reboot, status

@app.get("/nodes")
def list_nodes() -> Dict[str, Dict[str, str]]:
    """Return configured nodes without passwords."""
    return {
        node_id: {k: v for k, v in info.items() if k != "password"}
        for node_id, info in NODES.items()
    }

@app.post("/nodes/{node_id}/power")
def control_power(node_id: str, action: PowerAction) -> Dict[str, str]:
    node = NODES.get(node_id)
    if not node:
        raise HTTPException(status_code=404, detail="Node not found")

    manager = IPMIManager(node["host"], node["user"], node["password"])
    try:
        if action.action == "on":
            output = manager.power_on()
        elif action.action == "off":
            output = manager.power_off()
        elif action.action == "reboot":
            output = manager.reboot()
        elif action.action == "status":
            output = manager.get_power_status()
        else:
            raise HTTPException(status_code=400, detail="Unknown action")
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    return {"output": output}
