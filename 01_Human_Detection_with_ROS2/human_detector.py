import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String


class HumanDetector(Node):
    def __init__(self):
        super().__init__("human_detector")
        self.create_subscription(Image, "camera/image_raw", self.on_image, 10)
        self.pub = self.create_publisher(String, "human_detected", 10)

        self.hog = cv2.HOGDescriptor()
        self.hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())
        self.last_state = None

    def on_image(self, msg):
        frame = np.frombuffer(msg.data, dtype=np.uint8).reshape(
            msg.height, msg.width, 3
        )

        scale = 640 / frame.shape[1]
        small = cv2.resize(frame, None, fx=scale, fy=scale)

        boxes, _ = self.hog.detectMultiScale(
            small, winStride=(8, 8), padding=(8, 8), scale=1.05
        )
        detected = len(boxes) > 0

        for (x, y, w, h) in boxes:
            cv2.rectangle(small, (x, y), (x + w, y + h), (0, 255, 0), 2)

        state = "human detected" if detected else "no human"
        if state != self.last_state:
            self.pub.publish(String(data=state))
            self.get_logger().info(state)
            self.last_state = state

        cv2.imshow("detector", small)
        cv2.waitKey(1)


def main():
    rclpy.init()
    node = HumanDetector()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()