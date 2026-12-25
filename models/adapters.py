"""Adapter: normalize two source schemas to kcal, protein, carbs and fat per 100 g."""


class TupleAdapter:
    def __init__(self, rows):
        self.rows = rows

    def foods(self):
        return {name: tuple(values) for name, values in self.rows.items()}


class ServingAdapter:
    def __init__(self, records):
        self.records = records

    def foods(self):
        converted = {}
        for item in self.records:
            factor = 100 / item["serving_g"]
            converted[item["name"]] = tuple(
                item[k] * factor for k in ("energy", "protein", "carbohydrate", "lipid")
            )
        return converted
