"""Minimal PyBullet Crazyflie environment.

Phase 1 scaffold. Loads the URDF, exposes reset/step/close, and converts per-motor
RPM commands into thrusts applied at each prop location in body +Z. No reaction
torques, no drag, no sensor noise. Those land in tasks 4 and 5.

Demo: python sim/envs/crazyflie_env.py
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pybullet as p
import pybullet_data


URDF_PATH = Path(__file__).resolve().parent.parent / "urdf" / "cf2x.urdf"

SIM_HZ = 240
GRAVITY = 9.81

# Crazyflie constants. Sourced from the <properties> block in cf2x.urdf.
MASS_KG = 0.027
KF = 3.16e-10  # thrust coefficient: F_motor = KF * rpm^2 (Newtons, rpm in actual RPM)

# Motor positions in base-link frame. Order matches the URDF prop link numbering:
# 0=front-right (+x,-y), 1=back-right (-x,-y), 2=back-left (-x,+y), 3=front-left (+x,+y).
MOTOR_POSITIONS = np.array(
    [
        [+0.028, -0.028, 0.0],
        [-0.028, -0.028, 0.0],
        [-0.028, +0.028, 0.0],
        [+0.028, +0.028, 0.0],
    ]
)


@dataclass
class State:
    position: np.ndarray          # (3,) world x, y, z
    orientation_quat: np.ndarray  # (4,) x, y, z, w (PyBullet convention)
    linear_velocity: np.ndarray   # (3,) world frame
    angular_velocity: np.ndarray  # (3,) world frame


class CrazyflieEnv:
    """Minimal quadrotor env. Action: 4-vector of motor RPMs. Observation: State."""

    def __init__(self, gui: bool = False, init_position=(0.0, 0.0, 0.5)) -> None:
        self.gui = gui
        self.init_position = np.array(init_position, dtype=float)
        self._client = p.connect(p.GUI if gui else p.DIRECT)
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        self._body: int | None = None

    def reset(self) -> State:
        p.resetSimulation(physicsClientId=self._client)
        p.setGravity(0, 0, -GRAVITY, physicsClientId=self._client)
        p.setTimeStep(1.0 / SIM_HZ, physicsClientId=self._client)
        p.loadURDF("plane.urdf", physicsClientId=self._client)
        self._body = p.loadURDF(
            str(URDF_PATH),
            basePosition=self.init_position.tolist(),
            flags=p.URDF_USE_INERTIA_FROM_FILE,
            physicsClientId=self._client,
        )
        return self._observe()

    def step(self, action: np.ndarray) -> State:
        action = np.asarray(action, dtype=float).reshape(4)
        thrusts = KF * np.square(action)
        for i, force in enumerate(thrusts):
            p.applyExternalForce(
                objectUniqueId=self._body,
                linkIndex=-1,
                forceObj=[0.0, 0.0, float(force)],
                posObj=MOTOR_POSITIONS[i].tolist(),
                flags=p.LINK_FRAME,
                physicsClientId=self._client,
            )
        p.stepSimulation(physicsClientId=self._client)
        return self._observe()

    def close(self) -> None:
        if self._client is not None:
            p.disconnect(self._client)
            self._client = None

    def _observe(self) -> State:
        pos, ori = p.getBasePositionAndOrientation(self._body, physicsClientId=self._client)
        lin, ang = p.getBaseVelocity(self._body, physicsClientId=self._client)
        return State(
            position=np.array(pos),
            orientation_quat=np.array(ori),
            linear_velocity=np.array(lin),
            angular_velocity=np.array(ang),
        )


def hover_rpm() -> float:
    """RPM per motor that should (approximately) hover the Crazyflie under gravity."""
    per_motor_thrust = MASS_KG * GRAVITY / 4.0
    return float(np.sqrt(per_motor_thrust / KF))


def main() -> None:
    env = CrazyflieEnv()
    state = env.reset()
    print(f"start position: {state.position}")
    print(f"hover RPM target: {hover_rpm():.1f}")

    action = np.full(4, hover_rpm())
    duration_s = 2.0
    for _ in range(int(duration_s * SIM_HZ)):
        state = env.step(action)
    print(f"after {duration_s:.1f}s @ hover RPM:")
    print(f"  position: {state.position}")
    print(f"  linear velocity: {state.linear_velocity}")
    print(f"  angular velocity: {state.angular_velocity}")
    env.close()


if __name__ == "__main__":
    main()
