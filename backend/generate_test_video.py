import cv2
import numpy as np

# Video settings
width, height = 1280, 720
fps = 30
duration_sec = 10
num_frames = fps * duration_sec

output_path = "synthetic_crowd_test.mp4"

fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

# Create random "people"
num_people = 25   # Increase this to force HIGH crowd
positions = np.random.randint(0, [width, height], (num_people, 2))
velocities = np.random.randint(-3, 4, (num_people, 2))

for _ in range(num_frames):
    frame = np.zeros((height, width, 3), dtype=np.uint8)

    for i in range(num_people):
        x, y = positions[i]
        cv2.circle(frame, (x, y), 10, (0, 255, 0), -1)

        # Move people
        positions[i] += velocities[i]

        # Bounce off edges
        if positions[i][0] <= 0 or positions[i][0] >= width:
            velocities[i][0] *= -1
        if positions[i][1] <= 0 or positions[i][1] >= height:
            velocities[i][1] *= -1

    out.write(frame)

out.release()
print("Video generated:", output_path)
