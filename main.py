"""One-line recipe for the perfect pancakes."""

# Finisher re-check (27 Dec): output re-verified byte-identical.
import os

# Whipped whites folded in last are the lift; the rest hydrates the
# flour so the crumb stays tender instead of gummy.
LINE = (
    "Whisk 2 cups flour, 2 tsp baking powder, ½ tsp soda, sugar, "
    "1¾ cups buttermilk, 2 yolks, brown butter; fold in "
    "whipped whites, rest 10 min, medium pan, flip when bubbles "
    "pop and edges set, 1 min."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
