from pybricks.hubs import PrimeHub
from pybricks.parameters import Axis, Color, Direction, Port, Stop
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import run_task, wait, multitask

import robot_settings


async def go(robot: robot_settings.Robot):
  """Runs missions 5, 8, and 9"""
  robot.drive.reset(0)
  robot.drive.settings(straight_speed=300)
  robot.left_attachment_motor.reset_angle(0)
  robot.right_attachment_motor.reset_angle(0)
  robot.right_attachment_motor.run_until_stalled(speed=-500, duty_limit=40)
  await robot.drive.straight(-5)
  robot.drive.settings(straight_speed=500)
  await robot.drive.straight(780)
  robot.drive.settings(straight_speed=300)
  await robot.right_attachment_motor.run_angle(speed=100, rotation_angle=35)
  await robot.right_attachment_motor.run_angle(speed=100, rotation_angle=100)
  await robot.right_attachment_motor.run_angle(speed=100, rotation_angle=-100)
  await robot.right_attachment_motor.run_angle(speed=1000, rotation_angle=200)
  await robot.right_attachment_motor.run_angle(speed=1000, rotation_angle=-200)
  await multitask(
  robot.right_attachment_motor.run_angle(speed=1000, rotation_angle=250),
  robot.drive.straight(35),
  race=False
  )
  await robot.drive.straight(-145)
  await robot.drive.turn(-90)
  await robot.drive.straight(-290)
  await robot.drive.turn(90)
  await robot.right_attachment_motor.run_until_stalled(speed=-1000, duty_limit=40)
  robot.right_attachment_motor.run_angle(speed=1000, rotation_angle=90)
  await robot.drive.straight(130)
  robot.right_attachment_motor.run_angle(speed=300, rotation_angle=175)
  await wait(500)
  await robot.right_attachment_motor.run_angle(speed=300, rotation_angle=150)
  await robot.drive.straight(-50)
  robot.right_attachment_motor.run_until_stalled(speed=1000, duty_limit=40)
  await robot.drive.straight(40)
  await robot.drive.turn(-15)
  await robot.drive.turn(15)
  await robot.drive.straight(5)
  await robot.left_attachment_motor.run_angle(speed=1000, rotation_angle=-7200)
  robot.left_attachment_motor.run_angle(speed=1000, rotation_angle=7200)
  await wait(1000)
  await robot.drive.straight(-100)
  await robot.drive.turn(-135)
  robot.drive.settings(straight_speed=500)
  await robot.drive.straight(750)


if __name__ == "__main__":
  run_task(go(robot_settings.Robot()))