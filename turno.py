#!/usr/bin/env python3
"""CLI de coordinación por turnos para el equipo de QA de SIGPS."""

from __future__ import annotations

import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


CSV_HEADERS = [
    "caso_id",
    "version",
    "proyecto",
    "rama_qa",
    "sha",
    "responsable",
    "actor_real",
    "fecha_hora",
    "estado",
    "resultado_esperado",
    "resultado_observado",
    "evidencia",
    "incidencia",
]

PROTECTED_BRANCHES = {"main", "master"}
VALID_RESULT_STATES = {"APROBADA", "FALLIDA", "BLOQUEADA", "PENDIENTE"}


def load_env_local(root: Path) -> None:
    """Carga variables locales desde .env.local sin sobrescribir ni imprimir valores."""
    env_path = root / ".env.local"
    if not env_path.is_file():
        return
    for raw_line in env_path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, val)


class TurnoError(RuntimeError):
    """Error controlado del flujo de turnos."""


def configure_stdio() -> None:
    """Asegura salida UTF-8 segura en consolas de Windows."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except OSError:
                pass


def now_local() -> datetime:
    """Devuelve la fecha y hora real local con zona horaria."""
    return datetime.now(timezone.utc).astimezone()


def now_iso() -> str:
    """Devuelve timestamp ISO-8601 real con precisión de segundos."""
    return now_local().isoformat(timespec="seconds")


def parse_iso(value: Optional[str]) -> Optional[datetime]:
    """Parsea un timestamp ISO-8601 o devuelve None si es inválido."""
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(value)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=now_local().tzinfo)
    return dt


def read_json(path: Path) -> Dict[str, Any]:
    """Lee un archivo JSON UTF-8."""
    if not path.exists():
        raise TurnoError(f"No se encontró el archivo requerido: {path}")
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def write_json(path: Path, data: Dict[str, Any]) -> None:
    """Escribe un archivo JSON UTF-8 formateado."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def run_git(
    repo_dir: Path, args: List[str], check: bool = True
) -> subprocess.CompletedProcess:
    """Ejecuta un comando git dentro de repo_dir."""
    proc = subprocess.run(
        ["git", *args],
        cwd=str(repo_dir),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if check and proc.returncode != 0:
        msg = (proc.stderr or proc.stdout or "").strip()
        raise TurnoError(f"Error en git {' '.join(args)} ({repo_dir}): {msg}")
    return proc


def is_git_repo(repo_dir: Path) -> bool:
    """Indica si repo_dir pertenece a un árbol de trabajo Git."""
    if not repo_dir.exists():
        return False
    proc = run_git(repo_dir, ["rev-parse", "--is-inside-work-tree"], check=False)
    return proc.returncode == 0 and proc.stdout.strip().lower() == "true"


def has_origin_remote(repo_dir: Path) -> bool:
    """Indica si el repositorio tiene configurado el remoto origin."""
    proc = run_git(repo_dir, ["remote", "get-url", "origin"], check=False)
    return proc.returncode == 0 and bool(proc.stdout.strip())


def current_branch(repo_dir: Path) -> str:
    """Devuelve el nombre de la rama actual del repositorio."""
    proc = run_git(repo_dir, ["rev-parse", "--abbrev-ref", "HEAD"])
    return proc.stdout.strip()


def current_sha(repo_dir: Path) -> str:
    """Devuelve el SHA completo de HEAD."""
    proc = run_git(repo_dir, ["rev-parse", "HEAD"], check=False)
    if proc.returncode != 0:
        return ""
    return proc.stdout.strip()


def git_actor_identity(repo_dir: Path) -> str:
    """Lee la identidad real configurada en Git local (user.name <user.email>)."""
    if not is_git_repo(repo_dir):
        return os.environ.get("USERNAME") or os.environ.get("USER") or "desconocido"
    name = run_git(repo_dir, ["config", "user.name"], check=False).stdout.strip()
    email = run_git(repo_dir, ["config", "user.email"], check=False).stdout.strip()
    if name and email:
        return f"{name} <{email}>"
    if name:
        return name
    return os.environ.get("USERNAME") or os.environ.get("USER") or "sin-config-git"


def sync_repo(repo_dir: Path) -> str:
    """Sincroniza el repo de coordinación con origin mediante pull --rebase si aplica."""
    if not is_git_repo(repo_dir):
        return "sin-repo-git"
    if not has_origin_remote(repo_dir):
        return "sin-remoto-origin"
    branch = current_branch(repo_dir)
    if branch == "HEAD":
        raise TurnoError("El repositorio está en estado detached HEAD; cambia a una rama.")
    run_git(repo_dir, ["fetch", "origin"])
    verify = run_git(repo_dir, ["rev-parse", "--verify", f"origin/{branch}"], check=False)
    if verify.returncode != 0:
        return f"origin/{branch} aún no existe"
    run_git(repo_dir, ["pull", "--rebase", "--autostash", "origin", branch])
    return f"sincronizado con origin/{branch}"


def commit_and_push(
    repo_dir: Path,
    rel_paths: List[str],
    message: str,
    push: bool = False,
) -> str:
    """Hace stage de rel_paths, commit local con identidad real y push opcional."""
    if not is_git_repo(repo_dir):
        raise TurnoError(f"No se puede hacer commit porque {repo_dir} no es un repo Git.")
    for rel in rel_paths:
        target = repo_dir / rel
        if target.exists():
            run_git(repo_dir, ["add", "--", rel])
    diff = run_git(repo_dir, ["diff", "--cached", "--quiet"], check=False)
    committed = False
    if diff.returncode != 0:
        run_git(repo_dir, ["commit", "-m", message])
        committed = True

    if push:
        if not has_origin_remote(repo_dir):
            raise TurnoError("Se solicitó --push pero no existe remoto 'origin'.")
        branch = current_branch(repo_dir)
        verify = run_git(repo_dir, ["rev-parse", "--verify", f"origin/{branch}"], check=False)
        if verify.returncode == 0:
            run_git(repo_dir, ["pull", "--rebase", "--autostash", "origin", branch])
        run_git(repo_dir, ["push", "-u", "origin", branch])
        return "commit y push completados" if committed else "push completado"
    return "commit completado" if committed else "sin cambios para commit"


def load_config(root: Path) -> Dict[str, Any]:
    """Carga y valida config.json."""
    cfg = read_json(root / "config.json")
    equipo = cfg.get("equipo")
    if not isinstance(equipo, list) or not equipo:
        raise TurnoError("config.json debe definir una lista no vacía en 'equipo'.")
    return cfg


def validate_member(cfg: Dict[str, Any], usuario: str) -> None:
    """Valida que el usuario pertenezca al equipo configurado."""
    if usuario not in cfg["equipo"]:
        miembros = ", ".join(cfg["equipo"])
        raise TurnoError(f"Usuario '{usuario}' no pertenece al equipo ({miembros}).")


def presence_path(root: Path, usuario: str) -> Path:
    """Devuelve la ruta del archivo de presencia individual de un integrante."""
    return root / "estado" / "presencia" / f"{usuario}.json"


def update_presence(root: Path, usuario: str, estado: str = "activo") -> Dict[str, Any]:
    """Actualiza el archivo individual de presencia del integrante."""
    data = {
        "usuario": usuario,
        "estado": estado,
        "ultimo_latido": now_iso(),
        "actor_git": git_actor_identity(root),
    }
    write_json(presence_path(root, usuario), data)
    return data


def read_team_presence(
    root: Path, cfg: Dict[str, Any]
) -> List[Dict[str, Any]]:
    """Evalúa la presencia actual de cada integrante contra presencia_ttl_minutos."""
    ttl = int(cfg.get("presencia_ttl_minutos", 15))
    ahora = now_local()
    registros: List[Dict[str, Any]] = []
    for miembro in cfg["equipo"]:
        pfile = presence_path(root, miembro)
        if not pfile.exists():
            registros.append(
                {
                    "usuario": miembro,
                    "activo": False,
                    "ultimo_latido": None,
                    "actor_git": None,
                    "motivo": "sin registro",
                }
            )
            continue
        data = read_json(pfile)
        dt = parse_iso(data.get("ultimo_latido"))
        if dt is None:
            registros.append(
                {
                    "usuario": miembro,
                    "activo": False,
                    "ultimo_latido": data.get("ultimo_latido"),
                    "actor_git": data.get("actor_git"),
                    "motivo": "fecha inválida",
                }
            )
            continue
        antiguedad = ahora - dt
        activo = data.get("estado") == "activo" and antiguedad <= timedelta(minutes=ttl)
        mins = int(max(0, antiguedad.total_seconds()) // 60)
        registros.append(
            {
                "usuario": miembro,
                "activo": activo,
                "ultimo_latido": data.get("ultimo_latido"),
                "actor_git": data.get("actor_git"),
                "motivo": f"hace {mins} min" if activo else f"expirado ({mins} min > {ttl} min)",
            }
        )
    return registros


def missing_active_members(root: Path, cfg: Dict[str, Any]) -> List[str]:
    """Devuelve los integrantes que no están activos dentro del TTL."""
    return [item["usuario"] for item in read_team_presence(root, cfg) if not item["activo"]]


def resolve_project_repo(
    cfg: Dict[str, Any], proyecto: str, explicit_dir: Optional[str]
) -> Optional[Path]:
    """Resuelve la ruta local del repositorio de proyecto si se proporcionó o existe env var."""
    if explicit_dir:
        return Path(explicit_dir).expanduser().resolve()
    proj_cfg = cfg.get("proyectos", {}).get(proyecto, {})
    env_name = proj_cfg.get("ruta_local_env")
    if env_name and os.environ.get(env_name):
        return Path(os.environ[env_name]).expanduser().resolve()
    return None


def prepare_project_branch(repo_dir: Path, rama_qa: str) -> str:
    """Asegura que el repo del proyecto esté en su rama QA dedicada y nunca en main/master."""
    if not rama_qa or rama_qa in PROTECTED_BRANCHES:
        raise TurnoError(f"La rama QA '{rama_qa}' está prohibida; no se permite main/master.")
    if not is_git_repo(repo_dir):
        raise TurnoError(f"La ruta de proyecto no es un repo Git válido: {repo_dir}")

    branch = current_branch(repo_dir)
    if branch != rama_qa:
        local_ref = run_git(
            repo_dir, ["show-ref", "--verify", f"refs/heads/{rama_qa}"], check=False
        )
        if local_ref.returncode == 0:
            run_git(repo_dir, ["checkout", rama_qa])
        else:
            run_git(repo_dir, ["checkout", "-b", rama_qa])
        branch = current_branch(repo_dir)

    if branch in PROTECTED_BRANCHES or branch != rama_qa:
        raise TurnoError(
            f"Rama insegura en {repo_dir}: se esperaba '{rama_qa}', actual '{branch}'."
        )
    sha = current_sha(repo_dir)
    if not sha:
        raise TurnoError(f"El repositorio {repo_dir} no tiene commits (HEAD vacío).")
    return sha


def verify_project_branch_on_close(repo_dir: Path, rama_qa: str) -> str:
    """Verifica que al cerrar el turno el proyecto no haya regresado a main/master."""
    if not is_git_repo(repo_dir):
        raise TurnoError(f"La ruta de proyecto no es un repo Git válido: {repo_dir}")
    branch = current_branch(repo_dir)
    if branch in PROTECTED_BRANCHES:
        raise TurnoError(
            f"Operación bloqueada: el proyecto {repo_dir} está en la rama protegida '{branch}'."
        )
    if rama_qa and branch != rama_qa:
        raise TurnoError(
            f"El proyecto {repo_dir} cambió de rama: se esperaba '{rama_qa}', actual '{branch}'."
        )
    return current_sha(repo_dir)


def load_turnos(root: Path) -> Dict[str, Any]:
    """Carga estado/turnos.json."""
    return read_json(root / "estado" / "turnos.json")


def save_turnos(root: Path, data: Dict[str, Any]) -> None:
    """Guarda estado/turnos.json actualizando la marca temporal."""
    data["actualizado_en"] = now_iso()
    write_json(root / "estado" / "turnos.json", data)


def find_active_turn(turnos_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Devuelve el turno actualmente en progreso, si existe."""
    for turno in turnos_data.get("turnos", []):
        if turno.get("estado") == "en_progreso":
            return turno
    return None


def find_next_pending_turn(turnos_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Devuelve el primer turno pendiente en la cola."""
    for turno in turnos_data.get("turnos", []):
        if turno.get("estado") == "pendiente":
            return turno
    return None


def build_compact_prompt(
    root: Path,
    cfg: Dict[str, Any],
    turno: Dict[str, Any],
    sha_proyecto: Optional[str],
) -> Path:
    """Genera un prompt compacto exclusivo para el turno e integrante actual."""
    usuario = turno["responsable"]
    proyecto = turno["proyecto"]
    rama_qa = turno["rama_qa"]
    proj_cfg = cfg.get("proyectos", {}).get(proyecto, {})
    cmd_pruebas = proj_cfg.get("comando_pruebas", "(definir según proyecto)")

    agents_path = root / "AGENTS.md"
    agents_text = agents_path.read_text(encoding="utf-8").strip() if agents_path.exists() else ""

    tareas_file = root / "tareas" / f"{usuario}.json"
    casos_detalle: List[Dict[str, Any]] = []
    if tareas_file.exists():
        tareas_data = read_json(tareas_file)
        by_id = {c["id"]: c for c in tareas_data.get("casos", [])}
        for cid in turno.get("casos", []):
            if cid in by_id:
                casos_detalle.append(by_id[cid])
            else:
                casos_detalle.append({"id": cid, "titulo": "Caso sin detalle local", "pasos": [], "esperado": ""})
    else:
        for cid in turno.get("casos", []):
            casos_detalle.append({"id": cid, "titulo": "Sin archivo de tareas", "pasos": [], "esperado": ""})

    fase = turno.get("fase") or "-"
    version = turno.get("version") or "v1"
    enlaces = cfg.get("enlaces", {})
    taiga_urls = enlaces.get("taiga", {})
    github_urls = enlaces.get("github", {})
    drive_urls = {k: v for k, v in enlaces.get("drive", {}).items() if v}

    lines: List[str] = [
        f"# Prompt de turno {turno['id']} — {usuario}",
        "",
        f"- **Fase:** `{fase}` | **Versión:** `{version}`",
        f"- **Proyecto:** `{proyecto}`",
        f"- **Rama QA obligatoria:** `{rama_qa}` (nunca `main`/`master`)",
        f"- **SHA inicial del proyecto:** `{sha_proyecto or 'pendiente de asociar con --repo-dir'}`",
        f"- **Comando base de pruebas:** `{cmd_pruebas}`",
        f"- **Contexto general del sistema:** `CONTEXTO_PROYECTO.md`",
        f"- **Archivo de resultados (solo el tuyo):** `resultados/{usuario}.csv`",
        f"- **Carpeta de evidencias:** `evidencia/<CASO_ID>/`",
        f"- **Inicio real:** `{turno.get('iniciado_en')}`",
        f"- **Actor Git local:** `{turno.get('actor_git')}`",
        "",
        "## Regla Graphify First",
        "1. Antes de buscar en archivos o carpetas con grep, consulta `graphify-out/GRAPH_REPORT.md` y ejecuta `graphify query \"<pregunta>\"` (o consulta `graphify-out/graph.json`).",
        "2. Lee archivos individuales únicamente para editar resultados/código o revisar el criterio exacto de tus casos asignados.",
        "",
        "## Enlaces oficiales del proyecto",
    ]
    if proyecto in github_urls:
        lines.append(f"- **Repo GitHub ({proyecto}):** {github_urls[proyecto]}")
    for nombre, url in taiga_urls.items():
        lines.append(f"- **Taiga ({nombre}):** {url}")
    for nombre, url in drive_urls.items():
        lines.append(f"- **Drive ({nombre}):** {url}")

    lines.extend(
        [
            "",
            "## Reglas operativas",
            agents_text,
            "",
            f"## Casos asignados a este turno ({len(casos_detalle)})",
        ]
    )

    for caso in casos_detalle:
        ref = f" (Taiga {caso.get('taiga_ref') or caso.get('taiga_id')})" if (caso.get("taiga_ref") or caso.get("taiga_id")) else ""
        lines.append(f"### {caso['id']} — {caso.get('titulo', '')}{ref}")
        if caso.get("condicion"):
            lines.append(f"- **Condición previa:** {caso['condicion']}")
        for idx, paso in enumerate(caso.get("pasos", []), start=1):
            lines.append(f"{idx}. {paso}")
        if caso.get("esperado"):
            lines.append(f"- **Resultado esperado:** {caso['esperado']}")
        lines.append("")

    lines.extend(
        [
            "## Al terminar tu ejecución",
            f"1. Guarda una fila por caso (indicando `version={version}`) en `resultados/{usuario}.csv` con las columnas: `{','.join(CSV_HEADERS)}`.",
            f"2. Guarda JUnit, logs o capturas en `evidencia/<CASO_ID>/` sin contraseñas ni tokens.",
            f"3. Cierra el turno ejecutando: `python turno.py cerrar --usuario {usuario} --commit --push`",
            "",
        ]
    )

    prompt_path = root / "prompts" / f"prompt_{turno['id']}_{usuario}.md"
    prompt_path.parent.mkdir(parents=True, exist_ok=True)
    with prompt_path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    return prompt_path


def consolidate_results(root: Path, cfg: Dict[str, Any]) -> Tuple[Path, Path, int]:
    """Consolida resultados/*.csv en matriz_maestra.csv y resumen_equipo.md."""
    resultados_dir = root / "resultados"
    reportes_dir = root / "reportes"
    reportes_dir.mkdir(parents=True, exist_ok=True)

    rows: List[Dict[str, str]] = []
    if resultados_dir.exists():
        for csv_path in sorted(resultados_dir.glob("*.csv")):
            with csv_path.open("r", encoding="utf-8", newline="") as fh:
                reader = csv.DictReader(fh)
                for raw in reader:
                    if not raw or not (raw.get("caso_id") or "").strip():
                        continue
                    row = {col: (raw.get(col) or "").strip() for col in CSV_HEADERS}
                    if row["estado"] and row["estado"] not in VALID_RESULT_STATES:
                        raise TurnoError(
                            f"Estado inválido '{row['estado']}' para {row['caso_id']} en {csv_path.name}."
                        )
                    rows.append(row)

    rows.sort(key=lambda r: (r["caso_id"], r["fecha_hora"]))

    matriz_path = reportes_dir / "matriz_maestra.csv"
    with matriz_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_HEADERS)
        writer.writeheader()
        writer.writerows(rows)

    turnos_data = load_turnos(root)
    presencia = read_team_presence(root, cfg)
    counts = {state: 0 for state in ("APROBADA", "FALLIDA", "BLOQUEADA", "PENDIENTE")}
    by_owner: Dict[str, Dict[str, int]] = {}
    for row in rows:
        st = row["estado"] or "PENDIENTE"
        counts[st] = counts.get(st, 0) + 1
        owner = row["responsable"] or "sin-asignar"
        bucket = by_owner.setdefault(
            owner, {"APROBADA": 0, "FALLIDA": 0, "BLOQUEADA": 0, "PENDIENTE": 0, "TOTAL": 0}
        )
        bucket[st] = bucket.get(st, 0) + 1
        bucket["TOTAL"] += 1

    resumen_lines = [
        "# Resumen consolidado de QA por turnos",
        "",
        f"- **Consolidado en:** `{now_iso()}`",
        f"- **Sprint:** {turnos_data.get('sprint', 'N/A')}",
        f"- **Casos registrados:** {len(rows)} "
        f"(APROBADA: {counts['APROBADA']}, FALLIDA: {counts['FALLIDA']}, "
        f"BLOQUEADA: {counts['BLOQUEADA']}, PENDIENTE: {counts['PENDIENTE']})",
        "",
        "## Resultados por responsable",
        "",
        "| Responsable | Total | Aprobadas | Fallidas | Bloqueadas | Pendientes |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    if by_owner:
        for owner in sorted(by_owner):
            b = by_owner[owner]
            resumen_lines.append(
                f"| {owner} | {b['TOTAL']} | {b['APROBADA']} | {b['FALLIDA']} | {b['BLOQUEADA']} | {b['PENDIENTE']} |"
            )
    else:
        resumen_lines.append("| (sin registros aún) | 0 | 0 | 0 | 0 | 0 |")

    resumen_lines.extend(
        [
            "",
            "## Estado de turnos",
            "",
            "| Turno | Fase | Versión | Responsable | Proyecto | Rama QA | Estado | SHA | Inicio | Fin |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
    )
    for t in turnos_data.get("turnos", []):
        sha_short = (t.get("sha_proyecto") or "-")[:8]
        resumen_lines.append(
            f"| {t['id']} | {t.get('fase') or '-'} | {t.get('version') or 'v1'} | {t['responsable']} | "
            f"{t['proyecto']} | {t['rama_qa']} | {t['estado']} | `{sha_short}` | "
            f"{t.get('iniciado_en') or '-'} | {t.get('finalizado_en') or '-'} |"
        )

    resumen_lines.extend(
        [
            "",
            "## Presencia del equipo",
            "",
            "| Integrante | Estado | Último latido | Detalle |",
            "|---|---|---|---|",
        ]
    )
    for p in presencia:
        st_txt = "ACTIVO" if p["activo"] else "INACTIVO"
        resumen_lines.append(
            f"| {p['usuario']} | {st_txt} | {p.get('ultimo_latido') or '-'} | {p['motivo']} |"
        )
    resumen_lines.append("")

    resumen_path = reportes_dir / "resumen_equipo.md"
    with resumen_path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(resumen_lines))
    return matriz_path, resumen_path, len(rows)


def cmd_activar(root: Path, args: argparse.Namespace) -> int:
    cfg = load_config(root)
    validate_member(cfg, args.usuario)
    data = update_presence(root, args.usuario, estado="activo")
    print(f"[PRESENCIA] {args.usuario} marcado ACTIVO ({data['ultimo_latido']}) por {data['actor_git']}")
    if args.commit or args.push:
        res = commit_and_push(
            root,
            [f"estado/presencia/{args.usuario}.json"],
            f"chore(qa-turnos): presencia activa de {args.usuario}",
            push=args.push,
        )
        print(f"[GIT] {res}")
    return 0


def parse_panel_command(raw: str) -> str:
    """Normaliza comandos del panel (letras cortas o palabras completas)."""
    cmd = raw.strip().lower()
    aliases = {
        "": "r",
        "r": "r",
        "sync": "r",
        "refrescar": "r",
        "status": "r",
        "i": "i",
        "iniciar": "i",
        "start": "i",
        "f": "f",
        "forzar": "f",
        "force": "f",
        "c": "c",
        "cerrar": "c",
        "close": "c",
        "a": "a",
        "activar": "a",
        "activo": "a",
        "p": "p",
        "prompt": "p",
        "copiar": "p",
        "e": "e",
        "enviar": "e",
        "ejecutar": "e",
        "ia": "e",
        "run": "e",
        "q": "q",
        "salir": "q",
        "exit": "q",
        "quit": "q",
    }
    return aliases.get(cmd, "?")


def detect_local_ai_cmd(
    explicit: Optional[str] = None,
    sin_ia: bool = False,
) -> Tuple[str, str]:
    """Determina el comando de IA local configurado o autodetectado en PATH."""
    if sin_ia:
        return "", "portapapeles (--sin-ia)"
    configured = (explicit if explicit is not None else os.environ.get("IA_CMD", "")).strip()
    if configured:
        return configured, f"configurada ({configured.split()[0]})"
    if shutil.which("codex"):
        return "codex exec -", "auto: codex (codex exec -)"
    if shutil.which("claude"):
        return "claude -p -", "auto: claude (claude -p -)"
    if shutil.which("gemini"):
        return "gemini", "auto: gemini"
    return "", "solo portapapeles (no se detecto codex/claude/gemini en PATH)"


def read_key_timeout(seconds: float) -> Optional[str]:
    """Espera hasta `seconds` revisando pulsaciones de teclado sin bloquear el panel."""
    deadline = time.monotonic() + max(0.2, seconds)
    if not sys.stdin or not sys.stdin.isatty():
        time.sleep(max(0.2, seconds))
        return None

    if os.name == "nt":
        import msvcrt

        while time.monotonic() < deadline:
            if msvcrt.kbhit():
                ch = msvcrt.getwch()
                if ch in ("\x00", "\xe0") and msvcrt.kbhit():
                    msvcrt.getwch()
                    continue
                if ch == "\x03":
                    raise KeyboardInterrupt
                return ch.lower()
            time.sleep(0.15)
        return None

    import select
    import termios
    import tty

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        while time.monotonic() < deadline:
            remaining = max(0.0, min(0.15, deadline - time.monotonic()))
            ready, _, _ = select.select([sys.stdin], [], [], remaining)
            if ready:
                ch = sys.stdin.read(1)
                if ch == "\x03":
                    raise KeyboardInterrupt
                return ch.lower()
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    return None


def copy_to_clipboard(text: str) -> bool:
    """Copia texto al portapapeles del sistema operativo si hay utilidad disponible."""
    if os.name == "nt":
        candidates = [["clip"]]
    elif sys.platform == "darwin":
        candidates = [["pbcopy"]]
    else:
        candidates = [["xclip", "-selection", "clipboard"], ["xsel", "--clipboard", "--input"]]

    for cmd in candidates:
        try:
            proc = subprocess.run(
                cmd,
                input=text,
                text=True,
                encoding="utf-8",
                errors="replace",
                capture_output=True,
                check=False,
            )
            if proc.returncode == 0:
                return True
        except OSError:
            continue
    return False


def launch_local_ai(
    ia_cmd_template: str,
    prompt_path: Path,
    repo_dir: Optional[Path] = None,
) -> int:
    """Ejecuta el asistente IA local con salida en vivo en la consola."""
    prompt_text = prompt_path.read_text(encoding="utf-8")
    workdir = str(prompt_path.parent.parent)
    uses_file_arg = "{prompt_file}" in ia_cmd_template
    cmd = ia_cmd_template.replace("{prompt_file}", str(prompt_path))
    if "{repo_dir}" in cmd:
        cmd = cmd.replace("{repo_dir}", str(repo_dir) if repo_dir else "")

    print(f"\n[IA] Enviando {prompt_path.name} -> {cmd}\n", flush=True)
    if uses_file_arg:
        proc = subprocess.run(cmd, shell=True, cwd=workdir)
    else:
        proc = subprocess.run(
            cmd,
            shell=True,
            cwd=workdir,
            input=prompt_text,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    return int(proc.returncode)


def _window_slice(
    turnos: List[Dict[str, Any]],
    focus_id: Optional[str],
    ventana: int,
) -> Tuple[int, int, List[Dict[str, Any]]]:
    """Devuelve una ventana acotada alrededor del turno actual o siguiente."""
    total = len(turnos)
    if total <= ventana or ventana <= 0:
        return 0, total, turnos
    focus_idx = 0
    if focus_id:
        for idx, t in enumerate(turnos):
            if t["id"] == focus_id:
                focus_idx = idx
                break
    start = max(0, focus_idx - 2)
    end = min(total, start + ventana)
    if end - start < ventana:
        start = max(0, end - ventana)
    return start, end, turnos[start:end]


def render_panel(
    root: Path,
    cfg: Dict[str, Any],
    usuario: Optional[str] = None,
    frame_idx: int = 0,
    ventana: int = 12,
    mensaje: str = "",
    ia_label: str = "",
) -> str:
    """Construye la vista de panel en vivo con presencia, progreso, cola y controles."""
    turnos_data = load_turnos(root)
    turnos = turnos_data.get("turnos", [])
    presencia = read_team_presence(root, cfg)
    activo_actual = find_active_turn(turnos_data)
    siguiente = find_next_pending_turn(turnos_data)

    total = len(turnos)
    completados = sum(1 for t in turnos if t.get("estado") in {"completado", "bloqueado"})
    pct = int((completados * 100) / total) if total else 0
    filled = int((completados * 20) / total) if total else 0
    bar = "#" * filled + "." * (20 - filled)

    spinner = "|/-\\"[frame_idx % 4]
    online_tags = [
        f"[{'ON' if p['activo'] else 'OFF'}] {p['usuario']}" for p in presencia
    ]
    focus = activo_actual or siguiente
    start, end, visible = _window_slice(turnos, focus["id"] if focus else None, ventana)

    lines = [
        "=" * 78,
        f"  SIGPS QA — PANEL DE TURNOS EN VIVO   [{turnos_data.get('sprint', 'Sprint 2')} | {now_local().strftime('%H:%M:%S')}]",
        "=" * 78,
        "  Equipo:   " + "  ".join(online_tags),
        f"  Progreso: [{bar}] {completados}/{total} ({pct}%)",
        "",
    ]

    if activo_actual:
        elapsed = ""
        dt_ini = parse_iso(activo_actual.get("iniciado_en"))
        if dt_ini is not None:
            secs = int(max(0, (now_local() - dt_ini).total_seconds()))
            elapsed = f" ({secs // 60:02d}:{secs % 60:02d})"
        caso_str = ",".join(activo_actual.get("casos", []))
        lines.append(
            f"  ACTIVO {spinner}: {activo_actual['id']} => {activo_actual['responsable']} | "
            f"{caso_str} | {activo_actual['proyecto']}{elapsed}"
        )
    elif siguiente:
        caso_str = ",".join(siguiente.get("casos", []))
        aviso = "  >>> TU TURNO <<<" if usuario and siguiente["responsable"] == usuario else ""
        lines.append(
            f"  SIGUIENTE: {siguiente['id']} => {siguiente['responsable']} | "
            f"{caso_str} | {siguiente['proyecto']}{aviso}"
        )
    else:
        lines.append("  ESTADO:    Todos los turnos han finalizado.")

    lines.append("")
    lines.append(f"  COLA CRONOLOGICA (mostrando {start + 1}-{end} de {total}):")
    for t in visible:
        st = t.get("estado", "pendiente")
        if st == "completado":
            mark = "OK"
        elif st == "bloqueado":
            mark = "BL"
        elif st == "en_progreso":
            mark = f"{spinner}*"
        else:
            mark = ".."
        caso_str = ",".join(t.get("casos", []))
        tu = " <- TU" if usuario and t["responsable"] == usuario and st == "pendiente" else ""
        lines.append(
            f"    [{mark:<2}] {t['id']} => {t['responsable']:<8} | {caso_str:<10} | "
            f"{t['proyecto']:<20} | {st}{tu}"
        )
    if ia_label:
        lines.append(f"  IA local: {ia_label}")
    if mensaje:
        lines.append("")
        lines.append(f"  Mensaje:  {mensaje}")
    lines.append("-" * 78)
    lines.append(
        "  Comandos: [i] iniciar  [f] forzar (sin esperar equipo)  [e] enviar a IA  [c] cerrar"
    )
    lines.append(
        "            [a] activar  [p] copiar prompt  [r / Enter] sync  [q] salir"
    )
    lines.append("=" * 78)
    return "\n".join(lines)


def print_status(root: Path, cfg: Dict[str, Any]) -> None:
    turnos_data = load_turnos(root)
    turnos = turnos_data.get("turnos", [])
    presencia = read_team_presence(root, cfg)
    activo_actual = find_active_turn(turnos_data)
    siguiente = find_next_pending_turn(turnos_data)

    print("=== PRESENCIA DEL EQUIPO ===")
    for p in presencia:
        flag = "ACTIVO  " if p["activo"] else "INACTIVO"
        print(f"  - {p['usuario']:<10} [{flag}] {p['motivo']} ({p.get('actor_git') or '-'})")

    print("\n=== TURNO ACTUAL ===")
    if activo_actual:
        print(
            f"  EN PROGRESO: {activo_actual['id']} [{activo_actual.get('version') or 'v1'} | "
            f"{activo_actual.get('fase') or '-'}] | responsable={activo_actual['responsable']} | "
            f"proyecto={activo_actual['proyecto']} | rama={activo_actual['rama_qa']} | "
            f"casos={','.join(activo_actual['casos'])}"
        )
    elif siguiente:
        print(
            f"  SIGUIENTE DISPONIBLE: {siguiente['id']} [{siguiente.get('version') or 'v1'} | "
            f"{siguiente.get('fase') or '-'}] | responsable={siguiente['responsable']} | "
            f"proyecto={siguiente['proyecto']} | rama={siguiente['rama_qa']} | "
            f"casos={','.join(siguiente['casos'])}"
        )
    else:
        print("  Todos los turnos fueron completados o cerrados.")

    focus = activo_actual or siguiente
    start, end, visible = _window_slice(turnos, focus["id"] if focus else None, 15)
    print(f"\n=== COLA DE TURNOS ({start + 1}-{end} de {len(turnos)}) ===")
    for t in visible:
        print(
            f"  {t['id']} | {t.get('version') or 'v1'} | {t['estado']:<11} | {t['responsable']:<8} | "
            f"{t['proyecto']:<20} | {','.join(t['casos'])}"
        )


def _send_turn_to_ai(
    root: Path,
    cfg: Dict[str, Any],
    args: argparse.Namespace,
    turno: Dict[str, Any],
    ia_cmd: str,
    already_active: bool = False,
) -> Tuple[str, Optional[Path]]:
    """Prepara/copia el prompt del turno activo y lo envia a la IA local si hay comando."""
    prompt_path = root / "prompts" / f"prompt_{turno['id']}_{args.usuario}.md"
    if not prompt_path.exists():
        prompt_path = build_compact_prompt(root, cfg, turno, turno.get("sha_proyecto"))
    copied = copy_to_clipboard(prompt_path.read_text(encoding="utf-8"))
    if ia_cmd:
        repo_dir = resolve_project_repo(cfg, turno["proyecto"], args.repo_dir)
        rc = launch_local_ai(ia_cmd, prompt_path, repo_dir)
        if sys.stdin and sys.stdin.isatty() and not getattr(args, "monitor", False):
            try:
                input("\n[IA] Ejecucion terminada. Pulsa Enter para volver al panel...")
            except EOFError:
                pass
        return (
            f"Turno {turno['id']} ejecutado por IA ({ia_cmd.split()[0]}, exit {rc}). Pulsa [c] para cerrar.",
            prompt_path,
        )
    pref = "Turno ya en progreso" if already_active else "Turno iniciado"
    clip_msg = "Prompt copiado al portapapeles" if copied else f"Prompt listo en {prompt_path}"
    return f"{pref} ({turno['id']}). {clip_msg}; pegalo en tu IA y al terminar pulsa [c].", prompt_path


def _panel_handle_start(
    root: Path,
    args: argparse.Namespace,
    omitir_presencia: bool,
    use_push: bool,
    ia_cmd: str,
    only_resend: bool = False,
) -> Tuple[str, Optional[Path]]:
    """Inicia el turno (o reenvia a IA si ya esta en progreso para este usuario)."""
    if not args.usuario:
        raise TurnoError("Inicia el panel con --usuario <tu_usuario> para poder iniciar turnos.")
    cfg = load_config(root)
    turnos_data = load_turnos(root)
    activo = find_active_turn(turnos_data)
    if activo:
        if activo["responsable"] != args.usuario:
            raise TurnoError(
                f"Ya existe un turno en progreso: {activo['id']} (responsable: {activo['responsable']})."
            )
        return _send_turn_to_ai(root, cfg, args, activo, ia_cmd, already_active=True)

    if only_resend:
        raise TurnoError("No hay turno activo para ti aun. Pulsa [i] o [f] para iniciarlo primero.")

    has_origin = is_git_repo(root) and has_origin_remote(root)
    ini_args = argparse.Namespace(
        usuario=args.usuario,
        turno_id=None,
        repo_dir=args.repo_dir,
        omitir_presencia=omitir_presencia,
        sync=args.sync and has_origin,
        commit=has_origin,
        push=use_push and has_origin,
    )
    cmd_iniciar(root, ini_args)
    cfg = load_config(root)
    turnos_data = load_turnos(root)
    activo = find_active_turn(turnos_data)
    if not activo:
        return "Turno iniciado.", None
    return _send_turn_to_ai(root, cfg, args, activo, ia_cmd, already_active=False)


def cmd_panel(root: Path, args: argparse.Namespace) -> int:
    cfg = load_config(root)
    if args.usuario:
        validate_member(cfg, args.usuario)

    frame_idx = 0
    notified_turn: Optional[str] = None
    ultimo_mensaje = ""
    last_prompt: Optional[Path] = None
    has_origin = is_git_repo(root) and has_origin_remote(root)
    use_push = bool(args.push or args.sync) and has_origin
    ia_cmd, ia_label = detect_local_ai_cmd(
        explicit=args.ia_cmd,
        sin_ia=getattr(args, "sin_ia", False),
    )

    try:
        while True:
            if args.sync and has_origin:
                try:
                    sync_repo(root)
                except TurnoError as exc:
                    ultimo_mensaje = f"Sync: {exc}"
            cfg = load_config(root)

            if args.beep and args.usuario:
                turnos_data = load_turnos(root)
                activo = find_active_turn(turnos_data)
                siguiente = find_next_pending_turn(turnos_data)
                if not activo and siguiente and siguiente["responsable"] == args.usuario:
                    if notified_turn != siguiente["id"]:
                        sys.stdout.write("\a")
                        notified_turn = siguiente["id"]

            output = render_panel(
                root,
                cfg,
                usuario=args.usuario,
                frame_idx=frame_idx,
                ventana=args.ventana,
                mensaje=ultimo_mensaje,
                ia_label=ia_label,
            )
            should_clear = (
                not args.una_vez
                and not getattr(args, "no_clear", False)
                and bool(sys.stdout and sys.stdout.isatty())
            )
            if should_clear:
                os.system("cls" if os.name == "nt" else "clear")
            print(output, flush=True)
            if args.una_vez:
                return 0

            if getattr(args, "monitor", False):
                key = read_key_timeout(float(args.intervalo))
                frame_idx += 1
                if not key:
                    continue
            else:
                try:
                    raw_cmd = input(
                        "Comando [i=iniciar | f=forzar | e=enviar IA | c=cerrar | a=activar | p=prompt | r/Enter=sync | q=salir]: "
                    )
                except EOFError:
                    print("\n[PANEL] Fin de entrada; saliendo.")
                    return 0
                frame_idx += 1
                key = parse_panel_command(raw_cmd)
                if key == "?":
                    ultimo_mensaje = (
                        f"Comando no reconocido '{raw_cmd.strip()}'. "
                        "Usa: i (iniciar), f (forzar), e (enviar a IA), c (cerrar), a (activar), p (prompt), r/Enter (sync), q (salir)."
                    )
                    continue

            if key == "q":
                print("\n[PANEL] Saliendo del panel.")
                return 0

            try:
                if key == "r":
                    ultimo_mensaje = f"Sync: {sync_repo(root)}"
                elif key == "a":
                    if not args.usuario:
                        raise TurnoError("Pasa --usuario <tu_usuario> para activar presencia.")
                    act_args = argparse.Namespace(
                        usuario=args.usuario,
                        commit=has_origin,
                        push=use_push,
                    )
                    cmd_activar(root, act_args)
                    ultimo_mensaje = f"Presencia de {args.usuario} actualizada" + (" y subida." if use_push else ".")
                elif key in ("i", "f", "e"):
                    ultimo_mensaje, last_prompt = _panel_handle_start(
                        root,
                        args,
                        omitir_presencia=(key == "f"),
                        use_push=use_push,
                        ia_cmd=ia_cmd,
                        only_resend=(key == "e"),
                    )
                elif key == "p":
                    if last_prompt and last_prompt.exists():
                        ok = copy_to_clipboard(last_prompt.read_text(encoding="utf-8"))
                        ultimo_mensaje = "Prompt copiado al portapapeles." if ok else f"Prompt en: {last_prompt}"
                    else:
                        turnos_data = load_turnos(root)
                        activo = find_active_turn(turnos_data)
                        if activo:
                            cand = root / "prompts" / f"prompt_{activo['id']}_{activo['responsable']}.md"
                            if cand.exists():
                                ok = copy_to_clipboard(cand.read_text(encoding="utf-8"))
                                ultimo_mensaje = "Prompt copiado al portapapeles." if ok else f"Prompt en: {cand}"
                            else:
                                ultimo_mensaje = "No hay prompt local generado aun para el turno activo."
                        else:
                            ultimo_mensaje = "Inicia un turno primero con [I] o [F]."
                elif key == "c":
                    if not args.usuario:
                        raise TurnoError("Pasa --usuario <tu_usuario> para cerrar el turno.")
                    estado_in = input("\nEstado de cierre [completado/bloqueado] (Enter = completado): ").strip().lower()
                    if not estado_in:
                        estado_in = "completado"
                    if estado_in not in ("completado", "bloqueado"):
                        raise TurnoError(f"Estado inválido: '{estado_in}'. Usa 'completado' o 'bloqueado'.")
                    nota_in = input("Nota breve (opcional): ").strip()
                    cer_args = argparse.Namespace(
                        usuario=args.usuario,
                        turno_id=None,
                        estado=estado_in,
                        nota=nota_in,
                        repo_dir=args.repo_dir,
                        sync=args.sync and has_origin,
                        commit=has_origin,
                        push=use_push,
                    )
                    cmd_cerrar(root, cer_args)
                    ultimo_mensaje = f"Turno cerrado ({estado_in})."
            except TurnoError as exc:
                ultimo_mensaje = str(exc)
    except KeyboardInterrupt:
        print("\n[PANEL] Cerrado por el usuario.")
        return 0


def cmd_status(root: Path, args: argparse.Namespace) -> int:
    if args.sync:
        print(f"[GIT] {sync_repo(root)}")
    cfg = load_config(root)
    print_status(root, cfg)
    return 0


def cmd_esperar(root: Path, args: argparse.Namespace) -> int:
    cfg = load_config(root)
    validate_member(cfg, args.usuario)
    exigir_todos = bool(cfg.get("exigir_todos_activos", True)) and not args.omitir_presencia

    while True:
        if args.sync:
            sync_repo(root)
        update_presence(root, args.usuario, estado="activo")
        turnos_data = load_turnos(root)
        activo = find_active_turn(turnos_data)
        siguiente = find_next_pending_turn(turnos_data)
        faltantes = missing_active_members(root, cfg) if exigir_todos else []

        if activo:
            if activo["responsable"] == args.usuario:
                print(f"[LISTO] Ya tienes el turno {activo['id']} en progreso ({activo['proyecto']}).")
                return 0
            msg = f"[ESPERA] Turno actual {activo['id']} en ejecución por {activo['responsable']}."
        elif not siguiente:
            print("[COMPLETO] No quedan turnos pendientes en la cola.")
            return 0
        elif siguiente["responsable"] == args.usuario:
            if not faltantes:
                print(
                    f"[TU TURNO] Puedes iniciar {siguiente['id']} ({siguiente['proyecto']}, "
                    f"rama {siguiente['rama_qa']})."
                )
                return 0
            msg = (
                f"[ESPERA] Te toca {siguiente['id']}, pero faltan integrantes activos: "
                f"{', '.join(faltantes)}."
            )
        else:
            msg = (
                f"[ESPERA] Siguiente turno {siguiente['id']} corresponde a {siguiente['responsable']}."
            )

        print(msg)
        if args.una_vez:
            return 2
        time.sleep(max(1, int(args.intervalo)))


def cmd_iniciar(root: Path, args: argparse.Namespace) -> int:
    if args.sync:
        print(f"[GIT] {sync_repo(root)}")

    cfg = load_config(root)
    validate_member(cfg, args.usuario)
    update_presence(root, args.usuario, estado="activo")

    if cfg.get("exigir_todos_activos", True) and not args.omitir_presencia:
        faltantes = missing_active_members(root, cfg)
        if faltantes:
            raise TurnoError(
                "No están todos los integrantes activos. Faltan: "
                + ", ".join(faltantes)
                + ". Pídeles ejecutar 'activar' o usa --omitir-presencia solo para pruebas."
            )

    turnos_data = load_turnos(root)
    activo = find_active_turn(turnos_data)
    if activo:
        raise TurnoError(
            f"Ya existe un turno en progreso: {activo['id']} (responsable: {activo['responsable']})."
        )

    if args.turno_id:
        objetivo = next((t for t in turnos_data["turnos"] if t["id"] == args.turno_id), None)
        if not objetivo:
            raise TurnoError(f"No existe el turno '{args.turno_id}'.")
        if objetivo["estado"] != "pendiente":
            raise TurnoError(
                f"El turno {objetivo['id']} no está pendiente (estado: {objetivo['estado']})."
            )
    else:
        objetivo = find_next_pending_turn(turnos_data)
        if not objetivo:
            raise TurnoError("No hay turnos pendientes para iniciar.")

    if objetivo["responsable"] != args.usuario:
        raise TurnoError(
            f"El turno siguiente es {objetivo['id']} y corresponde a '{objetivo['responsable']}', "
            f"no a '{args.usuario}'."
        )

    rama_qa = objetivo.get("rama_qa") or cfg.get("proyectos", {}).get(objetivo["proyecto"], {}).get("rama_qa", "")
    if not rama_qa or rama_qa in PROTECTED_BRANCHES:
        raise TurnoError(f"Rama QA inválida en turno {objetivo['id']}: '{rama_qa}'.")

    repo_dir = resolve_project_repo(cfg, objetivo["proyecto"], args.repo_dir)
    sha_proyecto: Optional[str] = None
    if repo_dir is not None:
        sha_proyecto = prepare_project_branch(repo_dir, rama_qa)
        print(f"[PROYECTO] {objetivo['proyecto']} listo en rama '{rama_qa}' (SHA {sha_proyecto[:8]})")

    objetivo["estado"] = "en_progreso"
    objetivo["iniciado_en"] = now_iso()
    objetivo["actor_git"] = git_actor_identity(root)
    if sha_proyecto:
        objetivo["sha_proyecto"] = sha_proyecto
    save_turnos(root, turnos_data)

    prompt_path = build_compact_prompt(root, cfg, objetivo, sha_proyecto)
    print(f"[INICIADO] Turno {objetivo['id']} asignado a {args.usuario}.")
    print(f"[PROMPT] Contexto compacto generado en: {prompt_path}")

    if args.commit or args.push:
        res = commit_and_push(
            root,
            ["estado/turnos.json", f"estado/presencia/{args.usuario}.json"],
            f"chore(qa-turnos): inicia {objetivo['id']} ({args.usuario})",
            push=args.push,
        )
        print(f"[GIT] {res}")
    return 0


def cmd_cerrar(root: Path, args: argparse.Namespace) -> int:
    if args.sync:
        print(f"[GIT] {sync_repo(root)}")

    cfg = load_config(root)
    validate_member(cfg, args.usuario)
    update_presence(root, args.usuario, estado="activo")

    turnos_data = load_turnos(root)
    if args.turno_id:
        objetivo = next((t for t in turnos_data["turnos"] if t["id"] == args.turno_id), None)
        if not objetivo:
            raise TurnoError(f"No existe el turno '{args.turno_id}'.")
    else:
        objetivo = find_active_turn(turnos_data)
        if not objetivo:
            raise TurnoError("No hay ningún turno en progreso para cerrar.")

    if objetivo["estado"] != "en_progreso":
        raise TurnoError(
            f"El turno {objetivo['id']} no está en progreso (estado: {objetivo['estado']})."
        )
    if objetivo["responsable"] != args.usuario:
        raise TurnoError(
            f"Solo '{objetivo['responsable']}' puede cerrar el turno {objetivo['id']}."
        )

    repo_dir = resolve_project_repo(cfg, objetivo["proyecto"], args.repo_dir)
    if repo_dir is not None:
        sha_actual = verify_project_branch_on_close(repo_dir, objetivo["rama_qa"])
        objetivo["sha_proyecto"] = sha_actual
        print(f"[PROYECTO] Verificada rama QA '{objetivo['rama_qa']}' en SHA {sha_actual[:8]}")

    objetivo["estado"] = args.estado
    objetivo["finalizado_en"] = now_iso()
    objetivo["actor_git"] = git_actor_identity(root)
    if args.nota:
        objetivo["nota"] = args.nota.strip()
    save_turnos(root, turnos_data)

    matriz_path, resumen_path, total = consolidate_results(root, cfg)
    print(f"[CERRADO] Turno {objetivo['id']} marcado como '{args.estado}'.")
    print(f"[CONSOLIDADO] {total} fila(s) -> {matriz_path.name}, {resumen_path.name}")

    siguiente = find_next_pending_turn(turnos_data)
    if siguiente:
        print(f"[SIGUIENTE] Próximo turno en cola: {siguiente['id']} ({siguiente['responsable']})")
    else:
        print("[COMPLETO] Todos los turnos de la cola han finalizado.")

    if args.commit or args.push:
        res = commit_and_push(
            root,
            [
                "estado/turnos.json",
                f"estado/presencia/{args.usuario}.json",
                f"resultados/{args.usuario}.csv",
                "evidencia",
                "reportes/matriz_maestra.csv",
                "reportes/resumen_equipo.md",
            ],
            f"chore(qa-turnos): cierra {objetivo['id']} ({args.usuario}) [{args.estado}]",
            push=args.push,
        )
        print(f"[GIT] {res}")
    return 0


def cmd_consolidar(root: Path, _args: argparse.Namespace) -> int:
    cfg = load_config(root)
    matriz_path, resumen_path, total = consolidate_results(root, cfg)
    print(f"[CONSOLIDADO] {total} fila(s) exportadas a {matriz_path} y {resumen_path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Coordinador de turnos QA para ejecución distribuida en equipo."
    )
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parent),
        help="Directorio raíz de qa-turnos (por defecto la carpeta de este script).",
    )
    sub = parser.add_subparsers(dest="comando", required=True)

    p_act = sub.add_parser("activar", help="Registra presencia activa del integrante.")
    p_act.add_argument("--usuario", required=True, help="Identificador del integrante en config.json.")
    p_act.add_argument("--commit", action="store_true", help="Crea commit local de presencia.")
    p_act.add_argument("--push", action="store_true", help="Crea commit y empuja a origin.")

    p_st = sub.add_parser("status", help="Muestra presencia del equipo y cola de turnos.")
    p_st.add_argument("--sync", action="store_true", help="Sincroniza con origin antes de leer.")

    p_pan = sub.add_parser("panel", help="Muestra panel interactivo en vivo con controles por teclado.")
    p_pan.add_argument("--usuario", help="Resalta tus turnos y habilita [I], [F], [C], [A].")
    p_pan.add_argument("--repo-dir", help="Ruta local al repo del proyecto para pasarla al iniciar/cerrar.")
    p_pan.add_argument("--ia-cmd", default=None, help="Comando de IA local al pulsar [i]/[f]/[e] (usa {prompt_file} o stdin).")
    p_pan.add_argument("--sin-ia", action="store_true", help="No autodetectar CLI de IA; solo copiar prompt al portapapeles.")
    p_pan.add_argument("--sync", action="store_true", help="Sincroniza con origin en cada refresco.")
    p_pan.add_argument("--push", action="store_true", help="Empuja a origin al pulsar [A], [I], [F] o [C].")
    p_pan.add_argument("--intervalo", type=int, default=5, help="Segundos entre refrescos en modo --monitor.")
    p_pan.add_argument("--ventana", type=int, default=12, help="Cantidad de turnos visibles alrededor del actual.")
    p_pan.add_argument("--monitor", action="store_true", help="Refresco automatico pasivo sin esperar Enter.")
    p_pan.add_argument("--no-clear", action="store_true", help="No limpiar la pantalla entre refrescos.")
    p_pan.add_argument("--una-vez", action="store_true", help="Imprime el panel una sola vez y termina.")
    p_pan.add_argument("--beep", action="store_true", help="Emite sonido de consola cuando sea tu turno.")

    p_esp = sub.add_parser("esperar", help="Espera hasta que llegue el turno del integrante.")
    p_esp.add_argument("--usuario", required=True, help="Identificador del integrante.")
    p_esp.add_argument("--intervalo", type=int, default=15, help="Segundos entre comprobaciones.")
    p_esp.add_argument("--una-vez", action="store_true", help="Comprueba una sola vez (sale 0 si toca, 2 si espera).")
    p_esp.add_argument("--sync", action="store_true", help="Sincroniza con origin en cada comprobación.")
    p_esp.add_argument("--omitir-presencia", action="store_true", help="No exigir presencia de todo el equipo.")

    p_ini = sub.add_parser("iniciar", help="Toma el turno, prepara rama QA y genera prompt compacto.")
    p_ini.add_argument("--usuario", required=True, help="Identificador del integrante.")
    p_ini.add_argument("--turno-id", help="ID específico de turno pendiente (opcional).")
    p_ini.add_argument("--repo-dir", help="Ruta local al repo del proyecto objetivo para validar rama QA.")
    p_ini.add_argument("--omitir-presencia", action="store_true", help="Permite iniciar sin esperar a todo el equipo.")
    p_ini.add_argument("--sync", action="store_true", help="Sincroniza con origin antes de iniciar.")
    p_ini.add_argument("--commit", action="store_true", help="Crea commit local al tomar el turno.")
    p_ini.add_argument("--push", action="store_true", help="Crea commit y empuja a origin.")

    p_cer = sub.add_parser("cerrar", help="Cierra el turno activo, consolida y libera el siguiente.")
    p_cer.add_argument("--usuario", required=True, help="Identificador del integrante.")
    p_cer.add_argument("--turno-id", help="ID específico de turno en progreso (opcional).")
    p_cer.add_argument("--estado", choices=("completado", "bloqueado"), default="completado")
    p_cer.add_argument("--nota", default="", help="Nota breve de cierre o bloqueo.")
    p_cer.add_argument("--repo-dir", help="Ruta local al repo del proyecto objetivo para verificar rama QA y SHA.")
    p_cer.add_argument("--sync", action="store_true", help="Sincroniza con origin antes de cerrar.")
    p_cer.add_argument("--commit", action="store_true", help="Crea commit local al cerrar el turno.")
    p_cer.add_argument("--push", action="store_true", help="Crea commit y empuja a origin.")

    sub.add_parser("consolidar", help="Une resultados/*.csv en matriz_maestra.csv y resumen_equipo.md.")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    configure_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    load_env_local(root)

    dispatch = {
        "activar": cmd_activar,
        "status": cmd_status,
        "panel": cmd_panel,
        "esperar": cmd_esperar,
        "iniciar": cmd_iniciar,
        "cerrar": cmd_cerrar,
        "consolidar": cmd_consolidar,
    }
    try:
        return dispatch[args.comando](root, args)
    except TurnoError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
