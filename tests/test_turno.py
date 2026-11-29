from __future__ import annotations

import csv
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

import turno  # noqa: E402


def _remove_readonly(func, path, _exc_info) -> None:
    os.chmod(path, stat.S_IWRITE)
    func(path)


def _git(cwd: Path, *args: str) -> str:
    proc = subprocess.run(
        ["git", *args],
        cwd=str(cwd),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=True,
    )
    return proc.stdout.strip()


class TurnoCliTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = Path(tempfile.mkdtemp(prefix="qa_turnos_test_"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp_dir, onerror=_remove_readonly)

    def _seed_workspace(self, target: Path, equipo: list[str] | None = None) -> None:
        equipo = equipo or ["walter", "juan"]
        (target / "estado" / "presencia").mkdir(parents=True, exist_ok=True)
        (target / "tareas").mkdir(parents=True, exist_ok=True)
        (target / "resultados").mkdir(parents=True, exist_ok=True)

        shutil.copy2(ROOT_DIR / "AGENTS.md", target / "AGENTS.md")
        shutil.copy2(ROOT_DIR / ".gitignore", target / ".gitignore")

        config = {
            "equipo": equipo,
            "presencia_ttl_minutos": 15,
            "exigir_todos_activos": True,
            "proyectos": {
                "sigps-app": {
                    "rama_qa": "qa/sprint-2-equipo",
                    "comando_pruebas": "php vendor/bin/phpunit",
                    "ruta_local_env": "SIGPS_APP_DIR",
                },
                "sigps-admin-portal": {
                    "rama_qa": "qa/sprint-2-equipo",
                    "comando_pruebas": "php vendor/bin/phpunit",
                    "ruta_local_env": "SIGPS_ADMIN_PORTAL_DIR",
                },
            },
        }
        (target / "config.json").write_text(
            json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

        turnos = {
            "sprint": "Sprint 2",
            "actualizado_en": None,
            "turnos": [
                {
                    "id": "T-01",
                    "responsable": "walter",
                    "proyecto": "sigps-app",
                    "rama_qa": "qa/sprint-2-equipo",
                    "casos": ["QA-INT-01", "QA-INT-02"],
                    "estado": "pendiente",
                    "iniciado_en": None,
                    "finalizado_en": None,
                    "sha_proyecto": None,
                    "actor_git": None,
                    "nota": "",
                },
                {
                    "id": "T-02",
                    "responsable": "juan",
                    "proyecto": "sigps-admin-portal",
                    "rama_qa": "qa/sprint-2-equipo",
                    "casos": ["QA-COO-01"],
                    "estado": "pendiente",
                    "iniciado_en": None,
                    "finalizado_en": None,
                    "sha_proyecto": None,
                    "actor_git": None,
                    "nota": "",
                },
                {
                    "id": "T-03",
                    "responsable": "walter",
                    "proyecto": "sigps-app",
                    "rama_qa": "qa/sprint-2-equipo",
                    "casos": ["QA-INT-06"],
                    "estado": "pendiente",
                    "iniciado_en": None,
                    "finalizado_en": None,
                    "sha_proyecto": None,
                    "actor_git": None,
                    "nota": "",
                },
            ],
        }
        (target / "estado" / "turnos.json").write_text(
            json.dumps(turnos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

        (target / "tareas" / "walter.json").write_text(
            json.dumps(
                {
                    "responsable": "walter",
                    "casos": [
                        {
                            "id": "QA-INT-01",
                            "taiga_id": 402,
                            "taiga_ref": "#287",
                            "titulo": "Autenticación",
                            "pasos": ["Abrir login", "Probar credenciales válidas"],
                            "esperado": "Acceso correcto",
                        },
                        {
                            "id": "QA-INT-02",
                            "taiga_id": 403,
                            "taiga_ref": "#288",
                            "titulo": "Roles",
                            "pasos": ["Probar permiso auxiliar"],
                            "esperado": "Acceso denegado",
                        },
                        {
                            "id": "QA-INT-06",
                            "taiga_id": 407,
                            "taiga_ref": "#292",
                            "titulo": "Asociación",
                            "pasos": ["Asociar estudiante"],
                            "esperado": "Sin duplicado",
                        },
                    ],
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        (target / "tareas" / "juan.json").write_text(
            json.dumps(
                {
                    "responsable": "juan",
                    "casos": [
                        {
                            "id": "QA-COO-01",
                            "taiga_id": 437,
                            "titulo": "Coordinación 1",
                            "pasos": ["Verificar tablero"],
                            "esperado": "Lista correcta",
                        }
                    ],
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        for member in equipo:
            with (target / "resultados" / f"{member}.csv").open(
                "w", encoding="utf-8", newline=""
            ) as fh:
                csv.writer(fh).writerow(turno.CSV_HEADERS)

    def _create_dummy_project(self, name: str) -> Path:
        proj = self.tmp_dir / name
        proj.mkdir(parents=True, exist_ok=True)
        _git(proj, "init", "-b", "main")
        _git(proj, "config", "user.name", "Proyecto Test")
        _git(proj, "config", "user.email", "proyecto@example.test")
        (proj / "README.md").write_text(f"# {name}\n", encoding="utf-8")
        _git(proj, "add", "README.md")
        _git(proj, "commit", "-m", "initial commit")
        return proj

    def test_bloqueo_si_falta_integrante_activo(self) -> None:
        ws = self.tmp_dir / "ws_bloqueo"
        self._seed_workspace(ws, equipo=["walter", "juan", "pedro"])
        self.assertEqual(turno.main(["--root", str(ws), "activar", "--usuario", "walter"]), 0)

        # Falta juan y pedro -> iniciar debe fallar con código 1
        rc = turno.main(["--root", str(ws), "iniciar", "--usuario", "walter"])
        self.assertEqual(rc, 1)

        # Verificar que el turno sigue pendiente
        data = turno.load_turnos(ws)
        self.assertEqual(data["turnos"][0]["estado"], "pendiente")

    def test_rechaza_rama_main_en_proyecto(self) -> None:
        ws = self.tmp_dir / "ws_main"
        self._seed_workspace(ws, equipo=["walter"])
        proj = self._create_dummy_project("proj_main")

        turnos = turno.load_turnos(ws)
        turnos["turnos"][0]["rama_qa"] = "main"
        turno.save_turnos(ws, turnos)

        self.assertEqual(turno.main(["--root", str(ws), "activar", "--usuario", "walter"]), 0)
        rc = turno.main(
            [
                "--root",
                str(ws),
                "iniciar",
                "--usuario",
                "walter",
                "--repo-dir",
                str(proj),
            ]
        )
        self.assertEqual(rc, 1)
        self.assertEqual(_git(proj, "rev-parse", "--abbrev-ref", "HEAD"), "main")

    def test_flujo_multi_pc_con_bare_repo_y_consolidacion(self) -> None:
        bare = self.tmp_dir / "coord.git"
        seed = self.tmp_dir / "seed"
        _git(self.tmp_dir, "init", "--bare", "-b", "main", str(bare))

        seed.mkdir()
        _git(seed, "init", "-b", "main")
        _git(seed, "config", "user.name", "Seed")
        _git(seed, "config", "user.email", "seed@example.test")
        self._seed_workspace(seed, equipo=["walter", "juan"])
        _git(seed, "add", "-A")
        _git(seed, "commit", "-m", "init qa-turnos")
        _git(seed, "remote", "add", "origin", str(bare))
        _git(seed, "push", "-u", "origin", "main")

        pc1 = self.tmp_dir / "pc1_walter"
        pc2 = self.tmp_dir / "pc2_juan"
        _git(self.tmp_dir, "clone", str(bare), str(pc1))
        _git(self.tmp_dir, "clone", str(bare), str(pc2))
        _git(pc1, "config", "user.name", "Walter Tester")
        _git(pc1, "config", "user.email", "walter@example.test")
        _git(pc2, "config", "user.name", "Juan Tester")
        _git(pc2, "config", "user.email", "juan@example.test")

        proj_app = self._create_dummy_project("sigps_app_dummy")
        proj_admin = self._create_dummy_project("sigps_admin_dummy")

        # 1. Ambos activan presencia sin conflictos
        self.assertEqual(
            turno.main(["--root", str(pc1), "activar", "--usuario", "walter", "--push"]), 0
        )
        self.assertEqual(
            turno.main(["--root", str(pc2), "activar", "--usuario", "juan", "--push"]), 0
        )

        # 2. PC2 espera turno -> código 2 (le toca a walter)
        self.assertEqual(
            turno.main(
                ["--root", str(pc2), "esperar", "--usuario", "juan", "--una-vez", "--sync"]
            ),
            2,
        )

        # 3. PC1 inicia T-01 -> cambia proj_app a qa/sprint-2-equipo y genera prompt compacto
        self.assertEqual(
            turno.main(
                [
                    "--root",
                    str(pc1),
                    "iniciar",
                    "--usuario",
                    "walter",
                    "--repo-dir",
                    str(proj_app),
                    "--sync",
                    "--push",
                ]
            ),
            0,
        )
        self.assertEqual(_git(proj_app, "rev-parse", "--abbrev-ref", "HEAD"), "qa/sprint-2-equipo")
        prompt_t01 = pc1 / "prompts" / "prompt_T-01_walter.md"
        self.assertTrue(prompt_t01.exists())
        prompt_text = prompt_t01.read_text(encoding="utf-8")
        self.assertIn("QA-INT-01", prompt_text)
        self.assertIn("QA-INT-02", prompt_text)
        self.assertIn("Graphify First", prompt_text)
        self.assertIn("CONTEXTO_PROYECTO.md", prompt_text)
        self.assertNotIn("QA-INT-06", prompt_text)
        self.assertNotIn("QA-COO-01", prompt_text)

        # 4. PC1 registra resultado y cierra T-01
        sha_app = _git(proj_app, "rev-parse", "HEAD")
        with (pc1 / "resultados" / "walter.csv").open("a", encoding="utf-8", newline="") as fh:
            csv.writer(fh).writerow(
                [
                    "QA-INT-01",
                    "v1",
                    "sigps-app",
                    "qa/sprint-2-equipo",
                    sha_app,
                    "walter",
                    "Walter Tester <walter@example.test>",
                    turno.now_iso(),
                    "APROBADA",
                    "Acceso correcto",
                    "Acceso validado en Docker",
                    "evidencia/QA-INT-01/junit.xml",
                    "",
                ]
            )
        self.assertEqual(
            turno.main(
                [
                    "--root",
                    str(pc1),
                    "cerrar",
                    "--usuario",
                    "walter",
                    "--repo-dir",
                    str(proj_app),
                    "--nota",
                    "T-01 OK",
                    "--push",
                ]
            ),
            0,
        )

        # 5. PC2 espera con --sync -> ahora recibe código 0 (ya es su turno T-02)
        self.assertEqual(
            turno.main(
                ["--root", str(pc2), "esperar", "--usuario", "juan", "--una-vez", "--sync"]
            ),
            0,
        )

        # 6. PC2 inicia y cierra T-02
        self.assertEqual(
            turno.main(
                [
                    "--root",
                    str(pc2),
                    "iniciar",
                    "--usuario",
                    "juan",
                    "--repo-dir",
                    str(proj_admin),
                    "--sync",
                    "--push",
                ]
            ),
            0,
        )
        self.assertEqual(_git(proj_admin, "rev-parse", "--abbrev-ref", "HEAD"), "qa/sprint-2-equipo")
        sha_admin = _git(proj_admin, "rev-parse", "HEAD")
        with (pc2 / "resultados" / "juan.csv").open("a", encoding="utf-8", newline="") as fh:
            csv.writer(fh).writerow(
                [
                    "QA-COO-01",
                    "v1",
                    "sigps-admin-portal",
                    "qa/sprint-2-equipo",
                    sha_admin,
                    "juan",
                    "Juan Tester <juan@example.test>",
                    turno.now_iso(),
                    "FALLIDA",
                    "Lista correcta",
                    "Faltó columna estado",
                    "evidencia/QA-COO-01/log.txt",
                    "INC-01",
                ]
            )
        self.assertEqual(
            turno.main(
                [
                    "--root",
                    str(pc2),
                    "cerrar",
                    "--usuario",
                    "juan",
                    "--repo-dir",
                    str(proj_admin),
                    "--nota",
                    "T-02 con 1 incidencia",
                    "--push",
                ]
            ),
            0,
        )

        # 7. Verificar consolidación final en matriz_maestra.csv y resumen_equipo.md
        matriz_path = pc2 / "reportes" / "matriz_maestra.csv"
        resumen_path = pc2 / "reportes" / "resumen_equipo.md"
        self.assertTrue(matriz_path.exists())
        self.assertTrue(resumen_path.exists())

        with matriz_path.open("r", encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        self.assertEqual(len(rows), 2)
        self.assertEqual([r["caso_id"] for r in rows], ["QA-COO-01", "QA-INT-01"])
        self.assertEqual(rows[0]["estado"], "FALLIDA")
        self.assertEqual(rows[1]["estado"], "APROBADA")

        resumen_txt = resumen_path.read_text(encoding="utf-8")
        self.assertIn("APROBADA: 1, FALLIDA: 1, BLOQUEADA: 0, PENDIENTE: 0", resumen_txt)
        self.assertIn("Consolidado en:", resumen_txt)

    def test_carga_env_local(self) -> None:
        ws = self.tmp_dir / "ws_env"
        ws.mkdir(parents=True, exist_ok=True)
        (ws / ".env.local").write_text(
            "# comentario\nQA_TEST_ENV_A=valor_desde_env\nQA_TEST_ENV_B=no_sobrescribir\n",
            encoding="utf-8",
        )
        old_a = os.environ.pop("QA_TEST_ENV_A", None)
        old_b = os.environ.get("QA_TEST_ENV_B")
        os.environ["QA_TEST_ENV_B"] = "valor_previo"
        try:
            turno.load_env_local(ws)
            self.assertEqual(os.environ.get("QA_TEST_ENV_A"), "valor_desde_env")
            self.assertEqual(os.environ.get("QA_TEST_ENV_B"), "valor_previo")
        finally:
            os.environ.pop("QA_TEST_ENV_A", None)
            if old_a is not None:
                os.environ["QA_TEST_ENV_A"] = old_a
            if old_b is None:
                os.environ.pop("QA_TEST_ENV_B", None)
            else:
                os.environ["QA_TEST_ENV_B"] = old_b

    def test_catalogo_real_88_turnos_individuales(self) -> None:
        cfg = turno.load_config(ROOT_DIR)
        turnos_data = turno.load_turnos(ROOT_DIR)
        turnos = turnos_data["turnos"]
        self.assertEqual(len(turnos), 88)
        self.assertEqual([t["id"] for t in turnos], [f"QA-{i:02d}" for i in range(1, 89)])

        por_usuario: dict[str, set[str]] = {}
        for member in cfg["equipo"]:
            data = turno.read_json(ROOT_DIR / "tareas" / f"{member}.json")
            por_usuario[member] = {c["id"] for c in data["casos"]}

        vistos: set[str] = set()
        for t in turnos:
            resp = t["responsable"]
            self.assertIn(resp, cfg["equipo"])
            self.assertIn(t["proyecto"], cfg["proyectos"])
            self.assertNotIn(t["rama_qa"], turno.PROTECTED_BRANCHES)
            self.assertEqual(len(t["casos"]), 1)
            cid = t["casos"][0]
            self.assertIn(cid, por_usuario[resp], f"{cid} falta en tareas/{resp}.json")
            self.assertNotIn(cid, vistos, f"{cid} duplicado en turnos.json")
            vistos.add(cid)

        self.assertEqual(len(vistos), 88)

    def test_panel_una_vez(self) -> None:
        import io
        from contextlib import redirect_stdout

        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = turno.main(["--root", str(ROOT_DIR), "panel", "--una-vez"])
        self.assertEqual(rc, 0)
        out = buf.getvalue()
        self.assertIn("PANEL DE TURNOS EN VIVO", out)
        self.assertIn("0/88", out)
        self.assertIn("QA-01 => walter", out)

    def test_panel_muestra_controles_y_mensaje(self) -> None:
        cfg = turno.load_config(ROOT_DIR)
        rendered = turno.render_panel(
            ROOT_DIR,
            cfg,
            usuario="walter",
            frame_idx=1,
            ventana=8,
            mensaje="Prompt copiado al portapapeles",
        )
        self.assertIn("[i] iniciar", rendered)
        self.assertIn("[f] forzar", rendered)
        self.assertIn("[c] cerrar", rendered)
        self.assertIn("[q] salir", rendered)
        self.assertIn("Mensaje:  Prompt copiado al portapapeles", rendered)

    def test_panel_interactivo_reconoce_comandos(self) -> None:
        from unittest import mock

        self.assertEqual(turno.parse_panel_command("i"), "i")
        self.assertEqual(turno.parse_panel_command("Iniciar"), "i")
        self.assertEqual(turno.parse_panel_command("F"), "f")
        self.assertEqual(turno.parse_panel_command("cerrar"), "c")
        self.assertEqual(turno.parse_panel_command("e"), "e")
        self.assertEqual(turno.parse_panel_command("ia"), "e")
        self.assertEqual(turno.parse_panel_command("salir"), "q")
        self.assertEqual(turno.parse_panel_command(""), "r")
        self.assertEqual(turno.parse_panel_command("otra-cosa"), "?")

        ws = self.tmp_dir / "ws_panel_cmd"
        self._seed_workspace(ws, equipo=["walter", "juan"])
        with mock.patch("builtins.input", side_effect=["a", "f", "q"]):
            rc = turno.main(
                ["--root", str(ws), "panel", "--usuario", "walter", "--no-clear", "--sin-ia"]
            )
        self.assertEqual(rc, 0)
        turnos_data = turno.load_turnos(ws)
        self.assertEqual(turnos_data["turnos"][0]["estado"], "en_progreso")
        self.assertEqual(turnos_data["turnos"][0]["responsable"], "walter")

    def test_panel_reenvia_ia_si_turno_ya_en_progreso(self) -> None:
        from unittest import mock

        ws = self.tmp_dir / "ws_panel_resend"
        self._seed_workspace(ws, equipo=["walter", "juan"])
        self.assertEqual(
            turno.main(
                ["--root", str(ws), "iniciar", "--usuario", "walter", "--omitir-presencia"]
            ),
            0,
        )
        marker = self.tmp_dir / "ai_seen.txt"
        dummy_cmd = (
            f'"{sys.executable}" -c "import pathlib, sys; '
            f'txt = sys.stdin.read(); assert \'QA-INT-01\' in txt; '
            f'pathlib.Path(r\'{marker}\').write_text(\'ok\', encoding=\'utf-8\')"'
        )
        with mock.patch("builtins.input", side_effect=["f", "q"]):
            rc = turno.main(
                [
                    "--root",
                    str(ws),
                    "panel",
                    "--usuario",
                    "walter",
                    "--no-clear",
                    "--ia-cmd",
                    dummy_cmd,
                ]
            )
        self.assertEqual(rc, 0)
        self.assertTrue(marker.exists())
        self.assertEqual(marker.read_text(encoding="utf-8"), "ok")

        marker.unlink()
        with mock.patch("builtins.input", side_effect=["e", "q"]):
            rc2 = turno.main(
                [
                    "--root",
                    str(ws),
                    "panel",
                    "--usuario",
                    "walter",
                    "--no-clear",
                    "--ia-cmd",
                    dummy_cmd,
                ]
            )
        self.assertEqual(rc2, 0)
        self.assertTrue(marker.exists())

    def test_launch_local_ai_con_comando_dummy(self) -> None:
        prompt_file = self.tmp_dir / "prompt_demo.md"
        prompt_file.write_text("# Demo prompt\n", encoding="utf-8")
        cmd = f'"{sys.executable}" -c "import pathlib, sys; p = pathlib.Path(sys.argv[1]); assert p.is_file()" "{{prompt_file}}"'
        rc = turno.launch_local_ai(cmd, prompt_file)
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
