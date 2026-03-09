def cubic_trajectory(q0, qf, T, steps):
    """
    Generates cubic trajectory between q0 and qf.
    Boundary conditions:
    initial velocity = 0
    final velocity = 0

    q(t) = a0 + a1*t + a2*t^2 + a3*t^3
    """

    a0 = q0
    a1 = 0
    a2 = 3 * (qf - q0) / (T ** 2)
    a3 = -2 * (qf - q0) / (T ** 3)

    trajectory = []

    for i in range(steps):
        t = i * T / (steps - 1)
        q = a0 + a1 * t + a2 * (t ** 2) + a3 * (t ** 3)
        trajectory.append(q)

    return trajectory