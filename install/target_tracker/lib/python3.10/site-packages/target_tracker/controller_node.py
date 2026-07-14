#!/usr/bin/env python3

import math
import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan


class ControllerNode(Node):

    def __init__(self):
        super().__init__('controller_node')

        self.subscription = self.create_subscription(
            Float32,
            '/target_x',
            self.target_callback,
            10
        )

        self.scan_subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )

        self.cmd_pub = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.image_center = 320.0

        self.last_target_x = None
        self.front_distance = float('inf')

        self.last_tag_time = self.get_clock().now()

        self.timer = self.create_timer(
            0.1,
            self.control_loop
        )

        self.get_logger().info("Controller Node Started")

    def target_callback(self, msg):

        self.last_target_x = msg.data
        self.last_tag_time = self.get_clock().now()

    def scan_callback(self, msg):

        valid_ranges = []

        for r in msg.ranges[:20]:
            if math.isfinite(r):
                valid_ranges.append(r)

        for r in msg.ranges[-20:]:
            if math.isfinite(r):
                valid_ranges.append(r)

        if len(valid_ranges) > 0:
            self.front_distance = min(valid_ranges)
        else:
            self.front_distance = float('inf')

    def control_loop(self):

        twist = Twist()

        time_since_tag = (
            self.get_clock().now() - self.last_tag_time
        ).nanoseconds / 1e9

        if self.front_distance < 0.40:

            twist.linear.x = 0.0
            twist.angular.z = 0.6

            self.cmd_pub.publish(twist)
            return

        if self.last_target_x is None or time_since_tag > 1.0:

            twist.linear.x = 0.10
            twist.angular.z = 0.20

            self.cmd_pub.publish(twist)
            return

        error = self.last_target_x - self.image_center

        if error < -40:

            twist.linear.x = 0.0
            twist.angular.z = 0.4

        elif error > 40:

            twist.linear.x = 0.0
            twist.angular.z = -0.4

        else:

            twist.linear.x = 0.15
            twist.angular.z = 0.0

        self.cmd_pub.publish(twist)


def main(args=None):

    rclpy.init(args=args)

    node = ControllerNode()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()
