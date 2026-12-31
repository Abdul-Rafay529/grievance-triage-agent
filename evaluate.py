"""Category accuracy on 40 synthetic complaints."""
import uuid
from pathlib import Path

from agent import build_graph


def load():
    text = Path(__file__).with_name("complaints.txt").read_text()
    return [line.split("\t", 1) for line in text.splitlines()]


def main():
    graph = build_graph()
    cases = load()
    correct = 0
    for expected, complaint in cases:
        out = graph.invoke({"complaint": complaint}, {"configurable": {"thread_id": str(uuid.uuid4())}})
        correct += out["category"] == expected
        if out["category"] != expected:
            print(f"{expected} -> {out['category']}: {complaint}")
    print(f"{correct}/{len(cases)} correct ({correct / len(cases):.0%})")


if __name__ == "__main__":
    main()
