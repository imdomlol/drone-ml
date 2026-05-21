"""PyBullet smoke test.

Headless: loads a stock R2D2 URDF from pybullet_data, drops it on a plane,
steps the physics loop at 240 Hz for 1 simulated second, prints the final
position. Confirms install + fixed-step loop work before we touch the
quadrotor.

Run: python sim/smoke_test.py
"""

import time

import pybullet as p
import pybullet_data


SIM_HZ = 240
DURATION_S = 10.0


def main() -> None:
    client = p.connect(p.DIRECT)
    p.setAdditionalSearchPath(pybullet_data.getDataPath())
    p.setGravity(0, 0, -9.81)
    p.setTimeStep(1.0 / SIM_HZ)

    p.loadURDF("plane.urdf")
    body = p.loadURDF("r2d2.urdf", basePosition=[0, 0, 1.0])

    steps = int(DURATION_S * SIM_HZ)
    wall_start = time.perf_counter()
    for _ in range(steps):
        p.stepSimulation()
    wall_elapsed = time.perf_counter() - wall_start

    pos, _ = p.getBasePositionAndOrientation(body)
    p.disconnect(client)

    print(f"steps: {steps}")
    print(f"sim time: {DURATION_S:.3f} s")
    print(f"wall time: {wall_elapsed:.3f} s")
    print(f"final position: x={pos[0]:.3f}, y={pos[1]:.3f}, z={pos[2]:.3f}")


if __name__ == "__main__":
    main()
