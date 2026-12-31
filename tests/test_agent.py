from langgraph.types import Command

from agent import CATEGORIES, build_graph, parse
from evaluate import load


def fake(system, user):
    return '{"category": "payment", "priority": "high"}' if "Classify" in system else "Thank you."


def run(approved):
    graph = build_graph(fake)
    config = {"configurable": {"thread_id": str(approved)}}
    paused = graph.invoke({"complaint": "No money"}, config)
    assert "status" not in paused and paused["__interrupt__"]
    return graph.invoke(Command(resume={"approved": approved}), config)


def test_nothing_goes_out_without_approval():
    assert run(False)["reply"] == ""
    assert run(True)["reply"] == "Thank you."


def test_bad_model_output_is_escalated():
    for bad in ["no idea", "{broken", '{"category": "other", "priority": "low"}']:
        assert parse(bad) == ("unclassified", "high")


def test_dataset_is_balanced():
    labels = [c for c, _ in load()]
    assert all(labels.count(c) == 8 for c in CATEGORIES)
