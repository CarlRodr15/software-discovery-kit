import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from docx import Document

REPO = Path(__file__).resolve().parent.parent

SKILLS = [
    "entrevista-cliente",
    "levantar-requisitos",
    "disenar-arquitectura",
    "disenar-ux",
    "planificar-proyecto",
    "generar-handoff",
    "generar-entregable-word",
]

GUIAS = [
    "00-arquitectura-del-estudio.md",
    "01-guia-descubrimiento-y-entrevistas.md",
    "02-guia-ingenieria-de-requisitos.md",
    "03-guia-arquitectura-datos-y-seguridad.md",
    "04-guia-ux-ui-y-prototipado.md",
    "05-guia-handoff-y-control-cambios.md",
    "06-guia-entregables-formales-word.md",
]

PLANTILLAS = [
    "00-cuestionario-cliente.md",
    "01-brief-y-alcance.md",
    "02-requisitos-srs.md",
    "03-arquitectura-y-datos.md",
    "04-flujos-ux-ui.md",
    "05-plan-riesgos-y-pruebas.md",
    "propuesta-cliente.md",
]


def check_no_bom(path: Path):
    raw = path.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), f"BOM detectado en {path}"


def extract_all_text(doc: Document) -> str:
    chunks = [p.text for p in doc.paragraphs]
    for t in doc.tables:
        for row in t.rows:
            for cell in row.cells:
                chunks.append(cell.text)
    for sec in doc.sections:
        for p in sec.header.paragraphs:
            chunks.append(p.text)
        for t in sec.header.tables:
            for row in t.rows:
                for cell in row.cells:
                    chunks.append(cell.text)
    return "\n".join(chunks)


def validar_estructura():
    for s in SKILLS:
        f = REPO / ".claude" / "skills" / s / "SKILL.md"
        assert f.exists(), f"Falta skill: {f}"
        check_no_bom(f)
        txt = f.read_text(encoding="utf-8")
        assert txt.startswith("---"), f"Frontmatter invalido en {f}"
        assert "disable-model-invocation: true" in txt, f"Falta proteccion de tokens en {f}"

    for g in GUIAS:
        f = REPO / "guias" / g
        assert f.exists() and f.stat().st_size > 300, f"Guia invalida o faltante: {f}"
        check_no_bom(f)

    for p in PLANTILLAS:
        f = REPO / "plantillas" / p
        assert f.exists() and f.stat().st_size > 300, f"Plantilla invalida o faltante: {f}"
        check_no_bom(f)

    ficha_path = REPO / "plantillas" / "ficha-entregable.json"
    check_no_bom(ficha_path)
    ficha = json.loads(ficha_path.read_text(encoding="utf-8"))
    for key in ("modo", "entidad_o_cliente", "color_primario"):
        assert key in ficha, f"Falta clave '{key}' en ficha-entregable.json"

    ficha_personal_path = REPO / "plantillas" / "ficha-personal.json"
    assert ficha_personal_path.exists(), "Falta plantillas/ficha-personal.json"
    check_no_bom(ficha_personal_path)
    fp = json.loads(ficha_personal_path.read_text(encoding="utf-8"))
    assert fp.get("modo") == "personal", "ficha-personal.json debe tener modo='personal'"
    for key in ("nombre_proyecto", "autor", "tipo_app", "stack_objetivo", "color_primario"):
        assert key in fp, f"Falta clave '{key}' en ficha-personal.json"

    membrete = REPO / "plantillas" / "word" / "membrete-base.docx"
    assert membrete.exists() and membrete.stat().st_size > 10000, "membrete-base.docx invalido"
    Document(str(membrete))
    print("[OK] Estructura, 7 skills, 7 guias, 7 plantillas, fichas (institucional + personal) y membrete verificados.")


def validar_privacidad_git():
    res = subprocess.run(
        ["git", "ls-files", "casos/"],
        cwd=str(REPO),
        capture_output=True,
        text=True,
        check=True,
    )
    tracked = [line.strip() for line in res.stdout.splitlines() if line.strip()]
    leaks = [x for x in tracked if x != "casos/.gitkeep"]
    assert not leaks, f"ALERTA DE PRIVACIDAD: archivos rastreados en casos/: {leaks}"
    print("[OK] Privacidad Git verificada (casos/ sin datos reales rastreados).")


