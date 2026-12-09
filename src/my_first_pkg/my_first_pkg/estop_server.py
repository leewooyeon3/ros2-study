import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool


class EStopServer(Node):
    def __init__(self):
        super().__init__('estop_server')
        self.estop_active = False
        self.srv = self.create_service(SetBool, 'set_estop', self.handle_estop)
        self.get_logger().info('비상정지 서버 준비 완료')

    def handle_estop(self, request, response):
        self.estop_active = request.data
        if self.estop_active:
            response.message = '비상정지 작동: 로봇 정지'
            self.get_logger().warn(response.message)
        else:
            response.message = '비상정지 해제: 운행 가능'
            self.get_logger().info(response.message)
        response.success = True
        return response


def main(args=None):
    rclpy.init(args=args)
    node = EStopServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
