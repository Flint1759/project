"""Illustrative ingredient values per 100 g (kcal, protein, carbs, fat).
Weights are edible weights. Grains, pulses, meat and fish are cooked."""

import json
from dataclasses import dataclass
from pathlib import Path
from typing import NamedTuple

from .adapters import ServingAdapter, TupleAdapter
from .everyday import EVERYDAY, STAPLES

PER_100G = {
    "oats": (380, 13, 68, 7),
    "blueberries": (57, 0.7, 14, 0.3),
    "walnuts": (654, 15, 14, 65),
    "oat milk": (46, 1, 7, 1.5),
    "strawberries": (32, 0.7, 8, 0.3),
    "granola": (450, 10, 66, 16),
    "bread": (250, 10, 45, 4),
    "egg": (155, 13, 1, 11),
    "mango": (60, 0.8, 15, 0.4),
    "chia": (486, 17, 42, 31),
    "chickpeas": (164, 9, 27, 3),
    "tomato": (18, 1, 4, 0.2),
    "cucumber": (15, 0.7, 4, 0.1),
    "quinoa": (120, 4, 21, 2),
    "olive oil": (884, 0, 0, 100),
    "rice": (130, 2.7, 28, 0.3),
    "broccoli": (35, 2.4, 7, 0.4),
    "tofu": (144, 17, 3, 9),
    "carrot": (41, 0.9, 10, 0.2),
    "tuna": (116, 26, 0, 1),
    "pasta": (158, 6, 31, 1),
    "salmon": (206, 22, 0, 12),
    "potato": (93, 2.5, 21, 0.1),
    "lentils": (116, 9, 20, 0.4),
    "spinach": (23, 3, 4, 0.4),
    "rice noodles": (109, 2, 25, 0.2),
    "apple": (52, 0.3, 14, 0.2),
    "peanut butter": (588, 25, 20, 50),
    "hummus": (166, 8, 14, 10),
    "lemon": (29, 1, 9, 0.3),
}
records = json.loads(
    Path(__file__).with_name("servings.json").read_text(encoding="utf8")
)
FOODS = TupleAdapter(PER_100G).foods() | ServingAdapter(records).foods()

FOODS.update(STAPLES)
FOODS.update(
    {
        "beef": (220, 26, 0, 13),
        "cheese": (340, 24, 2, 26),
        "pepper": (31, 1, 6, 0),
        "lettuce": (16, 1, 3, 0),
        "feta": (264, 14, 4, 21),
        "banana bread": (326, 5, 55, 11),
        "olives": (115, 1, 6, 11),
        "curry": (110, 2, 12, 6),
        "lasagna": (155, 10, 15, 6),
    }
)
SLOTS = ("Breakfast", "Lunch", "Dinner", "Snack")

