# -*- coding: utf-8 -*-
"""
Family Doctor Agent Skill 3.0 - Clinical, Nutritional, Fitness & Circadian Calculator
"""

import math

def calculate_egfr(age: int, sex: str, creatinine_mg_dl: float, unit: str = "mg/dL") -> dict:
    """
    使用 CKD-EPI 2021 无种族系数公式计算估算肾小球滤过率（eGFR）。

    creatinine_mg_dl: 血清肌酐数值，默认单位为 mg/dL。
    unit: ``mg/dL`` 或 ``umol/L``（大小写不敏感，也接受 ``µmol/L``）。
        输入为 umol/L 时，函数会先除以 88.4 转换为 mg/dL。
    age: 年龄，必须在 1–120 岁范围内。
    """
    normalized_unit = unit.lower().replace("μ", "µ")
    if normalized_unit not in {"mg/dl", "umol/l", "µmol/l"}:
        raise ValueError("unit must be 'mg/dL' or 'umol/L'")
    if creatinine_mg_dl <= 0:
        raise ValueError("creatinine must be greater than 0")
    if not 1 <= age <= 120:
        raise ValueError("age must be between 1 and 120")

    if normalized_unit in {"umol/l", "µmol/l"}:
        creatinine_mg_dl /= 88.4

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

def calculate_macronutrient_distribution(
    weight_kg: float,
    goal: str = "maintenance",
    protein_g_per_kg: float = 1.6,
    meals_per_day: int = None,
) -> dict:
    """
    Calculates target daily protein intake and its per-meal distribution.

    ``recommended_min_meals`` uses 40 g as the recommended maximum per meal.
    ``meals_per_day`` represents the user's actual number of meals; when it is
    omitted, the recommended minimum is used for the warning calculation.
    """
    protein_total_g = round(weight_kg * protein_g_per_kg, 1)
    max_optimal_single_meal = 40.0
    recommended_meals = math.ceil(protein_total_g / max_optimal_single_meal)
    if meals_per_day is None:
        meals_per_day = recommended_meals
    if meals_per_day <= 0:
        raise ValueError("meals_per_day must be greater than 0")
    actual_per_meal_g = round(protein_total_g / meals_per_day, 1)

    return {
        "daily_protein_target_g": protein_total_g,
        "protein_per_kg": protein_g_per_kg,
        "recommended_min_meals": recommended_meals,
        "max_single_meal_protein_g": max_optimal_single_meal,
        "actual_per_meal_g": actual_per_meal_g,
        "colon_fermentation_warning": actual_per_meal_g > max_optimal_single_meal,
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

def evaluate_cognitive_arousal_load(
    sleep_hours: float,
    caffeine_mg: float,
    caffeine_hours_before_test: float,
    exam_anxiety_1_10: int,
    aerobic_days_per_week: int,
) -> dict:
    """
    Estimates cognitive performance risk from sleep, caffeine, anxiety, and exercise.

    This is a transparent 0–100 screening score, not a clinical measurement:
    sleep <6 h adds 30 (6–<7 h adds 15), caffeine >400 mg adds 20
    (>200 mg adds 10), caffeine within 4 h of the test adds 15, anxiety 8–10
    adds 25 (5–7 adds 15), and 0 aerobic days adds 10 (1–2 days adds 5).
    """
    if sleep_hours < 0 or caffeine_mg < 0 or caffeine_hours_before_test < 0:
        raise ValueError("sleep, caffeine, and timing values cannot be negative")
    if not 1 <= exam_anxiety_1_10 <= 10:
        raise ValueError("exam_anxiety_1_10 must be between 1 and 10")
    if not 0 <= aerobic_days_per_week <= 7:
        raise ValueError("aerobic_days_per_week must be between 0 and 7")

    contributions = {
        "sleep": 30 if sleep_hours < 6 else 15 if sleep_hours < 7 else 0,
        "caffeine_dose": 20 if caffeine_mg > 400 else 10 if caffeine_mg > 200 else 0,
        "caffeine_timing": 15 if caffeine_hours_before_test < 4 else 0,
        "exam_anxiety": 25 if exam_anxiety_1_10 >= 8 else 15 if exam_anxiety_1_10 >= 5 else 0,
        "aerobic_activity": 10 if aerobic_days_per_week == 0 else 5 if aerobic_days_per_week <= 2 else 0,
    }
    risk_index = min(100, sum(contributions.values()))
    recommendations = []
    if contributions["sleep"]:
        recommendations.append("优先保证至少 7 小时睡眠")
    if contributions["caffeine_dose"] or contributions["caffeine_timing"]:
        recommendations.append("减少咖啡因总量，并避免在考试前 4 小时内大量摄入")
    if contributions["exam_anxiety"]:
        recommendations.append("考前进行慢呼吸或其他放松练习")
    if contributions["aerobic_activity"]:
        recommendations.append("逐步增加每周有氧活动")
    if not recommendations:
        recommendations.append("维持当前睡眠、咖啡因、运动与压力管理习惯")

    return {
        "cognitive_performance_risk_index": risk_index,
        "contributions": contributions,
        "recommendations": recommendations,
    }

if __name__ == "__main__":
    print("--- eGFR Test ---")
    print(calculate_egfr(60, "male", 1.2))
    print(calculate_egfr(20, "male", 160, unit="umol/L"))
    print("--- BMI & TDEE Test ---")
    print(calculate_bmi_bmr_tdee(65, 175, 20, "male", "moderate"))
    print("--- Protein Test ---")
    print(calculate_macronutrient_distribution(65, "hypertrophy", 2.15))
    print(calculate_macronutrient_distribution(70, "hypertrophy", 2.0, meals_per_day=2))
    print("--- Sleep Risk Test ---")
    print(evaluate_sleep_circadian_risk(1.0, 8.0, 60))
    print("--- Cognitive Arousal Test ---")
    print(evaluate_cognitive_arousal_load(5.5, 450, 2, 8, 0))
