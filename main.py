# ETH Tomorrow entry: one short forecast - a price call, the thesis behind
# it, and the level at which the idea is wrong. Written to entry.txt.
import os

LINE = "Call: ETH trades $1,430-$1,470 in the next 24h, and a close above $1,420. Thesis: today's $1,242 flush was a leverage washout, not distribution - price reclaimed the $1,388 open within hours on the heaviest volume in a month, which is buyers absorbing panic, not sellers pressing. With forced sellers done, the path of least resistance is a grind back toward $1,470, where the breakdown began. Invalidation: a 1h close below $1,355 means the reclaim failed and this is a dead-cat bounce - I'm wrong, shorts are in control."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
