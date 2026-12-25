
#include "aeronex/core_engine.hpp"

#include <iostream>

int main() {

    aeronex::CoreEngine engine;

    std::cout << "================================\n";
    std::cout << "       AERONEX CORE ENGINE\n";
    std::cout << "================================\n";

    std::cout << "Project : "
              << engine.project_name() << '\n';

    std::cout << "Version : "
              << engine.version() << '\n';

    std::cout << engine.initialize() << '\n';

    std::cout << "================================\n";

    return 0;
}
