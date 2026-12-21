import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox

class CelestialBody:
    def __init__(self, name: str, mass: float, position: list, velocity: list):
        self.name = name
        self.mass = mass
        combined = position + velocity
        self.state = np.array(combined, dtype=np.float64)

    @property
    def position(self) -> np.ndarray:
        return self.state[0:2]

    @property
    def velocity(self) -> np.ndarray:
        return self.state[2:4]

class GravitationalEngine:
    def __init__(self, central_body: CelestialBody):
        self.central_body = central_body
        self.G = 6.67430e-11
        self.GM = self.G * self.central_body.mass

    def get_derivatives(self, state: np.ndarray) -> np.ndarray:
        pos = state[0:2]
        vel = state[2:4]
        r = np.linalg.norm(pos)
        if r == 0:
            return np.zeros(4, dtype=np.float64)

        acc = -self.GM * pos / (r**3)
        return np.concatenate([vel, acc])

    def rk4_step(self, state: np.ndarray, dt: float) -> np.ndarray:
        k1 = dt * self.get_derivatives(state)
        k2 = dt * self.get_derivatives(state + 0.5 * k1)
        k3 = dt * self.get_derivatives(state + 0.5 * k2)
        k4 = dt * self.get_derivatives(state + k3)
        return state + (k1 + 2 * k2 + 2 * k3 + k4) / 6.0

    def euler_step(self, state: np.ndarray, dt: float) -> np.ndarray:
        return state + dt * self.get_derivatives(state)

class SimulationManager:
    def __init__(self, orbiting_body: CelestialBody, engine: GravitationalEngine):
        self.body = orbiting_body
        self.engine = engine

    def run(self, dt: float, total_time: float):
        steps = int(total_time / dt)
        self.pos_history = np.zeros((steps, 2), dtype=np.float64)
        self.euler_history = np.zeros((steps, 2), dtype=np.float64)
        self.energy_history = np.zeros(steps, dtype=np.float64)

        current_state = self.body.state.copy()
        euler_state = self.body.state.copy()

        for i in range(steps):
            self.pos_history[i] = current_state[0:2]
            self.euler_history[i] = euler_state[0:2]

            r = np.linalg.norm(current_state[0:2])
            v_sq = np.sum(current_state[2:4]**2)

            ke = 0.5 * v_sq
            pe = -self.engine.GM / r
            self.energy_history[i] = ke + pe

            current_state = self.engine.rk4_step(current_state, dt)
            euler_state = self.engine.euler_step(euler_state, dt)

        self.display_analysis_graphs()

    def display_analysis_graphs(self):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))

        ax1.plot(self.pos_history[:, 0], self.pos_history[:, 1], 'b-', label=f"{self.body.name} (RK4)")
        ax1.plot(self.euler_history[:, 0], self.euler_history[:, 1], '--', color="orange", label="Euler (1st-Order)")
        ax1.plot(0, 0, 'go', label=f"{self.engine.central_body.name}")
        ax1.set_xlabel("X Position (meters)")
        ax1.set_ylabel("Y Position (meters)")
        ax1.set_title("Orbital Trajectory Space")
        ax1.axis("equal")
        ax1.grid(True, linestyle=":")
        ax1.legend()

        initial_energy = self.energy_history[0]
        energy_drift = ((self.energy_history - initial_energy) / initial_energy) * 100
        ax2.plot(energy_drift, 'r-', label="RK4 Energy Drift %")
        ax2.set_xlabel("Simulation Steps")
        ax2.set_ylabel("Total Energy Error (%)")
        ax2.set_title("Engine Stability Evaluation")
        ax2.grid(True, linestyle=":")
        ax2.legend()

        plt.tight_layout()
        plt.show()

def launch_simulation():
    try:
        input_velocity = float(entry_v.get())
        if input_velocity <= 0:
            messagebox.showerror("Invalid Input", "Velocity must be greater than 0.")
            return

        earth = CelestialBody(name="Earth", mass=5.972e24, position=[0.0, 0.0], velocity=[0.0, 0.0])
        physics_engine = GravitationalEngine(central_body=earth)

        r_orbit = 6.771e6
        satellite = CelestialBody(
            name="Sat-1",
            mass=1000,
            position=[r_orbit, 0.0],
            velocity=[0.0, input_velocity]
        )

        sim = SimulationManager(orbiting_body=satellite, engine=physics_engine)
        sim.run(dt=10.0, total_time=8000.0)

    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid numeric value.")

root = tk.Tk()
root.title("RK4 Orbital Mechanics Simulator")

tk.Label(root, text="Gravitational Orbit Simulation Manager", font=("Arial", 16, "bold")).pack(pady=12, padx=15)
tk.Label(root, text="Enter Launch Velocity (m/s):", font=("Arial", 12)).pack(pady=5)

entry_v = tk.Entry(root, font=("Arial", 14), width=15)
entry_v.pack(pady=5)

tk.Button(root, text="Run Physics Model", command=launch_simulation, bg="green", fg="white", font=("Arial", 12, "bold")).pack(pady=20)

root.mainloop()