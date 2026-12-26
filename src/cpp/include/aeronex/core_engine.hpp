#include <vector>
#pragma once

#include <string>

namespace aeronex {

class CoreEngine {
public:
    double sum_of_squares(
     const std::vector<double>& values
    ) const;
    CoreEngine();

    const std::string& project_name() const noexcept;
    const std::string& version() const noexcept;

    std::string initialize() const;

private:
    const std::string projectName_;
    const std::string version_;
};

}
