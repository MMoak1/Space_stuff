import time
import numpy as np

class Benchmark:
    def __init__(self):
        self.results = {}

    def run_python_version(self, filter_func, image, *args) -> float:
        """Time pure Python implementation."""
        start = time.time()
        result = filter_func(image, *args)
        end = time.time()
        duration = end - start
        self.results['python'] = duration
        return duration

    def run_numpy_version(self, filter_func, image, *args) -> float:
        """Time NumPy implementation."""
        start = time.time()
        result = filter_func(image, *args)
        end = time.time()
        duration = end - start
        self.results['numpy'] = duration
        return duration

    def run_cpp_version(self, filter_func, image, *args) -> float:
        """Time C++ implementation."""
        # Placeholder: assume filter_func is the C++ call
        start = time.time()
        result = filter_func(image, *args)
        end = time.time()
        duration = end - start
        self.results['cpp'] = duration
        return duration

    def compare(self) -> dict:
        """Generate comparison table."""
        return {
            'Python': self.results.get('python', None),
            'NumPy': self.results.get('numpy', None),
            'C++': self.results.get('cpp', None)
        }