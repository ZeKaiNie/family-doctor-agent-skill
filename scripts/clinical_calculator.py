# -*- coding: utf-8 -*-
"""
Family Doctor Agent Skill 3.0 - Clinical, Nutritional, Fitness & Circadian Calculator
"""

import math

def calculate_egfr(age: int, sex: str, creatinine_mg_dl: float) -> dict:
    """
    Calculates eGFR using CKD-EPI (2021) race-free formula.
    creatinine_mg_dl: Serum creatinine in mg/dL (if in umol/L, divide by 88.4)
    """
    if sex.lower() in ['female', 'f', '女']:
        kappa = 0.7
        alpha = -0.241
        gender_mult = 1.012
    else:
        kappa = 0.9
        alpha = -0.302
        gender_mult = 1.0

    scr_k = creatinine_mg_dl / kappa
    min_val = min(scr_k, 1.0) ** alpha
    max_val = max(scr_k, 1.0) ** -1.200
    age_factor = 0.9938 ** age
    
    egfr = 142 * min_val * max_val * age_factor * gender_mult
    egfr = round(egfr, 1)

    if egfr >= 90:
        stage = "CKD Stage 1 (Normal or High)"
    elif egfr >= 60:
        stage = "CKD Stage 2 (Mildly Decreased)"
    elif egfr >= 45:
        stage = "CKD Stage 3a (Mildly to Moderately Decreased)"
    elif egfr >= 30:
        stage = "CKD Stage 3b (Moderately to Severely Decreased)"
    elif egfr >= 15:
        stage = "CKD Stage 4 (Severely Decreased)"
    else:
        stage = "CKD Stage 5 (Kidney Failure)"

    return {
        "eGFR_mL_min_1.73m2": egfr,
        "CKD_Stage": stage
    }

def calculate_bmi_bmr_tdee(weight_kg: float, height_cm: float, age: int, sex: str, activity_level: str = "moderate") -> dict:
    """
    Calculates BMI, BMR (Mifflin-St Jeor), and TDEE.
    """
    bmi = round(weight_kg / ((height_cm / 100) ** 2), 1)
    
    if sex.lower() in ['female', 'f', '女']:
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 161
    else:
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5

    activity_multipliers = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725,
        "extra_active": 1.9
    }
    mult = activity_multipliers.get(activity_level.lower(), 1.4)
    tdee = round(bmr * mult)

    return {
        "BMI": bmi,
        "BMR_kcal": round(bmr),
        "TDEE_kcal": tdee
    }

def calculate_macronutrient_distribution(weight_kg: float, goal: str = "maintenance", protein_g_per_kg: float = 1.6) -> dict:
    """
    Calculates target daily protein, fat, and carbohydrate intake.
    """
    protein_total_g = round(weight_kg * protein_g_per_kg, 1)
    max_single_meal_protein = 35.0  # Optimal small-intestine absorption window
    recommended_meals = math.ceil(protein_total_g / max_single_meal_protein)

    return {
        "daily_protein_target_g": protein_total_g,
        "protein_per_kg": protein_g_per_kg,
        "recommended_min_meals": recommended_meals,
        "max_single_meal_protein_g": max_single_meal_protein,
        "colon_fermentation_warning": (protein_total_g / recommended_meals) > 45.0
    }

def evaluate_sleep_circadian_risk(sleep_time_hour: float, wake_time_hour: float, bed_phone_minutes: int) -> dict:
    """
    Evaluates circadian rhythm disruption, melatonin suppression, and brain fog risk.
    sleep_time_hour: e.g., 1.0 for 1:00 AM
    """
    late_sleep_risk = (sleep_time_hour >= 0.5 or sleep_time_hour <= 4.0)
    total_sleep = (wake_time_hour - sleep_time_hour) if wake_time_hour > sleep_time_hour else (24 - sleep_time_hour + wake_time_hour)
    
    brain_fog_score = 0
    if late_sleep_risk:
        brain_fog_score += 40
    if total_sleep < 7.0:
        brain_fog_score += 30
    if bed_phone_minutes >= 30:
        brain_fog_score += 30

    return {
        "total_sleep_hours": round(total_sleep, 1),
        "late_sleep_risk": late_sleep_risk,
        "bed_phone_penalty": bed_phone_minutes >= 30,
        "brain_fog_risk_index": brain_fog_score,
        "recommendation": "Advance bedtime to before 23:30. Reduce screen time upon waking to restore cortisol awakening response."
    }

if __name__ == "__main__":
    print("--- eGFR Test ---")
    print(calculate_egfr(60, "male", 1.2))
    print("--- BMI & TDEE Test ---")
    print(calculate_bmi_bmr_tdee(65, 175, 20, "male", "moderate"))
    print("--- Protein Test ---")
    print(calculate_macronutrient_distribution(65, "hypertrophy", 2.15))
    print("--- Sleep Risk Test ---")
    print(evaluate_sleep_circadian_risk(1.0, 8.0, 60))
