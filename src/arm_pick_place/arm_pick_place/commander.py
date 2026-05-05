#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


def main(args=None):
    rclpy.init(args=args)
    node = Node('arm_commander')
    pub = node.create_publisher(String, 'arm_command', 10)

    print("========================================")
    print("   MyCobot280 MoveIt Console (Pick & Place)")
    print("========================================")
    print("Format: [Mode] [x] [y] [z]   Unit: mm")
    print("Modes:  pick / place / home")
    print("Ex:     pick 150 0 160")
    print("        place 200 -80 160")
    print("        home")
    print("Enter 'q' to quit")
    print("----------------------------------------")

    try:
        while rclpy.ok():
            s = input("\nPlease enter command >>> ").strip()
            if s.lower() == "q":
                break

            msg = String()
            msg.data = s
            pub.publish(msg)
            print(f"📡 Sent: {s}")
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        # Ensure rclpy is still active before shutting down
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
