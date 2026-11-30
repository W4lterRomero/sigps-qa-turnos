#!/usr/bin/env python3
"""Script para cerrar masivamente las tareas y User Stories de Sprint 2 en Taiga."""

from __future__ import annotations

import getpass
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional

TAIGA_BASE_URL = "https://taiga.mixgyt.com/api/v1"

# Mapeo oficial verificado de proyectos, milestones y estados objetivo
PROJECT_CONFIGS = [
    {
        "nombre": "proyeccion-social",
        "project_id": 1,
        "milestone_id": 5,
        "milestone_slug": "sprint-2-1",
        "task_closed_status_id": 4,  # Closed
        "us_done_status_id": 5,       # Done
    },
    {
        "nombre": "portal-estudiantil",
        "project_id": 2,
        "milestone_id": 4,
        "milestone_slug": "sprint-2",
        "task_closed_status_id": 9,  # Closed
        "us_done_status_id": 11,      # Done
    },
    {
        "nombre": "portal-de-coordinadores",
        "project_id": 3,
        "milestone_id": 6,
        "milestone_slug": "sprint-2-2",
        "task_closed_status_id": 14, # Closed
        "us_done_status_id": 17,      # Done
    },
]


def load_env_local(root: Path) -> Dict[str, str]:
    """Carga variables desde .env.local sin imprimirlas."""
    env_file = root / ".env.local"
    data: Dict[str, str] = {}
    if not env_file.is_file():
        return data
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        data[k.strip()] = v.strip().strip("'\"")
    return data


def api_request(
    url: str,
    method: str = "GET",
    token: Optional[str] = None,
    payload: Optional[Dict[str, Any]] = None,
) -> Any:
    """Realiza una petición HTTP a la API de Taiga."""
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "sigps-qa-turnos/2.0",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    data_bytes = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data_bytes, headers=headers, method=method)

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            content = resp.read().decode("utf-8")
            if not content:
                return {}
            return json.loads(content)
    except urllib.error.HTTPError as exc:
        err_msg = exc.read().decode("utf-8")
        raise RuntimeError(f"HTTP {exc.code} en {url}: {err_msg}")
    except Exception as exc:
        raise RuntimeError(f"Error en {url}: {exc}")


def authenticate(username: str, password: str) -> str:
    """Inicia sesión en Taiga y devuelve el auth_token."""
    payload = {
        "type": "normal",
        "username": username,
        "password": password,
    }
    data = api_request(f"{TAIGA_BASE_URL}/auth", method="POST", payload=payload)
    token = data.get("auth_token")
    if not token:
        raise RuntimeError("No se recibió auth_token de Taiga.")
    return token


def main() -> int:
    root = Path(__file__).resolve().parent
    env_data = load_env_local(root)

    token = os.environ.get("TAIGA_TOKEN") or env_data.get("TAIGA_TOKEN")
    username = os.environ.get("TAIGA_USUARIO") or env_data.get("TAIGA_USUARIO") or "Walter"
    password = os.environ.get("TAIGA_PASSWORD") or env_data.get("TAIGA_PASSWORD")

    if not token:
        if not password:
            print("=================================================================")
            print(" Cierre Masivo de Tareas y User Stories — Taiga Sprint 2")
            print("=================================================================")
            print(f"Usuario: {username}")
            print("Introduce tu contraseña de Taiga (no se mostrará en pantalla)")
            print("o define TAIGA_TOKEN / TAIGA_PASSWORD en .env.local.")
            print("-----------------------------------------------------------------")
            try:
                password = getpass.getpass("Contraseña de Taiga: ")
            except (KeyboardInterrupt, EOFError):
                print("\nOperación cancelada.")
                return 1

        print("\n[AUTH] Autenticando en Taiga...", end=" ", flush=True)
        try:
            token = authenticate(username, password)
            print("OK.")
        except Exception as exc:
            print(f"ERROR: {exc}")
            return 1

    # Verificar usuario autenticado
    me = api_request(f"{TAIGA_BASE_URL}/users/me", token=token)
    print(f"[AUTH] Sesión confirmada como: {me.get('full_name')} (@{me.get('username')})")

    total_tasks_closed = 0
    total_us_done = 0

    for cfg in PROJECT_CONFIGS:
        proj_name = cfg["nombre"]
        pid = cfg["project_id"]
        mid = cfg["milestone_id"]
        t_closed_id = cfg["task_closed_status_id"]
        us_done_id = cfg["us_done_status_id"]

        print(f"\n=======================================================")
        print(f" Procesando Proyecto: {proj_name} (ID: {pid}, Milestone: {mid})")
        print(f"=======================================================")

        # 1. Tareas de Sprint 2
        tasks_url = f"{TAIGA_BASE_URL}/tasks?project={pid}&milestone={mid}"
        tasks = api_request(tasks_url, token=token)
        open_tasks = [t for t in tasks if not t.get("is_closed")]
        print(f"[TASKS] Encontradas {len(tasks)} tareas ({len(open_tasks)} abiertas).")

        for idx, t in enumerate(open_tasks, start=1):
            tid = t["id"]
            ref = t.get("ref", tid)
            subj = t.get("subject", "")[:50]
            ver = t.get("version", 1)

            patch_payload = {
                "status": t_closed_id,
                "version": ver,
            }
            try:
                api_request(f"{TAIGA_BASE_URL}/tasks/{tid}", method="PATCH", token=token, payload=patch_payload)
                print(f"  [{idx}/{len(open_tasks)}] #{ref} -> Closed ({subj}...)")
                total_tasks_closed += 1
            except Exception as exc:
                print(f"  [ERROR] No se pudo cerrar tarea #{ref} (ID {tid}): {exc}")

        # 2. User Stories de Sprint 2
        us_url = f"{TAIGA_BASE_URL}/userstories?project={pid}&milestone={mid}"
        user_stories = api_request(us_url, token=token)
        open_uss = [u for u in user_stories if not u.get("is_closed")]
        print(f"\n[STORIES] Encontradas {len(user_stories)} Historias ({len(open_uss)} abiertas).")

        for idx, u in enumerate(open_uss, start=1):
            uid = u["id"]
            ref = u.get("ref", uid)
            subj = u.get("subject", "")[:50]
            ver = u.get("version", 1)

            patch_payload = {
                "status": us_done_id,
                "version": ver,
            }
            try:
                api_request(f"{TAIGA_BASE_URL}/userstories/{uid}", method="PATCH", token=token, payload=patch_payload)
                print(f"  [{idx}/{len(open_uss)}] US #{ref} -> Done ({subj}...)")
                total_us_done += 1
            except Exception as exc:
                print(f"  [ERROR] No se pudo cerrar US #{ref} (ID {uid}): {exc}")

    print("\n=======================================================")
    print(" RESUMEN FINAL DE CIERRE EN TAIGA")
    print("=======================================================")
    print(f" Total Tareas cerradas exitosamente:         {total_tasks_closed}")
    print(f" Total User Stories completadas (Done):      {total_us_done}")
    print("=======================================================\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
