# Project 4 — Representing Qubit States & Measurement Basics

## Project overview
This beginner-level project uses one qubit to demonstrate:
1. The default basis state |0>.
2. The X gate changing |0> into |1>.
3. The Hadamard (H) gate creating an equal superposition.
4. How measurement probabilities come from squared amplitudes.
5. How measurement collapse affects a second measurement.
6. The difference between measuring again and applying H again before measuring.

## Requirements
- Python 3.10 or newer
- Qiskit
- Qiskit Aer
- NumPy
- Matplotlib

## Setup (Windows / VS Code)
1. Extract this ZIP file.
2. Open the extracted folder in VS Code.
3. Open Terminal → New Terminal.
4. Install the libraries:

   `python -m pip install qiskit qiskit-aer numpy matplotlib`

5. Run:

   `python qubit_measurement_project.py`

The program prints statevectors and probabilities, runs 2,000 simulator shots per measurement experiment, and saves plots and circuit text diagrams in the `results` folder.

## Main concepts
A single-qubit pure state is written as:

    |ψ> = α|0> + β|1>

The measurement probabilities are:

    P(0) = |α|²
    P(1) = |β|²

The probabilities add up to 1. For H|0>, the state is (|0> + |1>)/√2, so each outcome has probability 0.5.

## Expected observations
- |0> produces only 0.
- X|0> = |1> produces only 1.
- H|0> produces approximately equal numbers of 0 and 1 over many shots.
- Measuring twice without re-preparing the qubit gives matching recorded bits.
- Applying H again between measurements creates a new superposition, so the second result may differ.

Small variations in shot counts are normal for probabilistic measurements.

## Files
- `qubit_measurement_project.py` — complete runnable source code.
- `Project_Report.docx` — editable report.
- `Project_Presentation.pptx` — 12-section presentation.
- `results/` — generated plots and circuit text diagrams (created after running the code).

## Before submitting
- Replace Varshaa D, SRM Easwari Engineering College, and other placeholders.
- Run the code yourself and add your own screenshots of the terminal and generated results.
- Read the code and make sure you can explain every experiment.
- Acknowledge AI assistance according to your internship guidelines. Do not claim you independently wrote AI-generated material.
- Add the reference notebook and any other sources you used to your references slide/report.
