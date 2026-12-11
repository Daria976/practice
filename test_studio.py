# -*- coding: utf-8 -*-
import unittest
from python_procedural.procedural_studio import (
    calculate_project_metrics,
    select_optimal_designer,
)


class TestDesignStudioAlgorithms(unittest.TestCase):
    def test_calculate_standard_branding(self):
        hours, cost = calculate_project_metrics(
            "branding", deliverables_count=6, urgency_level="normal", has_brandbook=True
        )
        self.assertEqual(hours, 74.0)
        self.assertEqual(cost, 236800.0)

    def test_calculate_urgent_ui_ux(self):
        hours, cost = calculate_project_metrics(
            "ui_ux", deliverables_count=8, urgency_level="high", has_brandbook=False
        )
        self.assertEqual(hours, 117.6)
        self.assertEqual(cost, 558600.0)

    def test_invalid_project_type_raises(self):
        with self.assertRaises(ValueError):
            calculate_project_metrics("3d_sculpture", deliverables_count=2)

    def test_select_least_loaded_designer(self):
        staff = [
            {"id": "D-01", "name": "Дизайнер 1", "specialization": "branding", "max_capacity": 160.0, "booked_hours": 90.0},
            {"id": "D-02", "name": "Дизайнер 2", "specialization": "branding", "max_capacity": 160.0, "booked_hours": 32.0},
        ]
        chosen = select_optimal_designer(staff, "branding", 50.0)
        self.assertEqual(chosen["id"], "D-02")

    def test_no_capacity_returns_none(self):
        staff = [
            {"id": "D-01", "name": "Дизайнер 1", "specialization": "branding", "max_capacity": 100.0, "booked_hours": 85.0},
        ]
        chosen = select_optimal_designer(staff, "branding", 40.0)
        self.assertIsNone(chosen)


if __name__ == "__main__":
    unittest.main(verbosity=2)