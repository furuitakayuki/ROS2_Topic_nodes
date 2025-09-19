import rclpy
from rclpy.node import Node
from ros2_topic_pkg.msg import TestMsg

class PublisherNode(Node):
    def __init__(self):
        super().__init__('publisher_node')
        self.publisher_ = self.create_publisher(TestMsg, 'test_topic', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = TestMsg()
        msg.data_1 = self.i
        msg.data_2 = self.i * 2
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data_1}, {msg.data_2}')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    node = PublisherNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
