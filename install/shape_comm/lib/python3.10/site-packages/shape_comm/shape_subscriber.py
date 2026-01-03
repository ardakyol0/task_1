import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class ShapeSubscriber(Node):
    def __init__(self):
        super().__init__('shape_subscriber')

        self.create_subscription(Int32, '/shapes/circle_count', self.circle_cb, 10)
        self.create_subscription(Int32, '/shapes/square_count', self.square_cb, 10)
        self.create_subscription(Int32, '/shapes/triangle_count', self.triangle_cb, 10)

        self.get_logger().info("Shape Subscriber started")

    def circle_cb(self, msg):
        self.get_logger().info(f"Circle count: {msg.data}")

    def square_cb(self, msg):
        self.get_logger().info(f"Square count: {msg.data}")

    def triangle_cb(self, msg):
        self.get_logger().info(f"Triangle count: {msg.data}")


def main(args=None):
    rclpy.init(args=args)
    node = ShapeSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
