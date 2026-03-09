import json
import matplotlib.pyplot as plt

from robot import HumanoidRobot
from trajectory import cubic_trajectory


def load_poses(filename: str):
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)


def plot_joint_trajectories(time_points, trajectories):
    plt.figure(figsize=(12, 7))

    for joint_name, values in trajectories.items():
        plt.plot(time_points, values, label=joint_name)

    plt.title("Humanoid Joint Trajectories")
    plt.xlabel("Time (s)")
    plt.ylabel("Joint Angle (degrees)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def main():
    robot = HumanoidRobot()

    poses = load_poses("poses.json")

    start_pose = poses["start_pose"]
    target_pose = poses["target_pose"]

    duration = 5.0
    steps = 100

    time_points = [i * duration / (steps - 1) for i in range(steps)]

    all_trajectories = {}

    print("\n=== Humanoid Joint Trajectory Planner ===\n")

    for joint_name in robot.joints:
        q0 = start_pose[joint_name]
        qf = target_pose[joint_name]

        trajectory = cubic_trajectory(q0, qf, duration, steps)
        all_trajectories[joint_name] = trajectory

        print(f"{joint_name}: {q0:.2f}° -> {qf:.2f}°")

    print("\nTrajectory planning completed successfully.\n")

    plot_joint_trajectories(time_points, all_trajectories)


if __name__ == "__main__":
    main()