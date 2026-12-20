"""Pruebas de precisión matemática, estadística y casos límite en analítica, IA y cálculos tributarios.

Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España (ORCID 0000-0001-8601-1963), con asistencia de IA.
Licencia: MIT.
"""
from __future__ import annotations

import math
import pandas as pd
import pytest

from app import analitica as A, ia
from matriz_el_prat import calculos as C


def test_totales_anuales_solo_ingresos_o_gastos():
    df_in = pd.DataFrame([{"any": 2025, "doc": "IN", "codigo": "1", "concepto": "Directos", "importe": 1000.0, "eur_hab": 10.0}])
    t = A.totales_anuales(df_in)
    assert len(t) == 1
    assert t.iloc[0]["ingresos"] == 1000.0
    assert t.iloc[0]["gastos"] == 0.0
    assert t.iloc[0]["saldo"] == 1000.0
    assert t.iloc[0]["poblacion"] == 100.0

    df_de = pd.DataFrame([{"any": 2025, "doc": "DE", "codigo": "1", "concepto": "Personal", "importe": 500.0, "eur_hab": 0.0}])
    t2 = A.totales_anuales(df_de)
    assert t2.iloc[0]["ingresos"] == 0.0
    assert t2.iloc[0]["gastos"] == 500.0
    assert t2.iloc[0]["saldo"] == -500.0
    assert math.isnan(t2.iloc[0]["gasto_por_hab"])


def test_deflactar_edge_cases(monkeypatch):
    monkeypatch.setattr(A, "cargar", lambda _: {"anual": {"2025": {"media": 115.0, "meses": 6}}})
    s, base = A.deflactar(pd.Series([100.0]), pd.Series([2025]))
    assert s is None and base is None

    monkeypatch.setattr(A, "cargar", lambda _: {"anual": {"2024": {"media": 100.0, "meses": 12}, "2025": {"media": 105.0, "meses": 12}}})
    s_bad, b_bad = A.deflactar(pd.Series([100.0]), pd.Series([2024]), base=1999)
    assert s_bad is None and b_bad is None

    s_ok, b_ok = A.deflactar(pd.Series([100.0, 210.0]), pd.Series([2024, 2025]), base=2025)
    assert b_ok == 2025
    assert pytest.approx(s_ok.iloc[0], rel=1e-9) == 105.0
    assert pytest.approx(s_ok.iloc[1], rel=1e-9) == 210.0


def test_tendencia_log_tcrit_y_edge_cases():
    # Cuantil t_0.975 exacto para df=13 (n=15) y df=40
    assert pytest.approx(A._t_crit_95(13), abs=1e-4) == 2.1604
    assert pytest.approx(A._t_crit_95(40), abs=1e-3) == 2.0211

    # Serie constante -> r2 == 1.0 y crecimiento 0
    tl = A.tendencia_log([2020, 2021, 2022, 2023], [100.0, 100.0, 100.0, 100.0])
    assert tl is not None
    assert pytest.approx(tl["crecimiento_anual"], abs=1e-9) == 0.0
    assert pytest.approx(tl["r2"], abs=1e-9) == 1.0

    # Años idénticos -> sxx == 0 -> None (sin ZeroDivisionError)
    assert A.tendencia_log([2025, 2025, 2025, 2025], [100.0, 200.0, 300.0, 400.0]) is None

    # Valores NaN / <= 0 filtrados de forma segura
    assert A.tendencia_log([2020, 2021, 2022, 2023], [float("nan"), 0.0, -5.0, 100.0]) is None


def test_anomalias_contratos_grupo_unitario_y_obras():
    # Grupo con 1 sola fila no debe dejar z=NaN y debe respetar umbral 40.000 € en OBRAS/OBRES
    df = pd.DataFrame([
        {"organo": "Ajuntament", "any": 2025, "expediente": "E1", "objeto": "Privat", "procedimiento": "Menor", "tipo": "10. PRIVAT", "adjudicatario": "A SL", "importe": 16000.0},
        {"organo": "Ajuntament", "any": 2025, "expediente": "E2", "objeto": "Obra", "procedimiento": "Contracte menor", "tipo": "OBRAS", "adjudicatario": "B SA", "importe": 35000.0},
        {"organo": "Ajuntament", "any": 2025, "expediente": "E3", "objeto": "Obra alta", "procedimiento": "Contracte menor", "tipo": "OBRAS", "adjudicatario": "C SA", "importe": 45000.0},
    ])
    anom = A.anomalias_contratos(df)
    assert set(anom["expediente"]) == {"E1", "E3"}
    assert not anom["z"].isna().any()

    # Todos importes <= 0 -> DataFrame vacío sin ValueError
    df_zero = df.assign(importe=0.0)
    assert A.anomalias_contratos(df_zero).empty


