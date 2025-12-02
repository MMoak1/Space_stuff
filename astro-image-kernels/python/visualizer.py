import matplotlib.pyplot as plt
import numpy as np

class Visualizer:
    def show_image(self, img: np.ndarray, title: str) -> None:
        """Display image with matplotlib."""
        plt.figure()
        plt.imshow(img, cmap='gray')
        plt.title(title)
        plt.axis('off')
        plt.show()

    def show_comparison(self, original: np.ndarray, processed: np.ndarray) -> None:
        """Side-by-side display."""
        fig, (ax1, ax2) = plt.subplots(1, 2)
        ax1.imshow(original, cmap='gray')
        ax1.set_title('Original')
        ax1.axis('off')
        ax2.imshow(processed, cmap='gray')
        ax2.set_title('Processed')
        ax2.axis('off')
        plt.show()

    def overlay_stars(self, img: np.ndarray, stars: list) -> np.ndarray:
        """Overlay star positions on image."""
        overlaid = img.copy()
        # Assuming stars is list of (x, y) tuples
        for x, y in stars:
            # Simple overlay: set pixel to max value or use scatter
            if 0 <= x < img.shape[1] and 0 <= y < img.shape[0]:
                overlaid[y, x] = np.max(img)  # Mark with bright spot
        return overlaid

    def save_image(self, img: np.ndarray, path: str) -> None:
        """Save image to file."""
        plt.imsave(path, img, cmap='gray')