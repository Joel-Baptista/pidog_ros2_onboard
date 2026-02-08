import rclpy
from rclpy.node import Node

from std_msgs.msg import String

from robot_hat.modules import Ultrasonic
from robot_hat.pin import Pin


class UltrasonicNode(Node):

    def __init__(self):
        super().__init__('imu')
        self.publisher_ = self.create_publisher(String, 'imu_data', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

        echo = Pin('D0')
        trig = Pin('D1')
        self.ultrasonic = Ultrasonic(trig, echo, timeout=0.017)
        self.get_logger().info('Initialized ultrasonic node')
        # self.ultrasonic = Ultrasonic(0, 0, timeout=0.017)

    def timer_callback(self):
        val = round(float(self.ultrasonic.read()), 2)
        msg = String()
        msg.data = val
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)

def main(args=None):
    rclpy.init(args=args)

    comm = UltrasonicNode()

    rclpy.spin(comm)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    comm.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()