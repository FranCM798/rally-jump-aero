import math
import matplotlib.pyplot as plt

def simulate_jump(v0=38.0, ramp_deg=12.0, cl_front=-0.15, cl_rear=-0.65, dt=0.01):
    """
    Simplified 2D longitudinal flight and pitch dynamics simulation
    for a rally car leaving a high-speed crest/jump.
    """
    g = 9.81
    rho = 1.225
    area = 2.2          # Frontal reference area (m^2)
    mass = 1230.0       # Car mass (kg)
    iyy = 1800.0        # Pitch moment of inertia (kg*m^2)
    l_front = 1.25      # Distance CoG to front aero center (m)
    l_rear = 1.35       # Distance CoG to rear aero center (m)

    # Initial state
    t, x, y = 0.0, 0.0, 0.0
    theta = math.radians(ramp_deg)
    omega = math.radians(5.0)  # Initial nose-up pitch rate (rad/s)
    vx = v0 * math.cos(theta)
    vy = v0 * math.sin(theta)

    ts, xs, ys, thetas = [t], [x], [y], [math.degrees(theta)]

    while y >= 0.0 and t < 4.0:
        v_sq = vx**2 + vy**2
        q = 0.5 * rho * v_sq * area

        # Aerodynamic downforce (negative = downward)
        f_front = q * cl_front
        f_rear = q * cl_rear

        # Pitching moment around CoG (positive = nose up)
        m_pitch = f_rear * l_rear - f_front * l_front

        # Equations of motion
        ay = -g + (f_front + f_rear) / mass
        alpha = m_pitch / iyy

        vx = vx
        vy += ay * dt
        omega += alpha * dt

        x += vx * dt
        y += vy * dt
        theta += omega * dt
        t += dt

        ts.append(t)
        xs.append(x)
        ys.append(y)
        thetas.append(math.degrees(theta))

    return ts, xs, ys, thetas

if __name__ == "__main__":
    configs = {
        "Low Rear Wing": (-0.15, -0.35),
        "Baseline Rally Aero": (-0.15, -0.65),
        "High Rear Wing": (-0.15, -0.95),
    }

    plt.figure(figsize=(9, 5))
    for label, (clf, clr) in configs.items():
        ts, _, _, thetas = simulate_jump(cl_front=clf, cl_rear=clr)
        plt.plot(ts, thetas, label=label)

    plt.title("Airborne Pitch Attitude During a High-Speed Rally Jump")
    plt.xlabel("Time airborne (s)")
    plt.ylabel("Pitch angle (deg)")
    plt.axhline(0, color="gray", linestyle="--", linewidth=0.8)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
