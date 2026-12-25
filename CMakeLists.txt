
cmake_minimum_required(VERSION 3.16)

project(AERONEX
    VERSION 0.1.0
    LANGUAGES CXX
)

set(PYBIND11_FINDPYTHON ON)

find_package(
    Python REQUIRED
    COMPONENTS Interpreter Development.Module
)

find_package(pybind11 CONFIG REQUIRED)

# C++ executable
add_executable(aeronex_core
    src/cpp/main.cpp
    src/cpp/core_engine.cpp
)

target_include_directories(aeronex_core
    PRIVATE
    ${CMAKE_CURRENT_SOURCE_DIR}/src/cpp/include
)

target_compile_features(aeronex_core
    PRIVATE
    cxx_std_17
)

# Python extension module
pybind11_add_module(_aeronex_cpp
    MODULE
    src/cpp/bindings/module.cpp
    src/cpp/core_engine.cpp
)

target_include_directories(_aeronex_cpp
    PRIVATE
    ${CMAKE_CURRENT_SOURCE_DIR}/src/cpp/include
)

target_compile_features(_aeronex_cpp
    PRIVATE
    cxx_std_17
)

# Output extension into the Python package
set_target_properties(_aeronex_cpp PROPERTIES
    LIBRARY_OUTPUT_DIRECTORY
    "${CMAKE_CURRENT_SOURCE_DIR}/src/python/aeronex"
)

# Compiler warnings
if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")

    foreach(target aeronex_core _aeronex_cpp)

        target_compile_options(${target}
            PRIVATE
            -Wall
            -Wextra
            -Wpedantic
        )

    endforeach()

endif()