def test_fraccionamiento_con_nan():
    df = pd.DataFrame([
        {"organo": "Aj", "any": 2025, "procedimiento": "Contracte menor", "adjudicatario": None, "importe": 10000.0},
        {"organo": "Aj", "any": 2025, "procedimiento": "Contracte menor", "adjudicatario": "EMPRESA SL", "importe": 6000.0},
        {"organo": "Aj", "any": 2025, "procedimiento": "Contracte menor", "adjudicatario": "EMPRESA SL", "importe": 6000.0},
        {"organo": "Aj", "any": 2025, "procedimiento": "Contracte menor", "adjudicatario": "EMPRESA SL", "importe": 6000.0},
    ])
    f = A.fraccionamiento(df)
    assert len(f) == 1
    assert f.iloc[0]["adjudicatario"] == "EMPRESA SL"
    assert f.iloc[0]["total"] == 18000.0


def test_zscore_variaciones_vacio_y_constante():
    z, ult = A.zscore_variaciones(pd.DataFrame(columns=["any", "doc", "nombre", "importe"]))
    assert z.empty and ult is None

    df_const = pd.DataFrame([
        {"any": 2023, "doc": "CF", "nombre": "Area A", "importe": 100.0},
        {"any": 2024, "doc": "CF", "nombre": "Area A", "importe": 100.0},
        {"any": 2025, "doc": "CF", "nombre": "Area A", "importe": 100.0},
    ])
    z2, ult2 = A.zscore_variaciones(df_const)
    assert ult2 == 2025
    assert z2.empty  # std == 0 -> no inf ni NaN en salida


def test_formacion_ordenada():
    df = pd.DataFrame([
        {"any": 2025, "nivel": 4, "codigo": "160200", "concepto": "Formación", "importe": 68611.10},
        {"any": 2023, "nivel": 4, "codigo": "160200", "concepto": "Formación", "importe": 65000.0},
        {"any": 2026, "nivel": 4, "codigo": "160200", "concepto": "Formación", "importe": 15413.91},
    ])
    f = A.formacion(df)
    assert list(f.index) == [2023, 2025, 2026]


def test_ia_valor_espacios_nbsp():
    assert ia._valor("13 232 683,17", None) == pytest.approx(13232683.17)
    assert ia._valor("15 414", None) == pytest.approx(15414.0)
    fuentes = "Sobrante 2025: 13.232.683,17 €"
    assert ia.validar("El sobrante fue de 13 232 683,17 € [0]", fuentes) == []


def test_calculos_validaciones_estrictas():
    with pytest.raises(ValueError):
        C.cuota_ibi(100000, clase="inexistente")
    with pytest.raises(ValueError):
        C.cuota_ibi(-1000, clase="urbana")
    with pytest.raises(ValueError):
        C.cuota_ibi(100000, bonificacion_pct=120.0)
    with pytest.raises(ValueError):
        C.base_implicita(100000, 0.6199, 0.6199)
    with pytest.raises(ValueError):
        C.tasa_residuos_pxg(tarifa_base=100, coste_servicio_total=0, recaudacion_prevista=100)
    with pytest.raises(ValueError):
        C.tasa_residuos_pxg(tarifa_base=100, bonificacion_pct=-5.0)


def test_streamlit_todas_las_paginas_sin_excepciones():
    from streamlit.testing.v1 import AppTest

    from pathlib import Path
    app_path = Path(__file__).resolve().parents[1] / "app" / "main.py"
    at = AppTest.from_file(str(app_path), default_timeout=30)
    at.run()
    assert not at.exception
    for pagina in at.sidebar.radio[0].options:
        at.sidebar.radio[0].set_value(pagina).run()
        assert not at.exception, f"Error en {pagina}: {at.exception}"
