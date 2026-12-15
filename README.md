# 🌊 WEC-MotionLab-Hydrodynamic-Analyser
Video-Based Hydrodynamic Experimental Analyzer for Wave Energy Converter (WEC) Research

WEC MotionLab is a Streamlit-based research software platform developed for hydrodynamic analysis, experimental planning, experimental data management, and future video-based motion extraction of Wave Energy Converters (WECs).

The platform is specifically designed for laboratory-scale wave tank experiments involving conventional buoys and hydrofoil-assisted wave energy converters.

---

# Overview

WEC MotionLab integrates experimental planning, hydrodynamic analysis, data management, computer vision preparation, motion extraction, and resonance analysis into a single environment.

The software aims to provide a complete workflow from experimental setup to hydrodynamic performance assessment.

---

# Current Software Architecture

Experimental Planning
↓
Test Matrix Manager
↓
Experimental Database
↓
Video Management
↓
Motion Tracking Preparation
↓
Motion Extraction
↓
Hydrodynamic Analysis
↓
RAO Analysis
↓
Resonance Identification

---

# Software Modules

| Tab | Module |
|------|----------|
| Tab 1 | Hydrodynamic Analysis |
| Tab 2 | Frequency Sweep Analysis |
| Tab 3 | Geometry Comparison |
| Tab 4 | Test Matrix Manager |
| Tab 5 | Experimental Database |
| Tab 6 | Video Manager |
| Tab 7 | Experimental Results Dashboard |
| Tab 8 | Motion Tracking Laboratory |
| Tab 9 | Motion Extraction Engine |
| Tab 10 | RAO & Resonance Analysis |

---

# Tab 1 – Hydrodynamic Analysis

Perform single-condition hydrodynamic calculations.

## Inputs

- Buoy Geometry
- Wave Frequency
- Wave Amplitude
- Heave Amplitude
- Phase Lag
- PTO Damping Coefficient

## Outputs

- Response Amplitude Operator (RAO)
- Wave Period
- Stroke
- Peak Velocity
- Peak Acceleration
- Mean Power
- Heave Displacement Time History

---

# Tab 2 – Frequency Sweep Analysis

Evaluate system response across a frequency range.

## Outputs

- RAO vs Frequency
- Power vs Frequency
- Resonance Frequency
- Maximum RAO

## Purpose

Identify:

- Resonance region
- Optimum operating frequency
- Frequency bandwidth

---

# Tab 3 – Geometry Comparison

Compare hydrodynamic performance of:

- Cone
- Bulbous
- Axisymmetric
- Hydrofoil

## Outputs

- Comparative RAO curves
- Peak RAO
- Relative geometry performance

## Note

Current implementation uses illustrative hydrodynamic response models. Future versions will support experimental and CFD datasets.

---

# Tab 4 – Test Matrix Manager

Generate complete experimental campaigns automatically.

## Frequency Schedule

### Pre-Resonance Region

0.40 Hz – 0.70 Hz

Increment:

0.10 Hz

### Hydrofoil Resonance Region

0.70 Hz – 0.90 Hz

Increment:

0.025 Hz

### Conventional Resonance Region

0.90 Hz – 1.10 Hz

Increment:

0.025 Hz

### Post-Resonance Region

1.10 Hz – 2.00 Hz

Increment:

0.10 Hz

## Outputs

- Test ID
- Geometry
- Frequency
- Experimental Status

---

# Tab 5 – Experimental Database

Store all experimental measurements.

## Stored Fields

- Test ID
- Geometry
- Frequency
- Wave Amplitude
- Heave Amplitude
- RAO
- Power
- Video Filename
- Experimental Notes

## Output

experiments.csv

---

# Tab 6 – Video Manager

Manage experimental recordings.

## Features

- Upload video files
- Preview videos
- Organize recordings
- Store metadata

## Supported Formats

- MP4
- MOV
- AVI

---

# Tab 7 – Experimental Results Dashboard

Visualize and compare experimental datasets.

## Outputs

### RAO Comparison

RAO vs Frequency

### Power Comparison

Power vs Frequency

### Geometry Ranking

Best-performing geometry identification

### Resonance Detection

Automatic resonance estimation from experimental data

---

# Tab 8 – Motion Tracking Laboratory

Computer vision preparation environment.

## Features

### Tracking Methods

- Color Tracking
- Template Matching
- CSRT Tracking
- Optical Flow

### Calibration

Pixel-to-Millimetre Conversion

### Readiness Assessment

Evaluate:

- Camera FPS
- Resolution
- Calibration Quality
- Recording Duration

## Purpose

Prepare videos for future automated tracking.

---

# Tab 9 – Motion Extraction Engine

Motion signal processing module.

## Input

Extracted Motion CSV

Required Columns:

Time_s

Displacement_mm

## Outputs

- Motion Signal Visualization
- Displacement vs Time
- Motion Data Validation
- CSV Preview

## Purpose

Acts as the bridge between computer vision tracking and hydrodynamic analysis.

Future versions will directly receive data from OpenCV-based video tracking.

---

# Tab 10 – RAO & Resonance Analysis

Hydrodynamic performance extraction from motion measurements.

## Inputs

- Motion CSV
- Wave Amplitude
- PTO Damping

## Outputs

### Motion Characteristics

- Heave Amplitude
- Dominant Frequency
- Wave Period

### Dynamic Response

- Peak Velocity
- Peak Acceleration

### Hydrodynamic Performance

- RAO
- Estimated Mean Power

### Frequency Analysis

- FFT Spectrum
- Dominant Frequency Detection

## Purpose

Transform measured motion signals into hydrodynamic performance indicators.

---

# Current Development Status

## Implemented

✅ Hydrodynamic Analysis

✅ Frequency Sweep Analysis

✅ Geometry Comparison

✅ Test Matrix Manager

✅ Experimental Database

✅ Video Manager

✅ Experimental Results Dashboard

✅ Motion Tracking Laboratory

✅ Motion Extraction Engine

✅ RAO & Resonance Analysis

---

# Future Development

## Computer Vision

- Automatic Marker Detection
- Marker Tracking
- Video Stabilization
- Reference Marker Compensation

## Hydrodynamic Analysis

- Steady-State Detection
- Half-Power Bandwidth Analysis
- Q-Factor Calculation
- Capture Width Ratio Analysis

## Validation

- Capytaine Integration
- ANSYS Fluent Integration
- CFD Comparison Dashboard

## Reporting

- PDF Report Generator
- DOCX Report Generator
- Automatic Figure Export

---

# Technologies Used

- Streamlit
- NumPy
- Pandas
- Plotly
- SciPy
- OpenCV (planned)

---

# Installation

Install dependencies:

pip install streamlit numpy pandas plotly scipy

Run the application:

streamlit run app.py

---

# Developer

Najwa Zaqirah

Universiti Pertahanan Nasional Malaysia (UPNM)

---

# Project

WEC MotionLab

Video-Based Hydrodynamic Experimental Analyser

Prototype Research Platform v1.0
