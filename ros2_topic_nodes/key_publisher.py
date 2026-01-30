import rclpy
from rclpy.node import Node
from ros2_topic_pkg.msg import KeyMsg  # ← msgパッケージ名に合わせる
import pygame
import os

# ★自分の学籍番号を入れる
STUDENT_ID = "2100"
TOPIC_NAME = f"topic_{STUDENT_ID}"

class KeyPublisher(Node):
    def __init__(self):
        super().__init__(f"key_pub_{STUDENT_ID}")
        self.pub = self.create_publisher(KeyMsg, TOPIC_NAME, 10)

        pygame.init()
        pygame.display.set_caption("WASD Key Publisher (click here)")
        self.screen = pygame.display.set_mode((200, 120))  # キー取得用の最小ウィンドウ

        # 課題規定：10Hz（= 0.1s）
        self.timer = self.create_timer(0.1, self.timer_cb)

    def _read_keys(self):
        # イベント更新（非ブロッキング）
        pygame.event.pump()
        keys = pygame.key.get_pressed()

        w = keys[pygame.K_w]
        s = keys[pygame.K_s]
        a = keys[pygame.K_a]
        d = keys[pygame.K_d]

        # 仕様：同時押しは0、排他的に1/2
        if w and not s:
            throttle = 1
        elif s and not w:
            throttle = 2
        else:
            throttle = 0

        if a and not d:
            turning = 1
        elif d and not a:
            turning = 2
        else:
            turning = 0

        return throttle, turning

    def timer_cb(self):
        throttle, turning = self._read_keys()
        msg = KeyMsg()
        msg.throttle = int(throttle)
        msg.turning  = int(turning)
        self.pub.publish(msg)
        self.get_logger().info(f"pub throttle={msg.throttle}  turning={msg.turning}")

def main():
    os.environ['RCUTILS_CONSOLE_OUTPUT_FORMAT'] = '{message}'
    rclpy.init()
    node = KeyPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        pygame.quit()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()

