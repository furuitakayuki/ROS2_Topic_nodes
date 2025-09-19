import rclpy
from rclpy.node import Node
from ros2_topic_pkg.msg import TestMsg

class SubscriberNode(Node):
    def __init__(self):
        super().__init__('subscriber_node')
        self.subscription = self.create_subscription(
            TestMsg,
            'test_topic',
            self.listener_callback,
            10)
        self.subscription  # 防止: 変数未使用の警告

    def listener_callback(self, msg):
        self.get_logger().info(f'Received: {msg.data_1}, {msg.data_2}')

def main(args=None):
    rclpy.init(args=args)
    node = SubscriberNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
