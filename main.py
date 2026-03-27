import cv2
from detector import RushDrivingDetector
from dashboard import open_dashboard

def main():
    detector = RushDrivingDetector()
    cap = cv2.VideoCapture(0)

    print("Press D = Dashboard | Q = Quit")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = detector.process_frame(frame)
        cv2.imshow("Rush Driving Detection", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('d'):
            open_dashboard()

        elif key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()