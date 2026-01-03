import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class ShapePublisher(Node):
    def __init__(self):
        super().__init__('shape_publisher')

        self.circle_pub = self.create_publisher(Int32, '/shapes/circle_count', 10)
        self.square_pub = self.create_publisher(Int32, '/shapes/square_count', 10)
        self.triangle_pub = self.create_publisher(Int32, '/shapes/triangle_count', 10)

        # 1 saniyede bir yayın
        self.timer = self.create_timer(1.0, self.publish_counts)

        # demo sayaçlar
        self.circle = 0
        self.square = 0
        self.triangle = 0

        self.get_logger().info("Shape Publisher started")

    def publish_counts(self):
        self.circle += 1
        self.square += 2
        self.triangle += 3

        msg = Int32()

        msg.data = self.circle
        self.circle_pub.publish(msg)

        msg.data = self.square
        self.square_pub.publish(msg)

        msg.data = self.triangle
        self.triangle_pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = ShapePublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
