
cmake_minimum_required(VERSION 3.16)

project(AERONEX
    VERSION 0.1.0
    LANGUAGES CXX
)

add_executable(aeronex_core
    src/cpp/main.cpp
)

target_compile_features(aeronex_core
    PRIVATE cxx_std_17
)

if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
    target_compile_options(aeronex_core
        PRIVATE
        -Wall
        -Wextra
        -Wpedantic
    )
endif()
