import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import numpy as np

# Load the image file
image_path = "butterfly.jpg"
image = mpimg.imread(image_path)

# Create a copy of the image as a writable NumPy array
image_copy = np.copy(image)

# Change the color of the image
image_copy[:, :, 0] = 1.0

# Display the modified image
plt.imshow(image_copy)
plt.axis("off")
plt.show()