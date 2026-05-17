import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


def check_number(msg, node):

    number = msg.data

    if number % 2 == 0:
        node.get_logger().info("EVEN: %d" % number)

    else:
        node.get_logger().info("ODD: %d" % number)


def main():

    rclpy.init()

    node = Node("even_odd_subscriber")

    subscription = node.create_subscription(
        Int32,
        "/numbers",
        lambda msg: check_number(msg, node),
        10
    )

    rclpy.spin(node)

    rclpy.shutdown()


if __name__ == "__main__":
    main()