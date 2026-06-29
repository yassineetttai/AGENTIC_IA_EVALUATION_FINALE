import pytest

from src.tools import calculate_bmi, calculate_daily_calories, calculate_water_intake


class TestCalculateBMI:
    def test_bmi_normal_weight(self):
        result = calculate_bmi.invoke({"poids_kg": 72, "taille_m": 1.75})
        assert result["bmi"] == pytest.approx(23.51, abs=0.01)
        assert result["categorie"] == "Poids normal (corpulence normale)"

    def test_bmi_underweight(self):
        result = calculate_bmi.invoke({"poids_kg": 50, "taille_m": 1.75})
        assert result["bmi"] == pytest.approx(16.33, abs=0.01)
        assert result["categorie"] == "Insuffisance ponderale (maigreur)"

    def test_bmi_overweight(self):
        result = calculate_bmi.invoke({"poids_kg": 85, "taille_m": 1.75})
        assert result["bmi"] == pytest.approx(27.76, abs=0.01)
        assert result["categorie"] == "Surpoids"

    def test_bmi_obese_class1(self):
        result = calculate_bmi.invoke({"poids_kg": 95, "taille_m": 1.75})
        assert result["bmi"] == pytest.approx(31.02, abs=0.01)
        assert result["categorie"] == "Obesite moderee (classe 1)"

    def test_bmi_zero_height_raises(self):
        result = calculate_bmi.invoke({"poids_kg": 70, "taille_m": 0})
        assert "error" in result


class TestCalculateDailyCalories:
    def test_male_moderate(self):
        result = calculate_daily_calories.invoke({
            "sexe": "homme",
            "poids_kg": 75,
            "taille_cm": 180,
            "age": 30,
            "niveau_activite": "modere",
        })
        assert result["bmr"] == pytest.approx(1838.37, abs=0.5)
        assert result["calories_quotidiennes"] == pytest.approx(2849.47, abs=1)
        assert result["facteur_activite"] == 1.55

    def test_female_sedentaire(self):
        result = calculate_daily_calories.invoke({
            "sexe": "femme",
            "poids_kg": 65,
            "taille_cm": 165,
            "age": 30,
            "niveau_activite": "sedentaire",
        })
        assert result["bmr"] == pytest.approx(1429.71, abs=0.5)
        assert result["calories_quotidiennes"] == pytest.approx(1715.65, abs=1)
        assert result["facteur_activite"] == 1.2


class TestCalculateWaterIntake:
    def test_low_activity(self):
        result = calculate_water_intake.invoke({
            "poids_kg": 70,
            "activite_physique": "faible",
        })
        assert result["eau_recommandee_litres"] == pytest.approx(2.1, abs=0.01)
        assert result["verres_250ml"] == 8
        assert result["ml_par_kg"] == 30

    def test_intense_activity(self):
        result = calculate_water_intake.invoke({
            "poids_kg": 80,
            "activite_physique": "intense",
        })
        assert result["eau_recommandee_litres"] == pytest.approx(3.2, abs=0.01)
        assert result["verres_250ml"] == 13
        assert result["ml_par_kg"] == 40

    def test_moderate_activity(self):
        result = calculate_water_intake.invoke({
            "poids_kg": 65,
            "activite_physique": "moderee",
        })
        assert result["eau_recommandee_litres"] == pytest.approx(2.275, abs=0.01)
        assert result["ml_par_kg"] == 35
