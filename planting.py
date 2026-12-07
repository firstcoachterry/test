from pybricks.hubs import PrimeHub
from pybricks.parameters import Axis, Color, Direction, Port, Stop
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import run_task, wait

import robot_settings


async def go(robot: robot_settings.Robot):
  """ Runs mission 14"""
  robot.drive.reset(0)
  robot.right_attachment_motor.reset_angle(0)
  robot.drive.settings(straight_speed=(300))
  await robot.drive.straight(270)
  """lowers attachment"""
  #robot.drive.settings(straight_speed=(150))
  """Slows Robot"""
  await wait(100)
  """Shakes the Box"""
  robot.drive.settings(500)
  await robot.drive.straight(-500)
  """Returns Robot"""
  



if __name__ == "__main__":
  run_task(go(robot_settings.Robot()))
