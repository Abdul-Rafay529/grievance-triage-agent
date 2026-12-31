import uuid

from langgraph.types import Command

from agent import build_graph


def main():
    graph = build_graph()
    complaint = input("Complaint: ").strip()
    config = {"configurable": {"thread_id": str(uuid.uuid4())}}
    paused = graph.invoke({"complaint": complaint}, config)
    info = paused["__interrupt__"][0].value
    print(f"\nCategory: {info['category']}  Priority: {info['priority']}\n\n{info['draft']}\n")
    approved = input("Approve this reply? [y/N] ").strip().lower() == "y"
    final = graph.invoke(Command(resume={"approved": approved}), config)
    print("Status:", final["status"])


if __name__ == "__main__":
    main()
