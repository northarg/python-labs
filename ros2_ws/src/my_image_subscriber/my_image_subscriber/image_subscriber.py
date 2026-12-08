from pathlib import Path

import cv2
import rclpy
from cv_bridge import CvBridge, CvBridgeError
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image


class ImageSubscriber(Node):
    def __init__(self):
        super().__init__("image_subscriber")
        topic = self.declare_parameter("topic", "/robotcar/radar/cart").value
        self.preview = self.declare_parameter("preview", False).value
        self.output = self.declare_parameter("save_first_frame", "").value
        self.frames = 0
        self.bridge = CvBridge()
        self.subscription = self.create_subscription(
            Image, topic, self.receive, qos_profile_sensor_data
        )

    def receive(self, message):
        try:
            frame = self.bridge.imgmsg_to_cv2(message, desired_encoding="passthrough")
        except CvBridgeError as error:
            self.get_logger().warning(f"Ошибка преобразования кадра: {error}")
            return

        self.frames += 1
        self.get_logger().info(
            f"Кадр {self.frames}, {message.width}×{message.height}, {message.encoding}",
            throttle_duration_sec=1.0,
        )
        if self.output and self.frames == 1:
            target = Path(self.output)
            target.parent.mkdir(parents=True, exist_ok=True)
            if not cv2.imwrite(str(target), frame):
                self.get_logger().error(f"Не удалось сохранить {target}")
        if self.preview:
            cv2.imshow(self.get_name(), frame)
            cv2.waitKey(1)


def main(args=None):
    rclpy.init(args=args)
    node = ImageSubscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node.preview:
            cv2.destroyAllWindows()
        node.destroy_node()
        rclpy.try_shutdown()
