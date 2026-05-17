import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32
import random


def publish_number(node, publisher):

    msg = Int32()

    msg.data = random.randint(1, 100)

    publisher.publish(msg)

    node.get_logger().info("Publishing: %d" % msg.data)


def main():

    rclpy.init()

    node = Node("number_publisher")

    publisher = node.create_publisher(Int32, "/numbers", 10)

    timer = node.create_timer(
        1.5,
        lambda: publish_number(node, publisher)
    )

    rclpy.spin(node)

    rclpy.shutdown()


if __name__ == "__main__":
    main()