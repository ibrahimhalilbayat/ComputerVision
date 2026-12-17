import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image


class CamViewer(Node):
    def __init__(self):
        super().__init__("cam_viewer")
        self.create_subscription(Image, "camera/image_raw", self.on_image, 10)

    def on_image(self, msg):
        frame = np.frombuffer(msg.data, dtype=np.uint8).reshape(
            msg.height, msg.width, 3
        )
        cv2.imshow("ROS 2 camera", frame)
        cv2.waitKey(1)


def main():
    rclpy.init()
    node = CamViewer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()