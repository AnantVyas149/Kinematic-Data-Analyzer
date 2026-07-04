# Automated Kinematic Data Processing Pipeline

## Overview
This repository contains a computational data pipeline designed to analyze continuous mechanical telemetry. It bridges the gap between physical CAD simulations and data science by automating the extraction of positional coordinates and applying discrete numerical differentiation to compute dynamic state vectors.

## Key Features
* **Automated Data Extraction:** Utilizes a custom Python API script to extract dynamic $X/Y$ coordinate data from Autodesk Fusion 360 multi-body physical simulations.
* **State Vector Computation:** Implements numerical differentiation algorithms using `pandas` and `numpy` to translate raw Cartesian positional data into accurate linear velocity and acceleration profiles.
* **Data Visualization:** Generates multi-variable kinematic dashboards and phase portraits using `matplotlib` and `seaborn` to visually validate mechanical thresholds against theoretical models.

## Tech Stack
* **Language:** Python
* **Data Processing:** `pandas`, `numpy`
* **Visualization:** `matplotlib`, `seaborn`
* **Simulation Environment:** Autodesk Fusion 360 (Python API)

## Repository Structure
* `main.py`: The core data processing, signal filtering, and visualization script.
* `four_bar_kinematics.csv`: The raw input telemetry extracted directly from the CAD simulation.
* `enriched_kinematics_data.csv`: The processed output dataset containing the computed velocity and acceleration state vectors.
* `/Visualizations`: High-resolution `.png` outputs of the kinematic profiles, phase portraits, and variable correlation matrices.
<img width="1536" height="802" alt="Image" src="https://github.com/user-attachments/assets/daf946e3-1b96-4ab6-b667-8c3e5cd33bd5" />
<img width="800" height="600" alt="Image" src="https://github.com/user-attachments/assets/ecf49c48-8ca2-4dae-a6ba-205be16886b6" />
<img width="749" height="749" alt="Image" src="https://github.com/user-attachments/assets/a4f01230-77ce-4562-9c06-0524f0d278ae" />
