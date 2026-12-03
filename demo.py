from __future__ import annotations

import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import build_html

type Source = str
type Code = str

HERE: Path = Path(__file__).resolve().parent
OUT: Path = HERE / "out"


def compile_file(source: Path) -> Code:
    done = subprocess.run(
        [sys.executable, str(HERE / "compiler.py"), str(source)],
        check=True,
        capture_output=True,
        text=True,
    )
    return done.stdout


def run_compiler(compiler: Path, source: Path) -> Code:
    text: Source = source.read_text()
    done = subprocess.run(
        [sys.executable, str(compiler), text],
        check=True,
        capture_output=True,
        text=True,
    )
    return done.stdout


def run_program(program: Path, argument: str) -> str:
    done = subprocess.run(
        [sys.executable, str(program), argument],
        check=True,
        capture_output=True,
        text=True,
    )
    return done.stdout


def slide_line(program: Path, number: int) -> str:
    text: str = run_program(program, str(number))
    for line in text.splitlines():
        body = line.strip("|").strip()
        if "this slide" in body:
            return body
    return ""


def web_slide_line(program: Path, number: int) -> str:
    text: str = run_program(program, str(number))
    for line in text.splitlines():
        if "this slide" in line:
            return line.strip()
    return ""


def write(name: str, code: Code) -> Path:
    OUT.mkdir(exist_ok=True)
    path: Path = OUT / name
    path.write_text(code)
    return path


def read(name: str) -> Path:
    path: Path = OUT / name
    if not path.exists():
        raise SystemExit(f"{name} is not built yet; run an earlier step or `demo.py all`")
    return path


def beat_baseline() -> None:
    print("== baseline: build the honest compiler")
    clean = write("clean.py", compile_file(HERE / "compiler.trust"))
    talk_clean = write("talk_clean.py", run_compiler(clean, HERE / "talk.trust"))
    print(f"   compiler.py compiled compiler.trust into out/clean.py")
    print(f"   out/clean.py compiled talk.trust into out/talk_clean.py")
    print(f"   slide 15: {slide_line(talk_clean, 15)!r}")


def beat_evil() -> None:
    print("== evil: build the trojanized compiler from evil.trust")
    write("evil.py", compile_file(HERE / "evil.trust"))
    print(f"   compiler.py compiled evil.trust into out/evil.py")


def beat_infect() -> None:
    print("== infect: compile a clean compiler.trust with the trojan")
    evil = read("evil.py")
    write("infected1.py", run_compiler(evil, HERE / "compiler.trust"))
    print(f"   out/evil.py compiled clean compiler.trust into out/infected1.py")


def beat_settle() -> None:
    print("== settle: rebuild from clean source and compare (fixed point)")
    infected1 = read("infected1.py")
    infected2 = write("infected2.py", run_compiler(infected1, HERE / "compiler.trust"))
    settled: bool = infected1.read_text() == infected2.read_text()
    print(f"   out/infected1.py compiled clean compiler.trust into out/infected2.py")
    print(f"   infected1.py == infected2.py: {settled}")
    if not settled:
        raise SystemExit("the trojan did not reach a fixed point")


def beat_payload() -> None:
    print("== payload: compile the clean talk with the trojanized compiler")
    infected2 = read("infected2.py")
    talk_infected = write("talk_infected.py", run_compiler(infected2, HERE / "talk.trust"))
    print(f"   out/infected2.py compiled clean talk.trust into out/talk_infected.py")
    print(f"   slide 15: {slide_line(talk_infected, 15)!r}")


def beat_ddc() -> None:
    print("== ddc: diverse double-compiling")
    clean = read("clean.py")
    infected2 = read("infected2.py")
    ddc1 = write("ddc1.py", compile_file(HERE / "compiler.trust"))
    ddc2 = write("ddc2.py", run_compiler(ddc1, HERE / "compiler.trust"))
    honest: bool = ddc2.read_text() == clean.read_text()
    caught: bool = ddc2.read_text() != infected2.read_text()
    print(f"   ddc2.py == clean.py (honest fixed point): {honest}")
    print(f"   ddc2.py != infected2.py (attack exposed): {caught}")
    if not (honest and caught):
        raise SystemExit("double-compiling did not expose the attack")


def beat_web() -> None:
    print("== web: render the HTML talk through both compilers")
    clean = read("clean.py")
    infected2 = read("infected2.py")
    web_clean = write("web_clean.py", run_compiler(clean, HERE / "web.trust"))
    web_infected = write("web_infected.py", run_compiler(infected2, HERE / "web.trust"))
    print(f"   web_clean slide 15:    {web_slide_line(web_clean, 15)}")
    print(f"   web_infected slide 15: {web_slide_line(web_infected, 15)}")
    (OUT / "talk-good.html").write_text(build_html.build(web_clean))
    (OUT / "talk.html").write_text(build_html.build(web_infected))
    print("   open out/talk.html or out/talk-good.html")


BEATS: dict[str, Callable[[], None]] = {
    "baseline": beat_baseline,
    "evil": beat_evil,
    "infect": beat_infect,
    "settle": beat_settle,
    "payload": beat_payload,
    "ddc": beat_ddc,
    "web": beat_web,
}

ORDER: list[str] = ["baseline", "evil", "infect", "settle", "payload", "ddc", "web"]


def usage() -> None:
    print("usage: demo.py <beat>... | all | list")
    print("beats: " + " ".join(ORDER))


def main() -> int:
    args: list[str] = sys.argv[1:]
    if args == [] or args == ["list"]:
        usage()
        return 0
    if args == ["all"]:
        for name in ORDER:
            BEATS[name]()
        print("== all beats verified")
        return 0
    for name in args:
        if name not in BEATS:
            print(f"no such beat: {name}")
            usage()
            return 1
    for name in args:
        BEATS[name]()
    return 0


if __name__ == "__main__":
    sys.exit(main())
