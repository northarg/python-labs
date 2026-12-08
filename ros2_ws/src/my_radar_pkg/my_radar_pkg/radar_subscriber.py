import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class RadarSubscriber(Node):
    def __init__(self):
        super().__init__("radar_subscriber")
        self.subscription = self.create_subscription(String, "radar_data", self.receive, 10)

    def receive(self, message):
        self.get_logger().info(f"Received: {message.data}")


def main(args=None):
    rclpy.init(args=args)
    node = RadarSubscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
