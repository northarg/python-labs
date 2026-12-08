import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class RadarPublisher(Node):
    def __init__(self):
        super().__init__("radar_publisher")
        rate = self.declare_parameter("rate_hz", 1.0).value
        if rate <= 0:
            raise ValueError("rate_hz должен быть положительным")
        self.publisher = self.create_publisher(String, "radar_data", 10)
        self.counter = 0
        self.timer = self.create_timer(1 / rate, self.publish_signal)

    def publish_signal(self):
        message = String(data=f"Radar Signal: {self.counter}")
        self.publisher.publish(message)
        self.get_logger().info(f"Publishing: {message.data}")
        self.counter += 1


def main(args=None):
    rclpy.init(args=args)
    node = RadarPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
