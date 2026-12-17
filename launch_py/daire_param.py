import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DaireParam(Node):

    def __init__(self):
        super().__init__('daire_param')

        self.declare_parameter('hiz', 2.0)
        hiz = self.get_parameter('hiz').value

        self.publisher = self.create_publisher(
            Twist,
            'turtle1/cmd_vel',
            10
        )

        mesaj = Twist()
        mesaj.linear.x = float(hiz)
        mesaj.angular.z = 2.0

        self.timer = self.create_timer(
            0.1,
            lambda: self.publisher.publish(mesaj)
        )


def main(args=None):
    rclpy.init(args=args)
    node = DaireParam()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
    
