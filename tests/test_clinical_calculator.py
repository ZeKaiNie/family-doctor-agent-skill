import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from clinical_calculator import (  # noqa: E402
    calculate_bmi_bmr_tdee,
    calculate_egfr,
    calculate_macronutrient_distribution,
    evaluate_cognitive_arousal_load,
)


def test_egfr_units_are_consistent():
    mg_dl = calculate_egfr(20, "male", 160 / 88.4, unit="mg/dL")
    umol_l = calculate_egfr(20, "male", 160, unit="µmol/L")
    assert mg_dl["eGFR_mL_min_1.73m2"] == pytest.approx(
        umol_l["eGFR_mL_min_1.73m2"], abs=0.1
    )
    assert umol_l["CKD_Stage"] == "CKD Stage 3a (Mildly to Moderately Decreased)"


def test_egfr_input_guards_and_unit_guard():
    with pytest.raises(ValueError):
        calculate_egfr(0, "male", 1.0)
    with pytest.raises(ValueError):
        calculate_egfr(60, "male", 0)
    with pytest.raises(ValueError):
        calculate_egfr(60, "male", 1.0, unit="mmol/L")


def test_egfr_ckd_stage_boundaries():
    assert calculate_egfr(60, "male", 0.6)["CKD_Stage"].startswith("CKD Stage 1")
    assert calculate_egfr(60, "male", 1.0)["CKD_Stage"].startswith("CKD Stage 2")
    assert calculate_egfr(60, "male", 1.7)["CKD_Stage"].startswith("CKD Stage 3a")
    assert calculate_egfr(60, "male", 1.8)["CKD_Stage"].startswith("CKD Stage 3b")
    assert calculate_egfr(60, "male", 2.5)["CKD_Stage"].startswith("CKD Stage 4")
    assert calculate_egfr(60, "male", 5.0)["CKD_Stage"].startswith("CKD Stage 5")


def test_bmi_bmr_tdee_known_values():
    result = calculate_bmi_bmr_tdee(65, 175, 20, "male", "moderate")
    assert result == {"BMI": 21.2, "BMR_kcal": 1649, "TDEE_kcal": 2556}


def test_protein_warning_uses_actual_meals():
    result = calculate_macronutrient_distribution(
        70, protein_g_per_kg=2, meals_per_day=2
    )
    assert result["daily_protein_target_g"] == 140.0
    assert result["actual_per_meal_g"] == 70.0
    assert result["colon_fermentation_warning"] is True


def test_cognitive_arousal_score_boundaries():
    low_risk = evaluate_cognitive_arousal_load(7, 100, 6, 2, 4)
    high_risk = evaluate_cognitive_arousal_load(5, 500, 2, 9, 0)
    assert low_risk["cognitive_performance_risk_index"] == 0
    assert high_risk["cognitive_performance_risk_index"] == 100
    with pytest.raises(ValueError):
        evaluate_cognitive_arousal_load(7, 100, 6, 11, 4)
