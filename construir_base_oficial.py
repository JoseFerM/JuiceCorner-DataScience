"""
Construye y valida la Base Oficial Auditada en `base_oficial/` para Juice Corner BD.

Centraliza los datos modificados y auditados en Etapa 1 (insumos, recetas,
COGS unitario, desempeno S0 y estado de resultados) dejando una base unica,
ordenada y verificada para Optimización LP (PuLP), Finanzas, Marketing y BI.

Uso:
    python construir_base_oficial.py               # Sincroniza y valida desde resultados_modelizacion/
    python construir_base_oficial.py --recalcular  # Re-ejecuta los scripts Etapa 1 antes de sincronizar
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "dataset"
RES_DIR = ROOT / "resultados_modelizacion"
BASE_DIR = ROOT / "base_oficial"
AUDIT_DIR = BASE_DIR / "auditoria"

EXCEL_FIN_PATH = ROOT / "Docs" / "05_Finanzas_y_Marketing" / "JUICE_FIN_NOV2026.xlsx"

TERMINOS_EXCEL_ER = {
    "Ventas brutas a precio de lista": "Ventas brutas a precio de lista",
    "(-) Descuentos de linea": "(-) Rebajas en productos",
    "Subtotal neto (base S0)": "Subtotal neto (base S0)",
    "(-) Cupones": "(-) Cupones",
    "Ventas netas": "Ventas netas",
    "(-) COGS real auditado": "(-) Costo de ingredientes (total)",
    "Margen bruto post-cupon": "Margen bruto post-cupon (Ventas netas - Costo de ingredientes)",
    "Margen bruto pre-cupon": "Margen bruto pre-cupon (Subtotal neto - Costo de ingredientes)",
    "(-) OPEX Opcion A (26%)": "(-) Gastos fijos y operativos (26%)",
    "EBIT (ganancia operativa neta)": "Ganancia final del negocio",
    "Punto de equilibrio (BDT)": "Punto de equilibrio (BDT)",
    "Punto de equilibrio (unidades)": "Punto de equilibrio (unidades)",
}

ETAPA1_SCRIPTS = [
    "auditar_insumos_etapa1.py",
    "generar_costos_bangladesh.py",
    "calcular_estado_resultados.py",
]

COPIAS_PRINCIPALES = {
    "catalogo_insumos_dhaka_etapa1.csv": "01_insumos_catalogo.csv",
    "recetas_bangladesh_real.csv": "02_recetas_productos.csv",
    "costos_productos_bangladesh_real.csv": "03_costos_y_margenes_productos.csv",
    "productos_oficiales_s0.csv": "04_productos_oficiales_s0.csv",
    "estado_resultados_s0.csv": "05_estado_resultados_s0.csv",
}

COPIAS_AUDITORIA = [
    "auditoria_insumos_originales.csv",
    "chequeos_calidad_oc.csv",
    "impacto_correcciones_recetas.csv",
]


def ejecutar_etapa1() -> None:
    """Re-ejecuta los scripts de Etapa 1 para regenerar los CSVs fuente."""
    for script in ETAPA1_SCRIPTS:
        script_path = ROOT / script
        if not script_path.exists():
            raise FileNotFoundError(f"No se encontró el script requerido: {script_path}")
        print(f"-> Ejecutando {script}...")
        res = subprocess.run([sys.executable, str(script_path)], cwd=str(ROOT), check=False)
        if res.returncode != 0:
            raise RuntimeError(f"Fallo la ejecucion de {script} (codigo {res.returncode})")


def sincronizar_archivos() -> None:
    """Copia las tablas oficiales y respaldos de auditoria a base_oficial/."""
    BASE_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)

    for src_name, dst_name in COPIAS_PRINCIPALES.items():
        src = RES_DIR / src_name
        if not src.exists():
            raise FileNotFoundError(f"Falta archivo fuente en resultados_modelizacion/: {src}")
        shutil.copy2(src, BASE_DIR / dst_name)

    for name in COPIAS_AUDITORIA:
        src = RES_DIR / name
        if not src.exists():
            raise FileNotFoundError(f"Falta respaldo de auditoria en resultados_modelizacion/: {src}")
        shutil.copy2(src, AUDIT_DIR / name)

    # Enriquecer 05_estado_resultados_s0.csv con la nomenclatura exacta de JUICE_FIN_NOV2026.xlsx
    er_path = BASE_DIR / "05_estado_resultados_s0.csv"
    er_df = pd.read_csv(er_path)
    er_df.insert(
        1,
        "termino_financiero_excel",
        er_df["concepto"].map(TERMINOS_EXCEL_ER).fillna(er_df["concepto"]),
    )
    er_df.to_csv(er_path, index=False)


def construir_tabla_optimizacion_lp() -> pd.DataFrame:
    """Genera 06_parametros_optimizacion_lp.csv uniendo costos, S0 y cotas por tramo."""
    costos = pd.read_csv(BASE_DIR / "03_costos_y_margenes_productos.csv")
    s0 = pd.read_csv(BASE_DIR / "04_productos_oficiales_s0.csv")
    prod_raw = pd.read_csv(DATA_DIR / "products.csv")[["id", "category_id", "is_seasonal"]]

    merged = (
        s0.merge(
            costos[
                [
                    "product_id",
                    "costo_ingred_bdt",
                    "costo_merma_12pct_bdt",
                    "costo_empaque_bdt",
                    "food_cost_pct",
                    "margen_lista_bdt",
                    "margen_efectivo_bdt",
                ]
            ],
            on="product_id",
            how="inner",
        )
        .merge(prod_raw, left_on="product_id", right_on="id", how="left")
        .drop(columns=["id"])
    )

    def _cotas_tramo(margen_lista_pct: float) -> tuple[str, float, float]:
        if margen_lista_pct < 45.0:
            return ("EXCLUIR_PROMO", 0.0, 0.0)
        if margen_lista_pct < 60.0:
            return ("LIMITAR_PROMO", 0.0, 0.05)
        return ("PROMOVER", 0.0, 0.12)

    cotas = merged["margen_lista_pct"].apply(_cotas_tramo)
    merged["regla_politica_s1"] = [c[0] for c in cotas]
    merged["d_min_sugerido"] = [c[1] for c in cotas]
    merged["d_max_sugerido"] = [c[2] for c in cotas]

    orden_cols = [
        "product_id",
        "category_id",
        "categoria",
        "producto",
        "is_seasonal",
        "precio_lista_bdt",
        "precio_efectivo_bdt",
        "costo_ingred_bdt",
        "costo_merma_12pct_bdt",
        "costo_empaque_bdt",
        "cogs_unitario_bdt",
        "food_cost_pct",
        "margen_lista_bdt",
        "margen_lista_pct",
        "margen_efectivo_bdt",
        "margen_efectivo_pct",
        "tramo_margen",
        "regla_politica_s1",
        "d_min_sugerido",
        "d_max_sugerido",
        "unidades",
        "subtotal_neto_bdt",
        "descuento_linea_bdt",
        "descuento_linea_pct",
        "cogs_total_bdt",
        "margen_bruto_bdt",
        "participacion_unidades_pct",
        "participacion_margen_pct",
    ]
    merged = merged[orden_cols].sort_values("product_id").reset_index(drop=True)
    merged.to_csv(BASE_DIR / "06_parametros_optimizacion_lp.csv", index=False)
    return merged


def construir_resumen_json(lp_df: pd.DataFrame) -> None:
    """Genera base_financiera_auditada.json con los KPIs globales y metas S1."""
    er = pd.read_csv(BASE_DIR / "05_estado_resultados_s0.csv").set_index("concepto")
    insumos = pd.read_csv(BASE_DIR / "01_insumos_catalogo.csv")

    resumen = {
        "proyecto": "Juice Corner BD (Dhaka, Bangladesh)",
        "moneda": "BDT",
        "periodo_base_s0": {
            "fecha_inicio": "2026-01-11",
            "fecha_fin": "2026-06-21",
            "dias": 162,
            "ordenes": 1000000,
            "unidades_totales": int(lp_df["unidades"].sum()),
        },
        "catalogo": {
            "total_productos": int(len(lp_df)),
            "total_insumos": int(len(insumos)),
            "insumos_originales_validados": int((insumos["estado"] == "VALIDADO").sum()),
            "insumos_originales_corregidos": int((insumos["estado"] == "CORREGIDO").sum()),
            "insumos_nuevos_documentados": int((insumos["estado"] == "NUEVO_DOCUMENTADO").sum()),
            "empaques_documentados": int((insumos["estado"] == "EMPAQUE_DOCUMENTADO").sum()),
            "merma_fresca_pct": 12.0,
        },
        "resultados_s0": {
            "ventas_brutas_lista_bdt": float(er.loc["Ventas brutas a precio de lista", "valor_bdt"]),
            "descuentos_linea_bdt": abs(float(er.loc["(-) Descuentos de linea", "valor_bdt"])),
            "subtotal_neto_bdt": float(er.loc["Subtotal neto (base S0)", "valor_bdt"]),
            "cupones_bdt": abs(float(er.loc["(-) Cupones", "valor_bdt"])),
            "ventas_netas_bdt": float(er.loc["Ventas netas", "valor_bdt"]),
            "cogs_real_auditado_bdt": abs(float(er.loc["(-) COGS real auditado", "valor_bdt"])),
            "margen_bruto_pre_cupon_bdt": float(er.loc["Margen bruto pre-cupon", "valor_bdt"]),
            "margen_bruto_post_cupon_bdt": float(er.loc["Margen bruto post-cupon", "valor_bdt"]),
            "margen_bruto_post_cupon_pct_subtotal": float(er.loc["Margen bruto post-cupon", "pct_subtotal_neto"]),
            "margen_bruto_post_cupon_pct_ventas_netas": float(er.loc["Margen bruto post-cupon", "pct_ventas_netas"]),
            "opex_26pct_bdt": abs(float(er.loc["(-) OPEX Opcion A (26%)", "valor_bdt"])),
            "ebit_bdt": float(er.loc["EBIT (ganancia operativa neta)", "valor_bdt"]),
            "ebit_pct_ventas_netas": float(er.loc["EBIT (ganancia operativa neta)", "pct_ventas_netas"]),
            "punto_equilibrio_bdt": float(er.loc["Punto de equilibrio (BDT)", "valor_bdt"]),
            "punto_equilibrio_unidades": float(er.loc["Punto de equilibrio (unidades)", "valor_bdt"]),
            "descuento_total_pct_subtotal": round(
                (abs(float(er.loc["(-) Descuentos de linea", "valor_bdt"]))
                 + abs(float(er.loc["(-) Cupones", "valor_bdt"])))
                / float(er.loc["Subtotal neto (base S0)", "valor_bdt"])
                * 100.0,
                2,
            ),
        },
        "metas_s1": {
            "descuento_total_max_pct_subtotal": 5.00,
            "margen_bruto_post_cupon_min_pct_subtotal": 50.50,
            "margen_bruto_post_cupon_min_pct_ventas_netas": 51.75,
            "ebit_min_pct_ventas_netas": 25.00,
            "productos_bajo_45pct_en_promo": 0,
        },
        "excel_financiero_oficial": {
            "archivo": "Docs/05_Finanzas_y_Marketing/JUICE_FIN_NOV2026.xlsx",
            "hojas": ["products", "ingredients", "Estado_Resultados", "Supuestos"],
            "equivalencia_terminos": {
                "Precio de carta": "precio_lista_bdt",
                "Costo de ingredientes (unitario)": "cogs_unitario_bdt",
                "Rebajas en productos": "descuento_linea_bdt",
                "Costo de ingredientes (total)": "cogs_total_bdt",
                "Gastos fijos y operativos (26%)": "opex_26pct_bdt",
                "Ganancia final del negocio": "ebit_bdt",
                "Situacion actual": "S0 (base 162 dias)",
                "Meta": "S1 (politica objetivo)",
            },
        },
    }

    with open(BASE_DIR / "base_financiera_auditada.json", "w", encoding="utf-8") as fh:
        json.dump(resumen, fh, indent=2, ensure_ascii=False)


def validar_integridad() -> None:
    """Verifica consistencia referencial y cuadres contables de base_oficial/."""
    insumos = pd.read_csv(BASE_DIR / "01_insumos_catalogo.csv")
    recetas = pd.read_csv(BASE_DIR / "02_recetas_productos.csv")
    costos = pd.read_csv(BASE_DIR / "03_costos_y_margenes_productos.csv")
    s0 = pd.read_csv(BASE_DIR / "04_productos_oficiales_s0.csv")
    er = pd.read_csv(BASE_DIR / "05_estado_resultados_s0.csv").set_index("concepto")
    lp = pd.read_csv(BASE_DIR / "06_parametros_optimizacion_lp.csv")

    assert len(insumos) == 45, f"Se esperaban 45 insumos, hay {len(insumos)}"
    assert insumos["ingredient_id"].is_unique, "ingredient_id duplicado en 01_insumos_catalogo.csv"
    assert insumos["precio_final_bdt"].notna().all(), "Hay precios nulos en 01_insumos_catalogo.csv"

    assert len(costos) == 20 and len(s0) == 20 and len(lp) == 20, "Los productos oficiales deben ser 20"

    ids_insumos = set(insumos["ingredient_id"].tolist()) | {0}  # 0 = Merma fresca (12%)
    ids_receta = set(recetas["ingredient_id"].tolist())
    faltantes = ids_receta - ids_insumos
    assert not faltantes, f"Insumos en recetas ausentes del catalogo: {faltantes}"

    cogs_por_receta = recetas.groupby("product_id")["costo_linea_bdt"].sum().round(2)
    cogs_tabla = costos.set_index("product_id")["cogs_unitario_bdt"].round(2)
    diff_cogs = (cogs_por_receta - cogs_tabla).abs().max()
    assert diff_cogs <= 0.03, f"Descuadre entre suma de recetas y COGS unitario: {diff_cogs}"

    cogs_total_s0 = float(s0["cogs_total_bdt"].sum())
    cogs_er = abs(float(er.loc["(-) COGS real auditado", "valor_bdt"]))
    assert abs(cogs_total_s0 - cogs_er) <= 1.0, (
        f"Descuadre COGS S0 ({cogs_total_s0}) vs Estado Resultados ({cogs_er})"
    )

    sub_s0 = float(s0["subtotal_neto_bdt"].sum())
    sub_er = float(er.loc["Subtotal neto (base S0)", "valor_bdt"])
    assert abs(sub_s0 - sub_er) <= 1.0, (
        f"Descuadre Subtotal S0 ({sub_s0}) vs Estado Resultados ({sub_er})"
    )

    if EXCEL_FIN_PATH.exists():
        try:
            import openpyxl

            wb = openpyxl.load_workbook(EXCEL_FIN_PATH, data_only=True)
            ws_er = wb["Estado_Resultados"]
            excel_vals = {
                ws_er.cell(r, 1).value: ws_er.cell(r, 2).value
                for r in range(5, 15)
                if ws_er.cell(r, 1).value is not None
            }
            raw_ganancia = excel_vals.get("Ganancia final del negocio")
            if raw_ganancia is not None:
                ganancia_excel = float(raw_ganancia)
                ebit_csv = float(er.loc["EBIT (ganancia operativa neta)", "valor_bdt"])
                assert abs(ganancia_excel - ebit_csv) <= 1.0, (
                    f"Descuadre Ganancia final Excel ({ganancia_excel}) vs EBIT CSV ({ebit_csv})"
                )
                excel_ok = "OK (exacto)"
            else:
                excel_ok = "Pendiente de cache (abrir y guardar en Excel)"
        except ImportError:
            excel_ok = "Omitido"
    else:
        excel_ok = "Omitido"

    print("OK - Validacion de integridad superada:")
    print(f"  - Insumos catalogados: {len(insumos)} (IDs 1..45)")
    print(f"  - Lineas de receta: {len(recetas)} para {len(costos)} productos")
    print(f"  - Diferencia max receta vs COGS unitario: {diff_cogs:.4f} BDT")
    print(f"  - Unidades S0: {int(s0['unidades'].sum()):,}")
    print(f"  - Subtotal neto S0: {sub_s0:,.2f} BDT")
    print(f"  - COGS total S0: {cogs_total_s0:,.2f} BDT")
    print(f"  - Cuadre con JUICE_FIN_NOV2026.xlsx: {excel_ok}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Construye y valida base_oficial/")
    parser.add_argument(
        "--recalcular",
        action="store_true",
        help="Re-ejecuta los scripts de Etapa 1 antes de sincronizar base_oficial/",
    )
    args = parser.parse_args()

    if args.recalcular:
        ejecutar_etapa1()

    sincronizar_archivos()
    lp_df = construir_tabla_optimizacion_lp()
    construir_resumen_json(lp_df)
    validar_integridad()
    print(f"\nBase oficial lista en: {BASE_DIR}")


if __name__ == "__main__":
    main()
