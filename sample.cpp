#include <pybind11/pybind11.h>

namespace py = pybind11;

using namespace pybind11::literals;

float some_fn(float arg1, float arg2)
{
    return arg1 + arg2;
}

PYBIND11_MODULE(module_name, m)
{
    m.doc() = "Module docstring";

    m.def("some_fn", &some_fn, "A function that adds two numbers");
}