DATA = [
    (
        "Blueberry banana oats",
        10,
        "oats:65,banana:100,blueberries:70,walnuts:15,oat milk:180",
        "Simmer the oats in oat milk until creamy. Slice the banana and finish with berries and crumbled walnuts.",
    ),
    (
        "Strawberry crunch",
        5,
        "Greek yogurt:220,strawberries:140,granola:60",
        "Slice the strawberries. Layer them with yogurt and add granola just before serving.",
    ),
    (
        "Avocado egg toast",
        12,
        "bread:100,avocado:90,egg:100,lemon:10",
        "Toast the bread. Mash avocado with lemon and spread over toast. Top with sliced hard-boiled eggs.",
    ),
    (
        "Mango chia pot",
        15,
        "chia:40,mango:180,oat milk:240,banana:90",
        "Whisk chia into oat milk. Stir again after five minutes and chill until thick. Top with diced mango and banana.",
    ),
    (
        "Garden chickpea bowl",
        12,
        "chickpeas:160,quinoa:170,tomato:100,cucumber:100,olive oil:10,lemon:20",
        "Dice the vegetables. Fold into quinoa and drained chickpeas. Dress with lemon juice and oil.",
    ),
    (
        "Golden chicken & rice",
        15,
        "chicken:150,rice:210,broccoli:150,olive oil:8",
        "Warm the cooked chicken and rice. Slice the chicken and serve over rice with steamed broccoli and a drizzle of oil.",
    ),
    (
        "Avocado tofu bowl",
        18,
        "tofu:160,rice:170,avocado:70,carrot:80,cucumber:60",
        "Brown tofu cubes in a nonstick pan. Arrange over warm rice with grated carrot, avocado and cucumber slices.",
    ),
    (
        "Tomato tuna fusilli",
        10,
        "tuna:130,pasta:240,tomato:120,olive oil:12,lemon:15",
        "Flake drained tuna. Toss with cooked fusilli and halved tomatoes. Finish with lemon and oil.",
    ),
    (
        "Lemon salmon plate",
        20,
        "salmon:160,broccoli:180,potato:260,olive oil:8,lemon:20",
        "Crisp cooked potato wedges in oil. Add steamed broccoli and cooked salmon. Squeeze lemon over the plate.",
    ),
    (
        "Tuscan lentil stew",
        20,
        "lentils:280,tomato:240,spinach:90,olive oil:15,quinoa:110",
        "Soften diced tomato in oil. Add cooked lentils and a splash of water. Simmer for ten minutes and fold in spinach. Serve over quinoa.",
    ),
    (
        "Garden tofu noodles",
        15,
        "rice noodles:240,tofu:180,broccoli:120,carrot:70,olive oil:8",
        "Sear tofu in oil. Stir in steamed vegetables and cooked rice noodles. Toss until warm throughout.",
    ),
    (
        "Harvest chicken bowl",
        12,
        "chicken:150,avocado:80,quinoa:190,tomato:100,cucumber:80,lemon:15",
        "Slice cooked chicken and avocado. Spoon quinoa into a bowl, add diced vegetables and chicken, then dress with lemon.",
    ),
    (
        "Berry blush smoothie",
        5,
        "blueberries:80,strawberries:110,banana:90,oat milk:130",
        "Blend the fruit with chilled oat milk. Add ice for a thicker texture.",
    ),
    (
        "Apple & peanut dip",
        4,
        "apple:180,peanut butter:30",
        "Core the apple and cut into thin wedges. Serve with peanut butter for dipping.",
    ),
    (
        "Carrot hummus plate",
        6,
        "carrot:150,hummus:110,olive oil:4",
        "Peel the carrot and cut into sticks. Swirl hummus onto a plate and finish with oil.",
    ),
    (
        "Mango sunshine",
        5,
        "mango:160,banana:90,oat milk:150",
        "Freeze the sliced banana ahead of time. Blend with diced mango and oat milk until smooth.",
    ),
]


class Nutrients(NamedTuple):
    kcal: float
    protein: float
    carbs: float
    fat: float

    def scale(self, factor):
        return Nutrients(*(v * factor for v in self))


def total(values):
    return Nutrients(*(sum(column) for column in zip(Nutrients(0, 0, 0, 0), *values)))


