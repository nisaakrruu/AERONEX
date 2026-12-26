
#include "aeronex/core_engine.hpp"

namespace aeronex {

CoreEngine::CoreEngine()
    : projectName_("AERONEX"),
      version_("0.1.0") {
}

const std::string& CoreEngine::project_name() const noexcept {
    return projectName_;
}

const std::string& CoreEngine::version() const noexcept {
    return version_;
}

std::string CoreEngine::initialize() const {
    return "AERONEX Core Engine initialized successfully.";
}
double CoreEngine::sum_of_squares(
    const std::vector<double>& values
) const {

    double result = 0.0;

    for (double value : values) {
        result += value * value;
    }

    return result;
}

}
