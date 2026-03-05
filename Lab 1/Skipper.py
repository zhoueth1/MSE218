import cv2

video_path = "Video.mp4"

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    raise Exception("Could not open video")

fps = cap.get(cv2.CAP_PROP_FPS)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
duration = total_frames / fps

current_time = 0

print("Controls:")
print("SPACE = forward 1 second")
print("A = back 1 second")
print("Q or ESC = quit")

while True:

    cap.set(cv2.CAP_PROP_POS_MSEC, current_time * 1000)
    ret, frame = cap.read()

    if not ret:
        print("End of video")
        break

    display = frame.copy()

    cv2.putText(
        display,
        f"Time: {current_time:.1f}s",
        (30, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2,
    )

    cv2.imshow("Video Frame", display)

    key = cv2.waitKey(0) & 0xFF

    if key == ord(" "):  # forward
        current_time += 1

    elif key == ord("a"):  # backward
        current_time = max(0, current_time - 1)

    elif key == ord("q") or key == 27:
        break

    if current_time > duration:
        break

cap.release()
cv2.destroyAllWindows()