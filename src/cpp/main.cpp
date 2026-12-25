
#include <iostream>
#include <string>

namespace aeronex {

class CoreEngine {
private:
    const std::string projectName = "AERONEX";
    const std::string version = "0.1.0";

public:
    void initialize() const {
        std::cout << "================================\n";
        std::cout << "       AERONEX CORE ENGINE\n";
        std::cout << "================================\n";

        std::cout << "Project : " << projectName << '\n';
        std::cout << "Version : " << version << '\n';

        std::cout << "Core Status : READY\n";
        std::cout << "Initialization successful!\n";

        std::cout << "================================\n";
    }
};

}

int main() {
    aeronex::CoreEngine engine;
    engine.initialize();

    return 0;
}
