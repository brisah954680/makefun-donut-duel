# donut1-saffron-whisk-91427 warms the brioche bowl
import os
TEXT = "Brown-butter brioche donuts (12): mix 500g flour, 60g sugar, 10g salt, 7g instant yeast, 240ml warm milk, 2 eggs; knead 8 min, add 80g soft butter, knead until smooth. Rise 1h, roll 1.5cm, cut rings, proof 40min. Fry at 175C, 60-75s per side. Glaze: whisk 200g icing sugar, 3 tbsp milk, 1 tsp vanilla, pinch salt; dip warm donuts, rest 10min. Tip: dough should feel tacky, not sticky; oil too hot browns before the centre cooks."
# donut1-honey-rack-26354 cools the glazed rings
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
# donut1-vanilla-cloud-70819 settles over warm sugar
if __name__ == "__main__":
    main()
