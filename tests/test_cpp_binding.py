
from aeronex._aeronex_cpp import CoreEngine


def test_cpp_engine_project_name():
    engine = CoreEngine()

    assert engine.project_name == "AERONEX"


def test_cpp_engine_version():
    engine = CoreEngine()

    assert engine.version == "0.1.0"


def test_cpp_engine_initialization():
    engine = CoreEngine()

    result = engine.initialize()

    assert result == (
        "AERONEX Core Engine initialized successfully."
    )
