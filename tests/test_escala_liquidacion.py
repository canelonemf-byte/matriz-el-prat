"""A1: la liquidación (ytva-5kp3) nunca debe quedar ×100 (incidencia de los ciclos 25-nov a 15-dic de 2026)."""
import collections, json, pathlib
from app.fetchers import UMBRAL_IN_EUR_HAB, normalizar_escala_liquidacion

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _fila(anio, doc, importe, eur_hab):
    return {"any": anio, "doc": doc, "codigo": "1", "concepto": "x", "importe": importe, "eur_hab": eur_hab}


def test_normaliza_solo_los_anios_x100():
    filas = [_fila(2023, "IN", 6468700227.0, 98735.0), _fila(2023, "DE", 3872112813.0, 59102.0),
             _fila(2024, "IN", 70267447.30, 1061.70), _fila(2024, "DE", 38962569.53, 588.70)]
    filas, corregidos = normalizar_escala_liquidacion(filas)
    assert corregidos == [2023]
    assert filas[0]["importe"] == 64687002.27 and filas[0]["eur_hab"] == 987.35
    assert filas[1]["importe"] == 38721128.13
    assert filas[2]["importe"] == 70267447.30 and filas[3]["eur_hab"] == 588.70


def test_escala_correcta_no_se_toca():
    filas = [_fila(2025, "IN", 1.0e8, 1600.0), _fila(2025, "DE", 9.0e7, 1400.0)]
    _, corregidos = normalizar_escala_liquidacion(filas)
    assert corregidos == [] and filas[0]["importe"] == 1.0e8


def test_datos_app_con_escala_plausible():
    d = json.loads((ROOT / "data" / "fuentes" / "app" / "liquidacio.json").read_text(encoding="utf-8"))
    in_hab = collections.defaultdict(float)
    for f in d["filas"]:
        if f["doc"] == "IN":
            in_hab[f["any"]] += f["eur_hab"]
    assert in_hab and all(v < UMBRAL_IN_EUR_HAB for v in in_hab.values()), dict(in_hab)
