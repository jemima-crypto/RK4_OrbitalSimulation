# RK4_OrbitalSimulation
Orbital trajectory simulation built with 4th-order Runge-Kutta (RK4) numerical integration, tracking kinetic energy conservation and system accuracy 
RK4_OrbitalSimulation

# What It Is About
RK4_OrbitalSimulation is an interactive Python physics simulation that models 2D gravitational orbital mechanics around Earth using the 4th-order Runge-Kutta (RK4) numerical integration method. You enter a custom launch velocity through a tkinter interface, and the simulation plots the satellite's trajectory while tracking kinetic and gravitational potential energy at every step to check how accurate the model stays over time.

# Why I Built It
When we covered the gravitation topic in A-Level Physics, I found it really hard to picture what was actually happening in space from static textbook diagrams and equations alone. Building this simulation gave me and other students in my class a way to visualise how different launch velocities change an orbit's shape—and helped me see in real time how kinetic energy speeds up and slows down as a satellite moves closer to and further from Earth.

# Key Features
• Interactive Launch GUI: Built with tkinter so you can test different initial launch velocities (m/s).
• Defensive Input Validation: Blocks non-numeric text and invalid speeds with clear error popups.
• RK4 Numerical Engine: Solves coupled 2D equations of motion using a 4-element state vector ([x, y, vx, vy]).
• Energy Conservation Diagnostics: Tracks kinetic and total mechanical energy across simulation steps to check solver stability.

# Simulation Results & Testing
1. Input Validation & Defensive Programming
2. Simulation Launch Interface 
3. Elliptical Trajectory & Energy Drift Evaluation
4. RK4 vs Euler Stability 

# Tech Stack
• Language: Python 3
• Libraries: numpy, matplotlib, tkinter
