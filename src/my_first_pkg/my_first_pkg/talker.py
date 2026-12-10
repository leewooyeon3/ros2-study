import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Talker(Node):
    def __init__(self):
        super().__init__('talker')

        self.declare_parameter('robot_name', 'inspector_01')
        self.declare_parameter('publish_period', 1.0)

        self.robot_name = self.get_parameter('robot_name').value
        period = self.get_parameter('publish_period').value

        self.publisher_ = self.create_publisher(String, 'patrol_status', 10)
        self.timer = self.create_timer(period, self.timer_callback)
        self.count = 0

        self.get_logger().info(
            f'시작: robot_name={self.robot_name}, publish_period={period}초')

    def timer_callback(self):
        msg = String()
        msg.data = f'[{self.robot_name}] 순찰 중: {self.count}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'보냄: {msg.data}')
        self.count += 1


def main(args=None):
    rclpy.init(args=args)
    node = Talker()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