def probar_exportador_word(guardar_demo: bool):
    slug = "_smoke_test_ci"
    caso_dir = REPO / "casos" / slug
    try:
        caso_dir.mkdir(parents=True, exist_ok=True)
        for p in PLANTILLAS:
            shutil.copy2(REPO / "plantillas" / p, caso_dir / p)

        base_ficha = json.loads((REPO / "plantillas" / "ficha-entregable.json").read_text(encoding="utf-8"))

        for modo in ("publico", "privado"):
            ficha = dict(base_ficha)
            ficha["modo"] = modo
            ficha["nombre_proyecto"] = f"Proyecto Demo ({modo.upper()})"
            ficha["entidad_o_cliente"] = "Entidad Municipal Demo" if modo == "publico" else "Empresa Privada Demo S.A.S."
            (caso_dir / "ficha-entregable.json").write_text(json.dumps(ficha, indent=2, ensure_ascii=False), encoding="utf-8")

            salida = caso_dir / "entregables-word" / f"demo-{modo}.docx"
            cmd = [
                sys.executable,
                str(REPO / "scripts" / "exportar-word.py"),
                "--caso",
                slug,
                "--tipo",
                "informe-integral",
                "--salida",
                str(salida),
            ]
            res = subprocess.run(cmd, cwd=str(REPO), capture_output=True, text=True)
            assert res.returncode == 0, f"Fallo exportador ({modo}): {res.stderr or res.stdout}"
            assert salida.exists() and salida.stat().st_size > 20000, f"Word vacio o no creado ({modo})"

            doc = Document(str(salida))
            assert len(doc.paragraphs) > 20, f"Pocos parrafos en Word ({modo})"
            assert len(doc.tables) >= 4, f"Faltan tablas de portada/control/firmas ({modo})"
            print(f"[OK] Exportacion Word modo '{modo}' verificada ({len(doc.paragraphs)} parrafos, {len(doc.tables)} tablas).")

            if guardar_demo:
                demo_out = REPO / "casos" / "demo-visual"
                demo_out.mkdir(parents=True, exist_ok=True)
                shutil.copy2(salida, demo_out / f"demo-entregable-{modo}.docx")

        # Prueba Modo Personal + blueprint-tecnico (sin contrato, sin firmas y sin membrete institucional)
        (caso_dir / "ficha-entregable.json").unlink(missing_ok=True)
        fp = json.loads((REPO / "plantillas" / "ficha-personal.json").read_text(encoding="utf-8"))
        fp["nombre_proyecto"] = "Mi App Personal Demo"
        (caso_dir / "ficha-personal.json").write_text(json.dumps(fp, indent=2, ensure_ascii=False), encoding="utf-8")

        salida_personal = caso_dir / "entregables-word" / "demo-personal-blueprint.docx"
        cmd_p = [
            sys.executable,
            str(REPO / "scripts" / "exportar-word.py"),
            "--caso",
            slug,
            "--tipo",
            "blueprint-tecnico",
            "--salida",
            str(salida_personal),
        ]
        res_p = subprocess.run(cmd_p, cwd=str(REPO), capture_output=True, text=True)
        assert res_p.returncode == 0, f"Fallo exportador (personal): {res_p.stderr or res_p.stdout}"
        assert salida_personal.exists() and salida_personal.stat().st_size > 15000, "Word personal vacio o no creado"

        doc_p = Document(str(salida_personal))
        full_text = extract_all_text(doc_p)
        assert len(doc_p.paragraphs) > 20, "Pocos parrafos en blueprint personal"
        assert "Constancia de Entrega y Aprobación" not in full_text, "Modo personal no debe incluir bloque de firmas"
        assert "Contrato / Proceso" not in full_text, "Modo personal no debe incluir campos contractuales"
        assert "INSERTAR LOGO" not in full_text, "Modo personal debe usar encabezado limpio sin membrete institucional"
        assert "BLUEPRINT TÉCNICO DE PRODUCTO" in full_text, "Falta encabezado de portada blueprint personal"
        print(f"[OK] Exportacion Word modo 'personal' (blueprint-tecnico) verificada ({len(doc_p.paragraphs)} parrafos, {len(doc_p.tables)} tablas).")

        if guardar_demo:
            demo_out = REPO / "casos" / "demo-visual"
            demo_out.mkdir(parents=True, exist_ok=True)
            shutil.copy2(salida_personal, demo_out / "demo-blueprint-personal.docx")
    finally:
        if caso_dir.exists():
            shutil.rmtree(caso_dir)

    if guardar_demo:
        print(f"[INFO] Copias de inspeccion guardadas en: {REPO / 'casos' / 'demo-visual'} (ignoradas por Git).")


def main():
    parser = argparse.ArgumentParser(description="Suite de validacion automatizada de software-discovery-kit.")
    parser.add_argument("--guardar-demo", action="store_true", help="Guarda copias .docx de prueba en casos/demo-visual/ para revisarlas en Word.")
    args = parser.parse_args()

    validar_estructura()
    validar_privacidad_git()
    probar_exportador_word(args.guardar_demo)
    print("\n=== TODAS LAS PRUEBAS PASARON CON EXITO ===")


if __name__ == "__main__":
    main()
