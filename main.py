import os

ENTRY = """SMOKY MISO-BUTTER RAMEN
Broth: 1 tbsp white miso, 1 tsp brown butter, 1/2 tsp smoked paprika, 1 tsp soy sauce, whisked into the seasoning.
Protein: 80 g chicken thigh, sliced, seared 2 min a side in 1 tsp oil.
Veg: 60 g cabbage, shredded; 40 g mushrooms, sliced; 2 spring onions, chopped.
Egg: 1 egg, boiled 6.5 min, halved, rolled in 1 tsp chilli crisp.
Top: 1 tsp sesame seeds, 1 pickled shallot, 1 lime wedge.
Cook: boil 450 ml water. Noodles in, 3 min, medium-high. Stir in seasoning, miso mix, mushrooms; simmer 1 min. Add cabbage, 30 sec. Lift noodles to a warm bowl, ladle broth over, top with chicken, egg, onions, sesame, shallot. Squeeze lime.
Variations: (1) 80 g firm tofu, fried crisp, instead of chicken; (2) 1 tbsp peanut butter + 1 tsp sriracha instead of miso.
Tips: (1) cook noodles 30 sec short of packet time, they finish in the broth and stay springy; (2) whisk miso with a spoonful of hot broth first, no clumps; (3) warm the bowl so butter melts into broth, not cold ceramic."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
