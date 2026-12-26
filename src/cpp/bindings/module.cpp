
#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

#include "aeronex/core_engine.hpp"

namespace py = pybind11;

PYBIND11_MODULE(_aeronex_cpp, module) {

    module.doc() =
        "AERONEX C++ Core Engine Python bindings";

    py::class_<aeronex::CoreEngine>(
        module,
        "CoreEngine"
    )
        .def(py::init<>())

        .def_property_readonly(
            "project_name",
            &aeronex::CoreEngine::project_name
        )

        .def_property_readonly(
            "version",
            &aeronex::CoreEngine::version
        )

        .def(
            "initialize",
            &aeronex::CoreEngine::initialize
        )

        .def(
            "sum_of_squares",
            &aeronex::CoreEngine::sum_of_squares
        );
}
