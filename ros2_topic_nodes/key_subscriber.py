import rclpy
from rclpy.node import Node
from ros2_topic_pkg.msg import KeyMsg
import os

STUDENT_ID = "2100"  # Publisherと同じに
TOPIC_NAME = f"topic_{STUDENT_ID}"

class KeySubscriber(Node):
    def __init__(self):
        super().__init__(f"key_sub_{STUDENT_ID}")
        self.sub = self.create_subscription(KeyMsg, TOPIC_NAME, self.cb, 10)

    def cb(self, msg: KeyMsg):
        # 表示フォーマットは自由。見やすく2値を出す
        self.get_logger().info(f"sub throttle={msg.throttle}  turning={msg.turning}")

def main():
    os.environ['RCUTILS_CONSOLE_OUTPUT_FORMAT'] = '{message}'
    rclpy.init()
    node = KeySubscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()

