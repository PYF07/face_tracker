#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import cv2
import json

class FaceTrackerNode(Node):
    def __init__(self):
        super().__init__('face_tracker_node')

        # Publisher for face position data
        self.publisher_ = self.create_publisher(String, 'face_position', 10)

        # Load Haar cascade for face detection
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )

        # Open webcam directly (bypassing ROS camera drivers)
        self.cap = cv2.VideoCapture(0)

        if not self.cap.isOpened():
            self.get_logger().error('Cannot open webcam!')
            return

        self.get_logger().info('Face Tracker Node started! Press Q to quit.')

        # Timer: runs every 30ms (~33 FPS)
        self.timer = self.create_timer(0.03, self.process_frame)

    def process_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            self.get_logger().warn('Failed to grab frame')
            return

        # Apply CLAHE for better detection in low light
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(gray)

        # Detect faces
        faces = self.face_cascade.detectMultiScale(
            enhanced,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(60, 60)
        )

        # Draw bounding boxes and publish position
        for (x, y, w, h) in faces:
            cx = x + w // 2
            cy = y + h // 2

            # Draw bounding box
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            # Draw center dot
            cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)

            # Label
            cv2.putText(frame, f'Face ({cx}, {cy})', (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

            # Publish face position as JSON
            msg = String()
            msg.data = json.dumps({'x': int(cx), 'y': int(cy), 'w': int(w), 'h': int(h)})
            self.publisher_.publish(msg)
            self.get_logger().info(f'Face detected at center: ({cx}, {cy})')

        # Show live feed
        cv2.imshow('Face Tracker - ROS2', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            self.get_logger().info('Shutting down...')
            self.cap.release()
            cv2.destroyAllWindows()
            rclpy.shutdown()

    def destroy_node(self):
        self.cap.release()
        cv2.destroyAllWindows()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = FaceTrackerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
