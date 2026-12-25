
#pragma once

#include <string>

namespace aeronex {

class CoreEngine {
public:
    CoreEngine();

    void initialize() const;

private:
    const std::string projectName_;
    const std::string version_;
};

}
