#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Image
from nav_msgs.msg import Odometry
from std_msgs.msg import Float32

from visualization_msgs.msg import Marker
from visualization_msgs.msg import MarkerArray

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

        # NEW: RViz Marker Publisher
        self.marker_pub = self.create_publisher(
            MarkerArray,
            '/apriltag_markers',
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


    # ---------------- NEW FUNCTION ---------------- #

    def publish_markers(self):

        marker_array = MarkerArray()

        marker_index = 0

        for tag_id, pose in self.detected_tags.items():

            marker = Marker()

            marker.header.frame_id = "map"
            marker.header.stamp = self.get_clock().now().to_msg()

            marker.ns = "apriltags"
            marker.id = marker_index

            marker.type = Marker.SPHERE
            marker.action = Marker.ADD

            marker.pose.position.x = pose["x"]
            marker.pose.position.y = pose["y"]
            marker.pose.position.z = 0.20

            marker.pose.orientation.w = 1.0

            marker.scale.x = 0.25
            marker.scale.y = 0.25
            marker.scale.z = 0.25

            marker.color.r = 1.0
            marker.color.g = 0.0
            marker.color.b = 0.0
            marker.color.a = 1.0

            marker_array.markers.append(marker)

            text = Marker()

            text.header.frame_id = "map"
            text.header.stamp = self.get_clock().now().to_msg()

            text.ns = "apriltag_labels"
            text.id = marker_index + 100

            text.type = Marker.TEXT_VIEW_FACING
            text.action = Marker.ADD

            text.pose.position.x = pose["x"]
            text.pose.position.y = pose["y"]
            text.pose.position.z = 0.55

            text.pose.orientation.w = 1.0

            text.scale.z = 0.20

            text.color.r = 1.0
            text.color.g = 1.0
            text.color.b = 1.0
            text.color.a = 1.0

            text.text = f"Tag {tag_id}"

            marker_array.markers.append(text)

            marker_index += 1

        self.marker_pub.publish(marker_array)

    # ------------------------------------------------ #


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

                # NEW
                self.publish_markers()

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
