# PROGRAM'S GOAL: Simulate a simple mass-spring system by numerical integration (RK4 method). 
# Additionally, the program should be capable of plotting results along time and phase space.

# Libraries
import numpy as np                  # Numerical utilities
import matplotlib.pyplot as plt     # Plotting utilities
import matplotlib.animation as animation    # Animation

# Variables 
velocity = 1.0                      # Velocity of the body 
position = 0.0                      # Position of the body
time = 0.0                          # Simulation time

# Runge-kutta variables
k1 = np.array([0.0, 0.0])
k2 = np.array([0.0, 0.0])
k3 = np.array([0.0, 0.0])
k4 = np.array([0.0, 0.0])

h = 10e-2

# Results matrix

evolution_matrix = np.array([0.0, 0.0, 0.0])

# Constants 
Sc = 5.0                            # Spring constant 
m = 10.0                             # Body mass
t_max = 100.0                       # Maximum simulation time 

# Auxilliary functions

def dxdt(v: float) -> float:
    """_summary_

    Args:
        v (float): _description_

    Returns:
        float: _description_
    """
    
    return v
    
def dvdt(x: float) -> float:
    """_summary_

    Args:
        x (float): _description_

    Returns:
        float: _description_
    """
    
    return -1.0 * (Sc * x / m) 

# Main program

while time <= t_max: 
    
    evolution_matrix = np.vstack((evolution_matrix, [time, position, velocity]))
    
    k1 = h * np.array([dxdt(velocity), dvdt(position)])
    k2 = h * np.array([dxdt(velocity + 0.5 * k1[1]), dvdt(position + 0.5 * k1[0])])
    k3 = h * np.array([dxdt(velocity + 0.5 * k2[1]), dvdt(position + 0.5 * k2[0])])
    k4 = h * np.array([dxdt(velocity + k3[1]), dvdt(position + k3[0])])
    
    velocity += (1.0/6.0) * (k1[1] + 2.0 * k2[1] + 2.0 * k3[1] + k4[1])
    position += (1.0/6.0) * (k1[0] + 2.0 * k2[0] + 2.0 * k3[0] + k4[0])
    
    time += h 

np.savetxt(fname="results.dat", X=evolution_matrix, fmt="%.8f")

def plot_position_velocity():
    data = evolution_matrix[1:]  # remove initial dummy row
    x = data[:, 1]
    v = data[:, 2]

    fig, ax = plt.subplots()
    line, = ax.plot([], [], lw=2)
    
    ax.set_xlim(np.min(x), np.max(x))
    ax.set_ylim(np.min(v), np.max(v))
    ax.set_xlabel("Position")
    ax.set_ylabel("Velocity")
    ax.set_title("Phase Space (x vs v)")

    def update(frame):
        line.set_data(x[:frame], v[:frame])
        return line,

    ani = animation.FuncAnimation(
        fig, update, frames=len(x), interval=20, blit=True
    )

    ani.save("phase_space.gif", writer="pillow")
    plt.close()

def plot_velocity_time():
    data = evolution_matrix[1:]
    t = data[:, 0]
    v = data[:, 2]

    fig, ax = plt.subplots()
    line, = ax.plot([], [], lw=2)

    ax.set_xlim(np.min(t), np.max(t))
    ax.set_ylim(np.min(v), np.max(v))
    ax.set_xlabel("Time")
    ax.set_ylabel("Velocity")
    ax.set_title("Velocity vs Time")

    def update(frame):
        line.set_data(t[:frame], v[:frame])
        return line,

    ani = animation.FuncAnimation(
        fig, update, frames=len(t), interval=20, blit=True
    )

    ani.save("velocity_time.gif", writer="pillow")
    plt.close()
    
def plot_position_time():
    data = evolution_matrix[1:]
    t = data[:, 0]
    x = data[:, 1]

    fig, ax = plt.subplots()
    line, = ax.plot([], [], lw=2)

    ax.set_xlim(np.min(t), np.max(t))
    ax.set_ylim(np.min(x), np.max(x))
    ax.set_xlabel("Time")
    ax.set_ylabel("Position")
    ax.set_title("Position vs Time")

    def update(frame):
        line.set_data(t[:frame], x[:frame])
        return line,

    ani = animation.FuncAnimation(
        fig, update, frames=len(t), interval=20, blit=True
    )

    ani.save("position_time.gif", writer="pillow")
    plt.close()
    
plot_position_time()
plot_position_velocity()
plot_velocity_time()
