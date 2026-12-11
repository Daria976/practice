# -*- coding: utf-8 -*-
"""
Процедурная реализация алгоритмов расчёта трудоёмкости, сметной стоимости
и оптимального распределения проектов в студии графического дизайна.
"""

from typing import List, Dict, Optional, Tuple

# Базовые ставки и коэффициенты сложности по типам дизайн-проектов
SERVICE_TARIFFS: Dict[str, Dict[str, float]] = {
    "branding": {"base_hours": 40.0, "hourly_rate": 3200.0, "base_complexity": 1.25},
    "ui_ux": {"base_hours": 60.0, "hourly_rate": 3800.0, "base_complexity": 1.40},
    "packaging": {"base_hours": 35.0, "hourly_rate": 3000.0, "base_complexity": 1.15},
    "motion": {"base_hours": 45.0, "hourly_rate": 4100.0, "base_complexity": 1.35},
}


def calculate_project_metrics(
    project_type: str,
    deliverables_count: int,
    urgency_level: str = "normal",
    has_brandbook: bool = False,
) -> Tuple[float, float]:
    """
    Процедурный расчёт плановой трудоёмкости (в часах) и итоговой сметы (в руб.).
    Сложность: O(1).
    """
    if project_type not in SERVICE_TARIFFS:
        raise ValueError(f"Неизвестный тип дизайн-проекта: {project_type}")
    if deliverables_count <= 0:
        raise ValueError("Количество носителей/экранов должно быть положительным")

    tariff = SERVICE_TARIFFS[project_type]
    base_hours = tariff["base_hours"]
    hourly_rate = tariff["hourly_rate"]
    complexity = tariff["base_complexity"]

    # Учёт масштаба (дополнительные макеты сверх базовых 3 единиц)
    extra_units = max(0, deliverables_count - 3)
    scale_factor = 1.0 + 0.08 * extra_units

    # Учёт разработки гайдлайна / дизайн-системы
    guideline_bonus = 12.0 if has_brandbook else 0.0

    # Коэффициент срочности
    urgency_map = {"normal": 1.0, "high": 1.25, "critical": 1.5}
    urgency_coef = urgency_map.get(urgency_level, 1.0)

    total_hours = round((base_hours * complexity * scale_factor + guideline_bonus), 2)
    total_cost = round(total_hours * hourly_rate * urgency_coef, 2)
    return total_hours, total_cost


def select_optimal_designer(
    designers: List[Dict],
    required_spec: str,
    required_hours: float,
) -> Optional[Dict]:
    """
    Процедурный алгоритм подбора наименее загруженного профильного дизайнера.
    Сложность: O(N), где N — численность штата дизайнеров студии.
    """
    best_designer = None
    min_load_ratio = float("inf")

    for designer in designers:
        if designer["specialization"] != required_spec:
            continue
        free_hours = designer["max_capacity"] - designer["booked_hours"]
        if free_hours < required_hours:
            continue

        load_ratio = designer["booked_hours"] / designer["max_capacity"]
        if load_ratio < min_load_ratio:
            min_load_ratio = load_ratio
            best_designer = designer

    return best_designer


def process_studio_orders(
    orders: List[Dict], designers: List[Dict]
) -> List[Dict]:
    """
    Пакетная обработка входящих заявок студии графического дизайна.
    Сложность: O(M * N), где M — число заявок, N — число дизайнеров.
    """
    results = []
    for order in orders:
        hours, cost = calculate_project_metrics(
            project_type=order["type"],
            deliverables_count=order["units"],
            urgency_level=order.get("urgency", "normal"),
            has_brandbook=order.get("brandbook", False),
        )
        assigned = select_optimal_designer(designers, order["type"], hours)

        if assigned is not None:
            assigned["booked_hours"] = round(assigned["booked_hours"] + hours, 2)
            status = "ASSIGNED"
            executor_name = assigned["name"]
        else:
            status = "QUEUED_NO_CAPACITY"
            executor_name = "Не назначен (требуется аутсорсинг)"

        results.append(
            {
                "order_id": order["id"],
                "client": order["client"],
                "type": order["type"],
                "planned_hours": hours,
                "estimated_cost_rub": cost,
                "status": status,
                "assigned_designer": executor_name,
            }
        )
    return results


if __name__ == "__main__":
    staff = [
        {"id": "D-01", "name": "Соколова А.В.", "specialization": "branding", "max_capacity": 160.0, "booked_hours": 64.0},
        {"id": "D-02", "name": "Морозов И.С.", "specialization": "branding", "max_capacity": 160.0, "booked_hours": 40.0},
        {"id": "D-03", "name": "Лебедева М.К.", "specialization": "ui_ux", "max_capacity": 160.0, "booked_hours": 80.0},
        {"id": "D-04", "name": "Волков Д.А.", "specialization": "packaging", "max_capacity": 140.0, "booked_hours": 50.0},
    ]

    incoming_orders = [
        {"id": "PRJ-101", "client": "ООО «ТехноСфера»", "type": "branding", "units": 6, "urgency": "normal", "brandbook": True},
        {"id": "PRJ-102", "client": "АО «ФинПлатформа»", "type": "ui_ux", "units": 8, "urgency": "high", "brandbook": False},
        {"id": "PRJ-103", "client": "ООО «ЭкоФуд»", "type": "packaging", "units": 4, "urgency": "normal", "brandbook": False},
    ]

    schedule = process_studio_orders(incoming_orders, staff)
    for item in schedule:
        print(json.dumps(item, ensure_ascii=False))