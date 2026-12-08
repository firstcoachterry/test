from pybricks.hubs import PrimeHub
from pybricks.parameters import Axis, Color, Direction, Port, Stop
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import run_task, wait

import robot_settings


async def go(robot: robot_settings.Robot):
  robot.drive.reset()
  robot.drive.settings(400)
  await robot.drive.straight(725, Stop.HOLD)
  robot.drive.settings(straight_speed=250)
  await robot.drive_until_color(speed=250, left=True, right=False)
  await robot.drive.turn(angle=30)
  await robot.drive.straight(145)
  await robot.right_attachment_motor.run_angle(speed=700, rotation_angle=-200)
  await robot.right_attachment_motor.run_angle(speed=700, rotation_angle=200)
  await robot.drive.straight(-220)
  await robot.left_attachment_motor.run_angle(speed=700, rotation_angle=-270)
  await robot.drive.turn(angle=60)
  await robot.drive.straight(100)
  await robot.left_attachment_motor.run_angle(speed=100, rotation_angle=85)
  await robot.drive.turn(18)
  await robot.drive.turn(-18)
  await robot.left_attachment_motor.run_angle(speed=700, rotation_angle=-120)
  await robot.drive.straight(-125)
  await robot.drive.turn(angle=17)
  await robot.drive.straight(15)
  await robot.left_attachment_motor.run_angle(speed=700, rotation_angle=100)
  await robot.left_attachment_motor.run_angle(speed=700, rotation_angle=-70)
  await robot.drive.turn(angle=30)
  await robot.drive.straight(100)
  await robot.drive.turn(angle=45)
  robot.drive.settings(600)
  robot.left_attachment_motor.run_angle(speed=700, rotation_angle=100)
  await robot.drive.straight(600)



if __name__ == "__main__":
  run_task(go(robot_settings.Robot()))