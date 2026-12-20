import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. Load the chest X-ray image
image_path = 'tb.jpg'
original_image = cv2.imread(image_path)
image_with_label = original_image.copy()

# 2. Label the TB area (using the bounding box visible in the image)
# Approximate coordinates of the purple box:
x, y, w, h = 55, 65, 45, 45  # Adjusted coordinates based on the image

# Draw a red rectangle around the approximate TB area
cv2.rectangle(image_with_label, (x, y), (x + w, y + h), (0, 0, 255), 2) # Red bounding box

# Add a text label
font = cv2.FONT_HERSHEY_SIMPLEX
font_scale = 0.5
font_thickness = 1
text = "Tuberculosis"
text_size = cv2.getTextSize(text, font, font_scale, font_thickness)[0]
text_x = x
text_y = y - 10 if y - 10 > 10 else y + h + text_size[1] + 10 # Adjust text position if too close to the top

cv2.putText(image_with_label, text, (text_x, text_y), font, font_scale, (0, 0, 255), font_thickness, cv2.LINE_AA)

# 3. Simulate 3D rotation (basic horizontal rotation example)
num_frames = 30
angle_increment = 10  # Degrees per frame (adjust as needed)
rotated_images = []

for angle in np.linspace(-angle_increment * (num_frames // 2), angle_increment * (num_frames // 2), num_frames):
    center = (original_image.shape[1] // 2, original_image.shape[0] // 2)
    rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
    rotated_image = cv2.warpAffine(image_with_label, rotation_matrix, (original_image.shape[1], original_image.shape[0]))
    rotated_images.append(rotated_image)

# 4. Display the sequence of images (e.g., using matplotlib or saving as a GIF)
plt.figure(figsize=(10, 10))
for i in range(num_frames):
    plt.subplot(5, 6, i + 1)
    plt.imshow(cv2.cvtColor(rotated_images[i], cv2.COLOR_BGR2RGB))
    plt.title(f"Angle: {angle:.1f}")
    plt.axis('off')
plt.tight_layout()
plt.show()

# (Alternatively, you could save these frames as a GIF using a library like imageio)