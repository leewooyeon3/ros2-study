import sys

import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool


class EStopClient(Node):
    def __init__(self):
        super().__init__('estop_client')
        self.cli = self.create_client(SetBool, 'set_estop')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('비상정지 서버를 기다리는 중...')

    def send_request(self, activate):
        request = SetBool.Request()
        request.data = activate
        return self.cli.call_async(request)


def main(args=None):
    rclpy.init(args=args)
    activate = not (len(sys.argv) > 1 and sys.argv[1] == 'off')
    node = EStopClient()
    future = node.send_request(activate)
    rclpy.spin_until_future_complete(node, future)
    result = future.result()
    node.get_logger().info(f'응답: success={result.success}, message={result.message}')
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
