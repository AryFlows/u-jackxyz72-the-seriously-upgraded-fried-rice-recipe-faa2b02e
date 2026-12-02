import os
from pathlib import Path

RECIPE = """CHARRED-SCALLION BUTTER FRIED RICE
500g cold plain cooked rice, clumps broken.
Sauce: 2 Tbsp soy sauce; 1 Tbsp black vinegar; 1 tsp sugar; ½ tsp white pepper.
Prep: 120g lap cheong diced; 80g peas; 4 scallions (whites sliced, greens 3cm); 3 garlic cloves minced; 2 chilies.
1 Coat rice with 2 beaten eggs + 1 tsp oil till gold. Medium: brown 20g butter 2 min, nutty; char greens 20s; reserve.
2 Medium-high: lap cheong 2 min, crisp-edged; garlic/chili/whites 30s, fragrant.
3 High: 1 Tbsp oil; rice in, toss 2 min; press 30s, crackling edges; sauce round wok edge, sizzling; toss 1 min, glossy, smoky. Peas 30s; off heat, scallion butter over; toss, serve.
Variations: A Kimchi-pork: swap in 120g pork belly + 100g kimchi; half soy +1 Tbsp kimchi juice. B Mushroom-tofu: 150g shiitake + 150g tofu; mushroom soy.
Tips: 1 Day-old rice spread 20 min, dry: separate grains. 2 Smoking wok, sauce on metal not rice: smoky, never soggy. 3 Dry peas; toss in bursts, steam out: fry, never stew.
"""


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
