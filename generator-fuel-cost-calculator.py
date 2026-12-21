# Day 76 - 2026-12-21
# Generator Fuel Cost Calculator
# Practical everyday tool: generator ghontay koto litre tel khay,
# dine koto ghonta chole ar tel er dam dile dine/mashe koto litre
# tel lagbe ar khoroch koto hobe seta hisab kore dey. Tel khawar
# poriman generator er size ar load onujayi alada hoy - nijer
# generator er manual ba bastob hisab theke litre/gonta dite hobe.

import argparse
import math


def fuel_summary(litres_per_hour, hours_per_day, days=30,
                 fuel_price_taka_per_litre=None, tank_litres=None):
    """Mot tel (litre), khoroch ar tank refill hisab kore."""
    if litres_per_hour <= 0:
        raise ValueError("litre/gonta 0 er beshi hote hobe")
    if hours_per_day <= 0 or hours_per_day > 24:
        raise ValueError("dine ghonta 0 er beshi ar 24 er beshi na")
    if days <= 0:
        raise ValueError("din songkhya 0 er beshi hote hobe")
    if tank_litres is not None and tank_litres <= 0:
        raise ValueError("tank er size 0 er beshi hote hobe")
    daily_litres = litres_per_hour * hours_per_day
    total_litres = daily_litres * days
    result = {
        "litres_per_hour": litres_per_hour,
        "hours_per_day": hours_per_day,
        "days": days,
        "daily_litres": round(daily_litres, 2),
        "total_litres": round(total_litres, 2),
    }
    if fuel_price_taka_per_litre is not None:
        result["daily_cost_taka"] = round(
            daily_litres * fuel_price_taka_per_litre, 2)
        result["total_cost_taka"] = round(
            total_litres * fuel_price_taka_per_litre, 2)
        result["cost_per_hour_taka"] = round(
            litres_per_hour * fuel_price_taka_per_litre, 2)
    if tank_litres is not None:
        result["tank_litres"] = tank_litres
        result["tank_lasts_days"] = round(tank_litres / daily_litres, 2)
        result["refills"] = math.ceil(total_litres / tank_litres)
    return result


def run_tests():
    # Ghontay 1.5 litre, dine 4 ghonta -> dine 6 litre, 30 dine 180 litre
    # Tel 105 taka/litre -> dine 630 taka, mot 18900 taka, ghontay 157.5
    # 20 litre tank -> 3.33 din jabe, 30 dine 9 bar refill (180/20)
    s = fuel_summary(1.5, 4, fuel_price_taka_per_litre=105,
                     tank_litres=20)
    assert s["daily_litres"] == 6
    assert s["total_litres"] == 180
    assert s["daily_cost_taka"] == 630
    assert s["total_cost_taka"] == 18900
    assert s["cost_per_hour_taka"] == 157.5
    assert s["tank_lasts_days"] == 3.33
    assert s["refills"] == 9
    # Ghontay 0.8 litre, dine 2 ghonta, 7 din -> dine 1.6, mot 11.2 litre
    s = fuel_summary(0.8, 2, days=7)
    assert s["daily_litres"] == 1.6
    assert s["total_litres"] == 11.2
    # Ghontay 3 litre, dine 8 ghonta, 1 din -> 24 litre
    s = fuel_summary(3, 8, days=1)
    assert s["total_litres"] == 24
    print("All tests passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Generator Fuel Cost Calculator")
    parser.add_argument("--test", action="store_true", help="run tests")
    args = parser.parse_args()

    if args.test:
        run_tests()
    else:
        print("Generator Fuel Cost Calculator - generator er tel khoroch")
        print("(litre/gonta nijer generator er manual/load onujayi dio)")
        examples = [
            ("Ghontay 1.5 litre, dine 4 ghonta, 30 din, tel 105 taka/litre, "
             "20 litre tank",
             fuel_summary(1.5, 4, fuel_price_taka_per_litre=105,
                          tank_litres=20)),
            ("Ghontay 0.8 litre, dine 2 ghonta, 7 din",
             fuel_summary(0.8, 2, days=7)),
        ]
        for label, s in examples:
            print(f"\n{label}:")
            print(f"  Dine tel: {s['daily_litres']} litre")
            print(f"  {s['days']} dine mot: {s['total_litres']} litre")
            if "total_cost_taka" in s:
                print(f"  Ghontay khoroch: {s['cost_per_hour_taka']} taka, "
                      f"dine {s['daily_cost_taka']} taka, "
                      f"mot {s['total_cost_taka']} taka")
            if "tank_litres" in s:
                print(f"  {s['tank_litres']} litre tank {s['tank_lasts_days']}"
                      f" din jabe, mot {s['refills']} bar refill lagbe")
