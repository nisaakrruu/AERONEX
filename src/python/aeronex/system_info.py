
import platform
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class SystemInfo:
    app_name: str
    version: str
    python_version: str
    operating_system: str
    os_release: str
    architecture: str


def collect_system_info() -> SystemInfo:
    """Collect basic information about the AERONEX runtime."""

    return SystemInfo(
        app_name="AERONEX",
        version="0.1.0",
        python_version=sys.version.split()[0],
        operating_system=platform.system(),
        os_release=platform.release(),
        architecture=platform.machine()
    )


def format_system_report(info: SystemInfo) -> str:
    """Convert system information into a readable report."""

    return "\n".join([
        "=" * 45,
        "          AERONEX SYSTEM REPORT",
        "=" * 45,
        f"Project       : {info.app_name}",
        f"Version       : {info.version}",
        f"Python        : {info.python_version}",
        f"Operating Sys : {info.operating_system}",
        f"OS Release    : {info.os_release}",
        f"Architecture  : {info.architecture}",
        "-" * 45,
        "System Status : READY",
        "=" * 45
    ])
