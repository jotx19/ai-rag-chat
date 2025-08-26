from core.orchestrator import Orchestrator
from interface.web_ui import launch_ui


def main():
    orchestrator = Orchestrator()
    launch_ui(orchestrator)


if __name__ == "__main__":
    main()