@dataclass(frozen=True)
class Recipe:
    id: int
    name: str
    minutes: int
    grams: dict
    method: str

    @property
    def slot(self):
        return SLOTS[(self.id % 16) // 4]

    @property
    def nutrients(self):
        return total(Nutrients(*FOODS[k]).scale(g / 100) for k, g in self.grams.items())

    @property
    def tags(self):
        keys = set(self.grams)
        tags = ["Budget"] if 16 <= self.id < 32 else []
        if not keys & {"chicken", "tuna", "salmon", "beef", "lasagna"}:
            tags.append("Vegetarian")
            if not keys & {
                "egg",
                "Greek yogurt",
                "milk",
                "cottage cheese",
                "cheese",
                "feta",
                "banana bread",
            }:
                tags.append("Vegan")
        if not keys & {
            "Greek yogurt",
            "milk",
            "cottage cheese",
            "cheese",
            "feta",
            "banana bread",
        }:
            tags.append("No dairy listed")
        if self.nutrients.protein >= 25:
            tags.append("25g+ protein")
        if self.minutes <= 12:
            tags.append("Quick")
        return tags


RECIPES = [
    Recipe(
        i,
        name,
        t,
        {k: int(v) for k, v in (item.split(":") for item in raw.split(","))},
        method,
    )
    for i, (name, t, raw, method) in enumerate(DATA + EVERYDAY)
]



SPECIALS = [
    (
        "Pepper Shakshuka",
        1490,
        dict(egg=100, tomato=180, pepper=80, bread=65, **{"olive oil": 7}),
    ),
    ("Cheese Omelet", 1390, dict(egg=100, cheese=40, bread=60, tomato=80)),
    (
        "Strawberry Muesli",
        1250,
        dict(granola=70, strawberries=90, **{"Greek yogurt": 170}),
    ),
    ("Banana Chia Pudding", 1390, dict(chia=35, banana=140, **{"oat milk": 200})),
    (
        "Chicken Caesar Salad",
        2190,
        dict(chicken=140, lettuce=100, cheese=30, bread=55, **{"olive oil": 10}),
    ),
    (
        "Beef Plov",
        1990,
        dict(beef=100, rice=215, carrot=65, onion=40, **{"sunflower oil": 8}),
    ),
    (
        "Chicken & Avocado",
        2090,
        dict(chicken=150, avocado=95, tomato=90, lettuce=100, bread=50),
    ),
    (
        "Tofu Rice Bowl",
        1690,
        dict(tofu=170, rice=200, broccoli=120, carrot=60, **{"olive oil": 8}),
    ),
    ("Beef Lasagna", 2290, dict(lasagna=355, cheese=20, tomato=60)),
    ("Spaghetti Bolognese", 1990, dict(pasta=240, beef=95, tomato=110, onion=40)),
    ("Grilled Salmon", 2990, dict(salmon=170, potato=240, lemon=25, broccoli=110)),
    ("Chicken Curry", 1950, dict(chicken=145, rice=190, curry=95)),
    ("Fresh Fruit Salad", 890, dict(apple=110, banana=100, mango=90, strawberries=50)),
    ("Hummus & Pita", 990, dict(hummus=75, bread=45, lemon=20)),
    ("Banana Bread", 790, {"banana bread": 75}),
    (
        "Greek Salad",
        1250,
        dict(feta=55, cucumber=100, tomato=100, olives=30, **{"olive oil": 6}),
    ),
]
NAMES = "Blueberry Oatmeal|Yogurt & Granola|Avocado Egg Toast|Mango Chia Pudding|Chickpea Bowl|Chicken, Rice & Broccoli|Tofu & Avocado|Tuna Pasta|Salmon & Broccoli|Tomato Lentils|Tofu Noodles|Chicken Quinoa Bowl|Berry Smoothie|Apple & Peanut Butter|Carrots & Hummus|Mango Smoothie|Apple Oatmeal|Eggs on Toast|Millet Porridge|Creamy Buckwheat|Lentil Soup|Potato Salad|Egg Fried Rice|Chicken & Buckwheat|Potatoes & Onions|Tomato Pasta|Cabbage & Rice|Split Pea Soup|Apple Slices|Boiled Eggs|Apple Slaw|Cottage Cheese Toast".split("|")
PRICES = [
    1290,
    1490,
    1690,
    1490,
    1790,
    1990,
    1890,
    1890,
    2890,
    1690,
    1790,
    2290,
    1090,
    750,
    850,
    1150,
    790,
    890,
    770,
    810,
    1190,
    990,
    1150,
    1390,
    990,
    1090,
    990,
    1190,
    490,
    550,
    620,
    720,
]
for name, price, grams in SPECIALS:
    NAMES.append(name)
    PRICES.append(price)
    RECIPES.append(Recipe(len(RECIPES), name, 15, grams, ""))

LABELS = {key: key for key in FOODS}
LABELS.update({"curry": "curry sauce", "lasagna": "beef lasagna", "pepper": "bell pepper"})


DESCRIPTIONS = (
    "Creamy oats cooked in oat milk with banana, juicy blueberries and crunchy walnuts.",
    "Thick Greek yogurt topped with sliced strawberries and crisp granola.",
    "Mashed avocado and egg on toast, finished with a squeeze of lemon.",
    "Chia seeds soaked in oat milk with ripe banana and golden mango.",
    "Chickpeas and quinoa tossed with crisp cucumber, tomatoes, olive oil and lemon.",
    "Tender chicken served over rice with broccoli and a drizzle of olive oil.",
    "A rice bowl with tofu, creamy avocado, fresh cucumber and crunchy carrots.",
    "Pasta tossed with flaked tuna, tomatoes, olive oil and a bright squeeze of lemon.",
    "Salmon with tender potatoes and broccoli, dressed with lemon and olive oil.",
    "Lentils simmered with tomatoes and spinach, served over quinoa with olive oil.",
    "Rice noodles tossed with tofu, broccoli and carrots in a little olive oil.",
    "Chicken and quinoa with creamy avocado, cucumber, tomato and fresh lemon.",
    "A chilled blend of blueberries, strawberries, banana and oat milk.",
    "Crisp apple wedges paired with smooth peanut butter for dipping.",
    "Crunchy carrot sticks served with hummus and a drizzle of olive oil.",
    "Ripe mango and banana blended with oat milk for a smooth tropical drink.",
    "Warm oatmeal with sweet pieces of apple folded into the oats.",
    "Eggs fried in sunflower oil and served on crisp toast.",
    "Golden millet gently simmered in milk until soft and creamy.",
    "Nutty buckwheat cooked in milk for a hearty breakfast porridge.",
    "A thick lentil soup with diced potatoes, carrots and gently sautéed onions.",
    "Tender potatoes mixed with shredded cabbage and carrots in a light sunflower oil dressing.",
    "Rice fried with soft scrambled egg and finely diced carrots.",
    "Buckwheat tossed with chicken, sweet carrots and sautéed onions.",
    "Golden potatoes pan-fried with onions in sunflower oil.",
    "Pasta coated in a simple sauce of ripe tomatoes and softened onions.",
    "Rice cooked with tender cabbage, carrots and onion for a gently sweet finish.",
    "Split peas simmered until thick with potatoes, carrots and sautéed onions.",
    "Fresh apple cut into crisp, bite-sized wedges.",
    "Simply boiled eggs with firm whites and rich yolks.",
    "A crisp, sweet slaw of shredded apple and carrot.",
    "Toasted bread topped with a generous layer of soft cottage cheese.",
    "Eggs simmered in a sauce of tomatoes, bell peppers and olive oil, with bread for dipping.",
    "A folded egg omelet with melted cheese, served with tomato and toast.",
    "Sliced strawberries over crunchy granola with a spoonful of Greek yogurt.",
    "Chia pudding made with oat milk and naturally sweetened with ripe banana.",
    "Chicken and crisp lettuce with shaved cheese, toasted bread and olive oil.",
    "A hearty rice pilaf with tender beef, sweet carrots and onions.",
    "Chicken, sliced avocado and tomatoes on fresh lettuce with bread on the side.",
    "A warm rice bowl with golden tofu, broccoli and carrots sautéed in olive oil.",
    "Layers of pasta and beef finished with tomatoes and melted cheese.",
    "Spaghetti tossed with a slow-simmered sauce of beef, tomatoes and onion.",
    "Grilled salmon with potatoes, broccoli and a wedge of lemon.",
    "Chicken in a rich curry sauce, served over fluffy rice.",
    "A fresh fruit salad with crisp apple, sliced banana, juicy mango and strawberries.",
    "Creamy hummus with a squeeze of lemon and soft pita for scooping.",
    "A soft slice of banana bread with a moist crumb and a mellow banana flavor.",
    "Cucumber, tomatoes and olives tossed with olive oil and topped with tangy feta.",
)
