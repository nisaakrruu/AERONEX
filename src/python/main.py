
from aeronex.system_info import (
    collect_system_info,
    format_system_report
)


def main() -> None:
    system_info = collect_system_info()
    report = format_system_report(system_info)

    print(report)


if __name__ == "__main__":
    main()
