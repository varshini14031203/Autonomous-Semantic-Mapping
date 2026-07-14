#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Image
from nav_msgs.msg import Odometry
from std_msgs.msg import Float32

from cv_bridge import CvBridge

from pupil_apriltags import Detector

import cv2


class VisionNode(Node):

    def __init__(self):
        super().__init__('vision_node')

        self.bridge = CvBridge()

        self.detector = Detector(
            families="tag36h11"
        )

        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )

        self.odom_subscription = self.create_subscription(
            Odometry,
            '/odom',
            self.odom_callback,
            10
        )

        self.target_pub = self.create_publisher(
            Float32,
            '/target_x',
            10
        )

        # Robot pose
        self.robot_x = 0.0
        self.robot_y = 0.0
        self.robot_orientation = None

        # Semantic landmark database
        self.detected_tags = {}

        self.get_logger().info("AprilTag Vision Node Started")


    def odom_callback(self, msg):

        self.robot_x = msg.pose.pose.position.x
        self.robot_y = msg.pose.pose.position.y
        self.robot_orientation = msg.pose.pose.orientation


    def image_callback(self, msg):

        frame = self.bridge.imgmsg_to_cv2(
            msg,
            desired_encoding='bgr8'
        )

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        detections = self.detector.detect(gray)

        for tag in detections:

            cx = float(tag.center[0])
            cy = float(tag.center[1])

            target_msg = Float32()
            target_msg.data = cx

            self.target_pub.publish(target_msg)

            # Store tag only once
            if tag.tag_id not in self.detected_tags:

                self.detected_tags[tag.tag_id] = {

                    "x": self.robot_x,
                    "y": self.robot_y

                }

                self.get_logger().info(
                    f"NEW TAG {tag.tag_id} STORED"
                )

                self.get_logger().info(
                    f"Robot Position : ({self.robot_x:.2f}, {self.robot_y:.2f})"
                )

                self.get_logger().info(
                    f"Current Database : {self.detected_tags}"
                )

            cv2.circle(
                frame,
                (int(cx), int(cy)),
                8,
                (0, 255, 0),
                -1
            )

            cv2.putText(
                frame,
                f"Tag ID: {tag.tag_id}",
                (int(cx), int(cy) - 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            corners = tag.corners.astype(int)

            for i in range(4):

                pt1 = tuple(corners[i])
                pt2 = tuple(corners[(i + 1) % 4])

                cv2.line(
                    frame,
                    pt1,
                    pt2,
                    (255, 0, 0),
                    2
                )

        cv2.imshow(
            "AprilTag Camera",
            frame
        )

        cv2.waitKey(1)


def main(args=None):

    rclpy.init(args=args)

    node = VisionNode()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()
