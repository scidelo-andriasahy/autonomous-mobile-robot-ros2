#!/usr/bin/env python3

import rclpy
from geometry_msgs.msg import Twist
import sys
import select
import termios
import tty

class RobotTeleop:
    def __init__(self):
        rclpy.init()
        self.node = rclpy.create_node('robot_teleop')
        self.publisher = self.node.create_publisher(Twist, '/cmd_vel', 10)
        
        self.max_linear_speed = 1.0  # m/s
        self.max_angular_speed = 2.0  # rad/s
        
        self.current_linear = 0.0
        self.current_angular = 0.0
        
        self.linear_step = 0.1  # increment for linear velocity
        self.angular_step = 0.2  # increment for angular velocity
        
        self.print_help()
        
    def print_help(self):
        print("\n" + "="*50)
        print("Robot Teleop Control")
        print("="*50)
        print("\nLinear Velocity Control:")
        print("  w - increase forward speed")
        print("  s - decrease forward speed")
        print("  x - stop (zero velocity)")
        print(f"  Current: {self.current_linear:.2f} m/s")
        
        print("\nAngular Velocity Control:")
        print("  a - increase counter-clockwise rotation")
        print("  d - increase clockwise rotation")
        print("  x - stop (zero velocity)")
        print(f"  Current: {self.current_angular:.2f} rad/s")
        
        print("\nOther:")
        print("  space - emergency stop (all zeros)")
        print("  h - show this help")
        print("  q - quit")
        print("="*50 + "\n")
        
    def get_key(self):
        try:
            tty.setraw(sys.stdin)
            select.select([sys.stdin], [], [], 0)
            key = sys.stdin.read(1)
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, termios.tcgetattr(sys.stdin))
            return key
        except:
            return None
    
    def send_velocity(self):
        twist = Twist()
        twist.linear.x = self.current_linear
        twist.angular.z = self.current_angular
        self.publisher.publish(twist)
        print(f"[Linear: {self.current_linear:.2f} m/s | Angular: {self.current_angular:.2f} rad/s]")
    
    def increase_linear(self):
        self.current_linear = min(self.max_linear_speed, self.current_linear + self.linear_step)
        self.send_velocity()
    
    def decrease_linear(self):
        self.current_linear = max(-self.max_linear_speed, self.current_linear - self.linear_step)
        self.send_velocity()
    
    def increase_angular_ccw(self):
        self.current_angular = min(self.max_angular_speed, self.current_angular + self.angular_step)
        self.send_velocity()
    
    def increase_angular_cw(self):
        self.current_angular = max(-self.max_angular_speed, self.current_angular - self.angular_step)
        self.send_velocity()
    
    def emergency_stop(self):
        self.current_linear = 0.0
        self.current_angular = 0.0
        self.send_velocity()
        print("[EMERGENCY STOP]")
    
    def run(self):
        print("Ready! Click this window and press keys to control the robot.\n")
        while True:
            try:
                key = self.get_key()
                
                if key is None:
                    continue
                
                if key == 'w':
                    self.increase_linear()
                elif key == 's':
                    self.decrease_linear()
                elif key == 'a':
                    self.increase_angular_ccw()
                elif key == 'd':
                    self.increase_angular_cw()
                elif key == 'x':
                    self.current_linear = 0.0
                    self.current_angular = 0.0
                    self.send_velocity()
                elif key == ' ':
                    self.emergency_stop()
                elif key == 'h':
                    self.print_help()
                elif key == 'q':
                    self.emergency_stop()
                    print("Exiting...")
                    break
                    
            except KeyboardInterrupt:
                self.emergency_stop()
                print("\nInterrupted")
                break
            except Exception as e:
                print(f"Error: {e}")
                continue

def main():
    try:
        teleop = RobotTeleop()
        teleop.run()
    finally:
        rclpy.shutdown()

if __name__ == '__main__':
    main()
