import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. Δημιουργούμε μια μαύρη εικόνα 512x512 (τυπικό μέγεθος ιατρικής εικόνας)
image = np.zeros((512, 512), dtype=np.uint8)

# 2. Σχεδιάζουμε έναν λευκό κύκλο (ας υποθέσουμε ότι είναι ένα κύτταρο ή ένας όγκος)
cv2.circle(image, (256, 256), 50, (255), -1)

# 3. Εκτύπωση πληροφοριών
print("--- Setup Verification ---")
print(f"OpenCV version: {cv2.__version__}")
print(f"Numpy version: {np.__version__}")
print(f"Image shape: {image.shape}")
print("✅ Όλα λειτουργούν τέλεια!")

# 4. Εμφάνιση της εικόνας
plt.imshow(image, cmap='gray')
plt.title("Test Biomedical Object")
plt.show()