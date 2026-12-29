import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class MonitorNode(Node):
    def __init__(self):
        super().__init__('monitor_node')
        self.subscription = self.create_subscription(
            String,
            '/status_robot_obat',
            self.listener_callback,
            10,
        )
        self.get_logger().info('Monitor Node siap memantau perjalanan robot obat!')

    def listener_callback(self, msg):
        self.get_logger().info(f'[STATUS] {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = MonitorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()