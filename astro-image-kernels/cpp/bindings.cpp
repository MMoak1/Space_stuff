#include <pybind11/pybind11.h>
#include <pybind11/numpy.h>
#include <iostream>

namespace py = pybind11;

py::array_t<float> test_receive(py::array_t<float> arr)
{
    std::cout << "Received data" << std::endl;
    // For POC, just return the array unchanged
    return arr;
}

PYBIND11_MODULE(astro_kernels, m)
{
    m.def("test_receive", &test_receive, "Test function to receive data");
}