from __future__ import annotations

import subprocess
import sys
from pathlib import Path

type Html = str
type Slide = int

HERE: Path = Path(__file__).resolve().parent
DEFAULT_TALK: Path = HERE / "out" / "web_clean.py"
DEFAULT_OUT: Path = HERE / "out" / "talk.html"

HEAD: Html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Trusting Trusting Trust</title>
<style>
  :root { color-scheme: dark; }
  html, body { height: 100%; margin: 0; }
  body {
    font: min(32px, 3.2vw)/1.5 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    background: #0a0a0a; color: #e6e6e6;
  }
  .slide {
    display: none; min-height: 100vh; box-sizing: border-box;
    flex-direction: column; align-items: center;
    width: 56ch; max-width: 100%; margin: 0 auto; padding: 2rem 1.5rem;
  }
  .slide:target { display: flex; }
  body:not(:has(.slide:target)) .slide:first-of-type { display: flex; }
  .title { font-size: 1.5rem; margin: 0 0 1.5rem; text-align: center; }
  .body { flex: 1; width: 100%; }
  .body p { margin: 0; white-space: pre-wrap; min-height: 1.5em; }
  nav {
    width: 100%; padding-top: 1rem; margin-top: 1rem;
    display: flex; justify-content: space-between; align-items: center;
    border-top: 1px solid #333;
  }
  nav a { color: inherit; text-decoration: none; padding: 0.25rem 0.75rem;
    border: 1px solid #555; border-radius: 4px; }
  nav a.off { opacity: 0.35; pointer-events: none; }
  nav .where { color: #888; }
</style>
</head>
<body>
"""

def tail(count: Slide) -> Html:
    return f"""<script>
const count = {count};
addEventListener("keydown", (event) => {{
  let step = 0;
  if (event.key === "ArrowRight") step = 1;
  else if (event.key === "ArrowLeft") step = -1;
  else return;
  const here = parseInt(location.hash.slice(1)) || 1;
  const there = Math.min(count, Math.max(1, here + step));
  location.hash = there;
  event.preventDefault();
}});
</script>
</body>
</html>
"""


def render(program: Path, number: Slide) -> Html:
    done = subprocess.run(
        [sys.executable, str(program), str(number)],
        check=True,
        capture_output=True,
        text=True,
    )
    return done.stdout


def count_of(program: Path) -> Slide:
    marker: str = "<!--count "
    for line in render(program, 0).splitlines():
        if line.startswith(marker):
            return int(line[len(marker):].split("-->")[0])
    return 0


def off(disabled: bool) -> str:
    if disabled:
        return " class=off"
    return ""


def section(program: Path, number: Slide, count: Slide) -> Html:
    inner: Html = render(program, number).strip()
    opened: Html = inner.replace(
        '<section class="slide">',
        f'<section class="slide" id="{number}">',
        1,
    )
    nav: Html = (
        "<nav>"
        f'<a href="#{max(1, number - 1)}"{off(number <= 1)}>&larr; prev</a>'
        f'<span class="where">{number} / {count}</span>'
        f'<a href="#{min(count, number + 1)}"{off(number >= count)}>next &rarr;</a>'
        "</nav>"
    )
    return opened.replace("</section>", f"{nav}\n</section>", 1)


def build(program: Path) -> Html:
    count: Slide = count_of(program)
    parts: list[Html] = [HEAD]
    for number in range(1, count + 1):
        parts.append(section(program, number, count))
        parts.append("\n")
    parts.append(tail(count))
    return "".join(parts)


def main() -> int:
    program: Path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_TALK
    target: Path = Path(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_OUT
    target.write_text(build(program))
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
