#!/usr/bin/env python3

import rospy
from std_msgs.msg import String
import time

class ActionExecutionNode:
    def __init__(self):
        rospy.init_node('action_execution_node')

        # Parameters
        self.action_duration = rospy.get_param('~action_duration', 2.0)

        # Subscriber
        rospy.Subscriber('/navigation_command', String, self.command_callback)

        # Publisher
        self.pub = rospy.Publisher('/action_status', String, queue_size=10)

        rospy.loginfo("Action Execution Node Started")

    def command_callback(self, msg):
        command = msg.data.lower()
        rospy.loginfo(f"Received command: {command}")

        # Execute action
        if command == "move_left":
            self.execute_action("Moving Left")
        elif command == "move_right":
            self.execute_action("Moving Right")
        elif command == "move_forward":
            self.execute_action("Moving Forward")
        elif command == "stop":
            self.execute_action("Stopping")
        else:
            rospy.logwarn("Unknown command")

    def execute_action(self, action_name):
        rospy.loginfo(f"Executing: {action_name}")

        # Simulate action duration
        time.sleep(self.action_duration)

        # Publish status
        status_msg = String()
        status_msg.data = f"{action_name} Done"
        self.pub.publish(status_msg)

        rospy.loginfo("Action completed")


if __name__ == '__main__':
    try:
        node = ActionExecutionNode()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass