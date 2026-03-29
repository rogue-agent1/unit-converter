import argparse

UNITS = {
    "length": {"m":1, "km":1000, "cm":0.01, "mm":0.001, "mi":1609.344, "ft":0.3048, "in":0.0254, "yd":0.9144, "nm":1852},
    "weight": {"kg":1, "g":0.001, "mg":1e-6, "lb":0.453592, "oz":0.0283495, "ton":1000, "st":6.35029},
    "temp": {"c":"c", "f":"f", "k":"k"},
    "volume": {"l":1, "ml":0.001, "gal":3.78541, "qt":0.946353, "pt":0.473176, "cup":0.236588, "floz":0.0295735, "tbsp":0.0147868, "tsp":0.00492892},
    "speed": {"mps":1, "kph":0.277778, "mph":0.44704, "knot":0.514444, "fps":0.3048},
    "data": {"b":1, "kb":1024, "mb":1048576, "gb":1073741824, "tb":1099511627776},
    "time": {"s":1, "ms":0.001, "us":1e-6, "ns":1e-9, "min":60, "hr":3600, "day":86400, "week":604800},
}

def convert(val, from_u, to_u):
    for cat, units in UNITS.items():
        if from_u in units and to_u in units:
            if cat == "temp":
                c = val if from_u == "c" else (val-32)*5/9 if from_u == "f" else val-273.15
                if to_u == "c": return c
                if to_u == "f": return c*9/5+32
                return c + 273.15
            return val * units[from_u] / units[to_u]
    return None

def main():
    p = argparse.ArgumentParser(description="Unit converter")
    p.add_argument("value", type=float)
    p.add_argument("from_unit")
    p.add_argument("to_unit")
    p.add_argument("--list", action="store_true")
    args = p.parse_args()
    result = convert(args.value, args.from_unit.lower(), args.to_unit.lower())
    if result is not None:
        print(f"{args.value} {args.from_unit} = {result:.6g} {args.to_unit}")
    else:
        print("Unknown conversion. Categories:")
        for cat, units in UNITS.items():
            print(f"  {cat}: {', '.join(units.keys())}")

if __name__ == "__main__":
    main()
