import numpy as np
from astropy.io import fits
# import astro_kernels  # Placeholder for C++ module

class ImageProcessor:
    def __init__(self):
        self.image = None
        self.original = None

    def load_fits(self, path: str) -> None:
        """Load FITS file into image."""
        self.original = fits.getdata(path).astype(np.float32)
        self.image = self.original.copy()

    def apply_gaussian(self, ksize: int, sigma: float) -> np.ndarray:
        """Apply Gaussian blur."""
        # Placeholder: call C++ function
        # self.image = astro_kernels.gaussian_blur(self.image, ksize, sigma)
        # For now, return unchanged
        return self.image.copy()

    def apply_sobel(self) -> np.ndarray:
        """Apply Sobel edge detection."""
        # Placeholder
        # self.image = astro_kernels.sobel_edge_detect(self.image)
        return self.image.copy()

    def apply_laplacian(self) -> np.ndarray:
        """Apply Laplacian edge detection."""
        # Placeholder
        # self.image = astro_kernels.laplacian_edge_detect(self.image)
        return self.image.copy()

    def apply_median(self, k: int) -> np.ndarray:
        """Apply median filter."""
        # Placeholder
        # self.image = astro_kernels.median_filter(self.image, k)
        return self.image.copy()

    def detect_stars(self, threshold: float) -> list:
        """Detect stars and return centroids."""
        # Placeholder
        # return astro_kernels.star_detection(self.image, threshold)
        return []  # Return empty list for now