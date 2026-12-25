
#include "aeronex/core_engine.hpp"

#include <iostream>

namespace aeronex {

CoreEngine::CoreEngine()
    : projectName_("AERONEX"),
      version_("0.1.0") {
}

void CoreEngine::initialize() const {

    std::cout << "================================\n";
    std::cout << "       AERONEX CORE ENGINE\n";
    std::cout << "================================\n";

    std::cout << "Project : " << projectName_ << '\n';
    std::cout << "Version : " << version_ << '\n';

    std::cout << "Core Status : READY\n";
    std::cout << "Initialization successful!\n";

    std::cout << "================================\n";
}

}
