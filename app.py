# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 11:06:31 2026

@author: najwa
"""
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import os
from pathlib import Path

# =========================================================
# CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="WEC MotionLab",
    page_icon="🌊",
    layout="wide"
)

# =========================================================
# HEADER
# =========================================================

st.title("🌊 WEC MotionLab")
st.caption("Video-Based Hydrodynamic Experimental Analyser")

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.header("Experimental Inputs")

geometry = st.sidebar.selectbox(
    "Buoy Geometry",
    ["Cone", "Bulbous", "Axisymmetric", "Hydrofoil"]
)

wave_freq = st.sidebar.slider(
    "Wave Frequency (Hz)",
    0.40,
    2.00,
    0.80,
    0.01
)

wave_amp = st.sidebar.number_input(
    "Wave Amplitude (mm)",
    min_value=1.0,
    value=10.0
)

heave_amp = st.sidebar.number_input(
    "Measured Heave Amplitude (mm)",
    min_value=1.0,
    value=85.0
)

phase_deg = st.sidebar.slider(
    "Phase Lag (deg)",
    0,
    180,
    30
)

pto_damping = st.sidebar.number_input(
    "PTO Damping Coefficient (N·s/m)",
    min_value=0.1,
    value=12.0
)

st.sidebar.markdown("---")

st.sidebar.subheader("Sweep Parameters")

res_freq = st.sidebar.slider(
    "Resonance Frequency (Hz)",
    0.40,
    2.00,
    0.80,
    0.01
)

rao_peak = st.sidebar.slider(
    "Maximum RAO",
    1.0,
    20.0,
    8.5,
    0.1
)

bandwidth = st.sidebar.slider(
    "Bandwidth",
    0.05,
    1.00,
    0.15,
    0.01
)

# =========================================================
# HYDRODYNAMIC CALCULATIONS
# =========================================================

omega = 2 * np.pi * wave_freq

period = 1 / wave_freq

Z = heave_amp / 1000
A = wave_amp / 1000

rao = Z / A

peak_velocity = omega * Z

peak_acceleration = omega**2 * Z

mean_power = (
    0.5 *
    pto_damping *
    omega**2 *
    Z**2
)

# =========================================================
# TABS
# =========================================================

tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10 = st.tabs([
    "🌊 Hydrodynamic Analysis",
    "📈 Frequency Sweep",
    "🔬 Geometry Comparison",
    "📋 Test Matrix Manager",
    "🗄 Experimental Database",
    "🎥 Video Manager",
    "📊 Experimental Results",
    "🎯 Motion Tracking Lab",
    "⚙️ Motion Extraction",
    "📉 RAO & Resonance"
])

# =========================================================
# TAB 1
# =========================================================

with tab1:

    st.subheader(
        f"Calculated Results - {geometry}"
    )

    c1, c2, c3 = st.columns(3)
    c4, c5, c6 = st.columns(3)

    c1.metric(
        "RAO",
        f"{rao:.3f}"
    )

    c2.metric(
        "Wave Period",
        f"{period:.3f} s"
    )

    c3.metric(
        "Stroke",
        f"{heave_amp:.1f} mm"
    )

    c4.metric(
        "Peak Velocity",
        f"{peak_velocity:.3f} m/s"
    )

    c5.metric(
        "Peak Acceleration",
        f"{peak_acceleration:.3f} m/s²"
    )

    c6.metric(
        "Mean Power",
        f"{mean_power:.3f} W"
    )

    t = np.linspace(0, 20, 2000)

    phase_rad = np.deg2rad(phase_deg)

    wave_motion = (
        wave_amp *
        np.sin(omega * t)
    )

    heave_motion = (
        heave_amp *
        np.sin(
            omega*t +
            phase_rad
        )
    )

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=t,
            y=wave_motion,
            name="Incident Wave"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=t,
            y=heave_motion,
            name="Heave Response"
        )
    )

    fig.update_layout(
        title="Heave Displacement vs Time",
        template="plotly_dark",
        height=550
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =========================================================
# TAB 2
# =========================================================

with tab2:

    st.header("Frequency Sweep Analysis")

    freq_range = np.linspace(
        0.40,
        2.00,
        500
    )

    rao_curve = (
        rao_peak *
        np.exp(
            -((freq_range-res_freq)**2) /
            (2*bandwidth**2)
        )
    )

    omega_sweep = (
        2 * np.pi * freq_range
    )

    power_curve = (
        0.5 *
        pto_damping *
        omega_sweep**2 *
        (rao_curve * A)**2
    )

    idx = np.argmax(
        rao_curve
    )

    resonance_frequency = freq_range[idx]

    max_rao = rao_curve[idx]

    c1, c2 = st.columns(2)

    c1.metric(
        "Resonance Frequency",
        f"{resonance_frequency:.3f} Hz"
    )

    c2.metric(
        "Maximum RAO",
        f"{max_rao:.2f}"
    )

    fig_rao = go.Figure()

    fig_rao.add_trace(
        go.Scatter(
            x=freq_range,
            y=rao_curve,
            name="RAO"
        )
    )

    fig_rao.update_layout(
        title="RAO vs Frequency",
        template="plotly_dark",
        height=500
    )

    st.plotly_chart(
        fig_rao,
        use_container_width=True
    )

    fig_power = go.Figure()

    fig_power.add_trace(
        go.Scatter(
            x=freq_range,
            y=power_curve,
            name="Power"
        )
    )

    fig_power.update_layout(
        title="Power vs Frequency",
        template="plotly_dark",
        height=500
    )

    st.plotly_chart(
        fig_power,
        use_container_width=True
    )

# =========================================================
# TAB 3
# =========================================================

with tab3:

    st.header("Four Geometry Comparison")

    freq = np.linspace(
        0.40,
        2.00,
        500
    )

    cone = 4.0 * np.exp(
        -((freq-0.95)**2)/(2*0.20**2)
    )

    bulbous = 5.5 * np.exp(
        -((freq-0.90)**2)/(2*0.18**2)
    )

    axisymmetric = 6.5 * np.exp(
        -((freq-0.85)**2)/(2*0.15**2)
    )

    hydrofoil = 8.5 * np.exp(
        -((freq-0.80)**2)/(2*0.12**2)
    )

    fig_compare = go.Figure()

    fig_compare.add_trace(
        go.Scatter(
            x=freq,
            y=cone,
            name="Cone"
        )
    )

    fig_compare.add_trace(
        go.Scatter(
            x=freq,
            y=bulbous,
            name="Bulbous"
        )
    )

    fig_compare.add_trace(
        go.Scatter(
            x=freq,
            y=axisymmetric,
            name="Axisymmetric"
        )
    )

    fig_compare.add_trace(
        go.Scatter(
            x=freq,
            y=hydrofoil,
            name="Hydrofoil"
        )
    )

    fig_compare.update_layout(
        title="RAO Comparison of Four Geometries",
        template="plotly_dark",
        height=650
    )

    st.plotly_chart(
        fig_compare,
        use_container_width=True
    )

    summary = pd.DataFrame({
        "Geometry":
        ["Cone","Bulbous","Axisymmetric","Hydrofoil"],
        "Peak RAO":
        [
            cone.max(),
            bulbous.max(),
            axisymmetric.max(),
            hydrofoil.max()
        ]
    })

    st.dataframe(
        summary,
        use_container_width=True
    )

# =========================================================
# TAB 4
# =========================================================

with tab4:

    st.header("Experimental Test Matrix")

    f1 = np.arange(
        0.40,
        0.71,
        0.10
    )

    f2 = np.arange(
        0.725,
        0.901,
        0.025
    )

    f3 = np.arange(
        0.925,
        1.101,
        0.025
    )

    f4 = np.arange(
        1.10,
        2.01,
        0.10
    )

    frequencies = np.concatenate(
        [f1, f2, f3, f4]
    )

    frequencies = np.round(
        frequencies,
        3
    )

    geometries = [
        "Cone",
        "Bulbous",
        "Axisymmetric",
        "Hydrofoil"
    ]

    rows = []

    counter = 1

    for geom in geometries:

        for freq in frequencies:

            rows.append([
                f"T{counter:03d}",
                geom,
                freq,
                "Pending"
            ])

            counter += 1

    matrix_df = pd.DataFrame(
        rows,
        columns=[
            "Test ID",
            "Geometry",
            "Frequency (Hz)",
            "Status"
        ]
    )

    c1, c2 = st.columns(2)

    c1.metric(
        "Total Frequency Points",
        len(frequencies)
    )

    c2.metric(
        "Total Test Conditions",
        len(matrix_df)
    )

    st.dataframe(
        matrix_df,
        use_container_width=True,
        height=600
    )

    csv = matrix_df.to_csv(
        index=False
    )

    st.download_button(
        "📥 Export Test Matrix",
        csv,
        "WEC_Test_Matrix.csv",
        "text/csv"
    )

# =========================================================
# TAB 5
# =========================================================

with tab5:

    st.header("Experimental Database")

    DATABASE_FILE = "experiments.csv"

    if os.path.exists(DATABASE_FILE):

        database_df = pd.read_csv(
            DATABASE_FILE
        )

    else:

        database_df = pd.DataFrame(
            columns=[
                "Test ID",
                "Geometry",
                "Frequency (Hz)",
                "Wave Amplitude (mm)",
                "Heave Amplitude (mm)",
                "RAO",
                "Power (W)",
                "Video File",
                "Notes"
            ]
        )

    # ======================================
    # INPUT FORM
    # ======================================

    st.subheader(
        "Add Experimental Result"
    )

    with st.form("experiment_form"):

        test_id = st.text_input(
            "Test ID"
        )

        exp_geometry = st.selectbox(
            "Geometry",
            [
                "Cone",
                "Bulbous",
                "Axisymmetric",
                "Hydrofoil"
            ]
        )

        exp_frequency = st.number_input(
            "Frequency (Hz)",
            value=0.80
        )

        exp_wave = st.number_input(
            "Wave Amplitude (mm)",
            value=10.0
        )

        exp_heave = st.number_input(
            "Heave Amplitude (mm)",
            value=85.0
        )

        exp_rao = st.number_input(
            "RAO",
            value=8.5
        )

        exp_power = st.number_input(
            "Power (W)",
            value=0.0
        )

        exp_video = st.text_input(
            "Video Filename"
        )

        exp_notes = st.text_area(
            "Notes"
        )

        submitted = st.form_submit_button(
            "Save Experiment"
        )

    # ======================================
    # SAVE
    # ======================================

    if submitted:

        new_row = pd.DataFrame(
            [{
                "Test ID": test_id,
                "Geometry": exp_geometry,
                "Frequency (Hz)": exp_frequency,
                "Wave Amplitude (mm)": exp_wave,
                "Heave Amplitude (mm)": exp_heave,
                "RAO": exp_rao,
                "Power (W)": exp_power,
                "Video File": exp_video,
                "Notes": exp_notes
            }]
        )

        database_df = pd.concat(
            [
                database_df,
                new_row
            ],
            ignore_index=True
        )

        database_df.to_csv(
            DATABASE_FILE,
            index=False
        )

        st.success(
            "Experiment saved successfully."
        )

    # ======================================
    # DATABASE OVERVIEW
    # ======================================

    st.subheader(
        "Stored Experiments"
    )

    st.dataframe(
        database_df,
        use_container_width=True,
        height=450
    )

    # ======================================
    # METRICS
    # ======================================

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Experiments Stored",
        len(database_df)
    )

    c2.metric(
        "Unique Geometries",
        database_df["Geometry"].nunique()
        if len(database_df) > 0
        else 0
    )

    c3.metric(
        "Frequency Points",
        database_df["Frequency (Hz)"].nunique()
        if len(database_df) > 0
        else 0
    )

    # ======================================
    # EXPORT
    # ======================================

    csv_database = (
        database_df
        .to_csv(index=False)
    )

    st.download_button(
        "📥 Export Database",
        csv_database,
        "experiments_database.csv",
        "text/csv"
    )
    
# =========================================================
# TAB 6 - VIDEO MANAGER
# =========================================================

with tab6:

    st.header("🎥 Video Manager")

    VIDEO_DIR = "videos"

    os.makedirs(
        VIDEO_DIR,
        exist_ok=True
    )

    st.subheader(
        "Upload Experimental Video"
    )

    uploaded_video = st.file_uploader(
        "Select MP4/MOV file",
        type=["mp4", "mov", "avi"]
    )

    if uploaded_video is not None:

        save_path = os.path.join(
            VIDEO_DIR,
            uploaded_video.name
        )

        with open(
            save_path,
            "wb"
        ) as f:

            f.write(
                uploaded_video.getbuffer()
            )

        st.success(
            f"Saved: {uploaded_video.name}"
        )

        st.video(
            save_path
        )

    st.markdown("---")

    st.subheader(
        "Available Videos"
    )

    video_files = []

    for ext in ["*.mp4", "*.mov", "*.avi"]:

        video_files.extend(
            list(
                Path(VIDEO_DIR).glob(ext)
            )
        )

    if len(video_files) > 0:

        video_table = pd.DataFrame({

            "File Name":
            [v.name for v in video_files],

            "Path":
            [str(v) for v in video_files]
        })

        st.dataframe(
            video_table,
            use_container_width=True
        )

    else:

        st.info(
            "No video uploaded yet."
        )
        
# =========================================================
# TAB 7 - EXPERIMENTAL RESULTS
# =========================================================

with tab7:

    st.header("📊 Experimental Results Dashboard")

    DATABASE_FILE = "experiments.csv"

    if not os.path.exists(DATABASE_FILE):

        st.warning(
            "No experimental database found."
        )

    else:

        results_df = pd.read_csv(
            DATABASE_FILE
        )

        if len(results_df) == 0:

            st.warning(
                "Database is empty."
            )

        else:

            # ===================================
            # METRICS
            # ===================================

            c1, c2, c3, c4 = st.columns(4)

            c1.metric(
                "Experiments",
                len(results_df)
            )

            c2.metric(
                "Geometries",
                results_df["Geometry"].nunique()
            )

            c3.metric(
                "Max RAO",
                round(
                    pd.to_numeric(
                        results_df["RAO"],
                        errors="coerce"
                    ).max(),
                    3
                )
            )

            c4.metric(
                "Max Power (W)",
                round(
                    pd.to_numeric(
                        results_df["Power (W)"],
                        errors="coerce"
                    ).max(),
                    3
                )
            )

            # ===================================
            # CLEAN DATA
            # ===================================

            df = results_df.copy()

            df["Frequency (Hz)"] = pd.to_numeric(
                df["Frequency (Hz)"],
                errors="coerce"
            )

            df["RAO"] = pd.to_numeric(
                df["RAO"],
                errors="coerce"
            )

            df["Power (W)"] = pd.to_numeric(
                df["Power (W)"],
                errors="coerce"
            )

            df = df.dropna()

            # ===================================
            # RAO GRAPH
            # ===================================

            st.subheader(
                "RAO vs Frequency"
            )

            fig_rao = go.Figure()

            for geom in df["Geometry"].unique():

                subset = df[
                    df["Geometry"] == geom
                ]

                fig_rao.add_trace(
                    go.Scatter(
                        x=subset["Frequency (Hz)"],
                        y=subset["RAO"],
                        mode="lines+markers",
                        name=geom
                    )
                )

            fig_rao.update_layout(
                template="plotly_dark",
                height=600,
                xaxis_title="Frequency (Hz)",
                yaxis_title="RAO"
            )

            st.plotly_chart(
                fig_rao,
                use_container_width=True
            )

            # ===================================
            # POWER GRAPH
            # ===================================

            st.subheader(
                "Power vs Frequency"
            )

            fig_power = go.Figure()

            for geom in df["Geometry"].unique():

                subset = df[
                    df["Geometry"] == geom
                ]

                fig_power.add_trace(
                    go.Scatter(
                        x=subset["Frequency (Hz)"],
                        y=subset["Power (W)"],
                        mode="lines+markers",
                        name=geom
                    )
                )

            fig_power.update_layout(
                template="plotly_dark",
                height=600,
                xaxis_title="Frequency (Hz)",
                yaxis_title="Power (W)"
            )

            st.plotly_chart(
                fig_power,
                use_container_width=True
            )

            # ===================================
            # BEST GEOMETRY
            # ===================================

            st.subheader(
                "Best Performing Geometry"
            )

            geometry_summary = (
                df
                .groupby("Geometry")
                .agg({
                    "RAO":"max",
                    "Power (W)":"max"
                })
                .reset_index()
            )

            st.dataframe(
                geometry_summary,
                use_container_width=True
            )

            best_geometry = (
                geometry_summary
                .sort_values(
                    "RAO",
                    ascending=False
                )
                .iloc[0]
            )

            st.success(
                f"Highest RAO Geometry: "
                f"{best_geometry['Geometry']} "
                f"(RAO = {best_geometry['RAO']:.2f})"
            )

            # ===================================
            # RESONANCE DETECTION
            # ===================================

            resonance_rows = []

            for geom in df["Geometry"].unique():

                subset = df[
                    df["Geometry"] == geom
                ]

                row = subset.loc[
                    subset["RAO"].idxmax()
                ]

                resonance_rows.append({

                    "Geometry":
                    geom,

                    "Resonance Frequency (Hz)":
                    row["Frequency (Hz)"],

                    "Peak RAO":
                    row["RAO"]
                })

            resonance_table = pd.DataFrame(
                resonance_rows
            )

            st.subheader(
                "Detected Resonance Frequencies"
            )

            st.dataframe(
                resonance_table,
                use_container_width=True
            )

            # ===================================
            # EXPORT
            # ===================================

            csv_export = (
                resonance_table
                .to_csv(
                    index=False
                )
            )

            st.download_button(
                "📥 Export Resonance Analysis",
                csv_export,
                "Resonance_Summary.csv",
                "text/csv"
            )

# =========================================================
# TAB 8 - MOTION TRACKING LAB
# =========================================================

with tab8:

    st.header("🎯 Motion Tracking Laboratory")

    st.info(
        "Computer vision preparation module. "
        "Used to configure tracking before processing videos."
    )

    # =====================================================
    # TRACKING METHOD
    # =====================================================

    st.subheader(
        "Tracking Method Selection"
    )

    tracking_method = st.radio(
        "Select Tracking Method",
        [
            "Color Tracking",
            "Template Matching",
            "CSRT Tracker",
            "Optical Flow"
        ]
    )

    st.success(
        f"Selected: {tracking_method}"
    )

    # =====================================================
    # CALIBRATION
    # =====================================================

    st.subheader(
        "Pixel-to-mm Calibration"
    )

    pixel_distance = st.number_input(
        "Measured Pixels",
        value=350.0
    )

    physical_distance = st.number_input(
        "Physical Length (mm)",
        value=100.0
    )

    scale_factor = (
        physical_distance /
        pixel_distance
    )

    st.metric(
        "Scale Factor",
        f"{scale_factor:.4f} mm/pixel"
    )

    # =====================================================
    # CAMERA SETTINGS
    # =====================================================

    st.subheader(
        "Experimental Camera Setup"
    )

    fps = st.number_input(
        "Camera FPS",
        value=60
    )

    resolution = st.selectbox(
        "Resolution",
        [
            "1280x720",
            "1920x1080",
            "3840x2160"
        ]
    )

    duration = st.number_input(
        "Recording Duration (s)",
        value=60
    )

    # =====================================================
    # READINESS CHECK
    # =====================================================

    st.subheader(
        "Tracking Readiness Assessment"
    )

    score = 0

    if fps >= 60:
        score += 1

    if duration >= 60:
        score += 1

    if scale_factor > 0:
        score += 1

    if resolution == "3840x2160":
        score += 1

    readiness = (
        score / 4
    ) * 100

    st.metric(
        "Readiness Score",
        f"{readiness:.0f}%"
    )

    if readiness >= 75:

        st.success(
            "Suitable for displacement tracking."
        )

    elif readiness >= 50:

        st.warning(
            "Tracking is possible but could be improved."
        )

    else:

        st.error(
            "Experimental setup requires improvement."
        )

    # =====================================================
    # FUTURE MODULES
    # =====================================================

    st.subheader(
        "Upcoming Motion Extraction Modules"
    )

    future_modules = pd.DataFrame({

        "Module":[
            "Automatic Marker Detection",
            "Frame-by-Frame Tracking",
            "Video Stabilization",
            "Displacement Extraction",
            "Velocity Analysis",
            "Acceleration Analysis",
            "Steady-State Detection",
            "RAO Generation"
        ],

        "Status":[
            "Planned",
            "Planned",
            "Planned",
            "Planned",
            "Planned",
            "Planned",
            "Planned",
            "Planned"
        ]
    })

    st.dataframe(
        future_modules,
        use_container_width=True
    )
    
# =========================================================
# TAB 9 - MOTION EXTRACTION ENGINE
# =========================================================

with tab9:

    st.header("⚙️ Motion Extraction Engine")

    st.info(
        "Prototype framework for future video tracking."
    )

    uploaded_motion_file = st.file_uploader(
        "Upload Extracted Motion CSV",
        type=["csv"],
        key="motion_csv"
    )

    tracking_method = st.selectbox(
        "Tracking Method",
        [
            "Color Tracking",
            "Template Matching",
            "CSRT Tracker",
            "Optical Flow"
        ]
    )

    st.write(
        f"Selected Method: {tracking_method}"
    )

    if uploaded_motion_file:

        motion_df = pd.read_csv(
            uploaded_motion_file
        )

        st.subheader(
            "Motion Data Preview"
        )

        st.dataframe(
            motion_df.head()
        )

        if (
            "Time_s" in motion_df.columns
            and
            "Displacement_mm" in motion_df.columns
        ):

            fig = go.Figure()

            fig.add_trace(
                go.Scatter(
                    x=motion_df["Time_s"],
                    y=motion_df["Displacement_mm"],
                    name="Displacement"
                )
            )

            fig.update_layout(
                title="Displacement Signal",
                xaxis_title="Time (s)",
                yaxis_title="Displacement (mm)",
                template="plotly_dark"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.success(
                "Motion signal loaded successfully."
            )

        else:

            st.error(
                "CSV requires columns: Time_s and Displacement_mm"
            )

    else:

        st.warning(
            "Waiting for motion extraction CSV."
        )
        
# =========================================================
# TAB 10 - RAO & RESONANCE ANALYSIS
# =========================================================

with tab10:

    st.header(
        "📉 RAO & Resonance Analysis"
    )

    uploaded_rao_file = st.file_uploader(
        "Upload Motion CSV",
        type=["csv"],
        key="rao_csv"
    )

    wave_amplitude_mm = st.number_input(
        "Wave Amplitude (mm)",
        value=10.0
    )

    pto_damping_analysis = st.number_input(
        "PTO Damping (N·s/m)",
        value=12.0
    )

    if uploaded_rao_file:

        motion_df = pd.read_csv(
            uploaded_rao_file
        )

        if (
            "Time_s" in motion_df.columns
            and
            "Displacement_mm" in motion_df.columns
        ):

            t = motion_df[
                "Time_s"
            ].values

            z_mm = motion_df[
                "Displacement_mm"
            ].values

            z_m = z_mm / 1000

            amplitude_mm = (
                np.max(z_mm)
                -
                np.min(z_mm)
            ) / 2

            dt = np.mean(
                np.diff(t)
            )

            fft_vals = np.fft.rfft(
                z_mm
            )

            fft_freq = np.fft.rfftfreq(
                len(z_mm),
                dt
            )

            fft_mag = np.abs(
                fft_vals
            )

            dominant_idx = np.argmax(
                fft_mag[1:]
            ) + 1

            dominant_frequency = (
                fft_freq[
                    dominant_idx
                ]
            )

            period = (
                1 /
                dominant_frequency
            )

            omega = (
                2 *
                np.pi *
                dominant_frequency
            )

            velocity = (
                np.gradient(
                    z_m,
                    dt
                )
            )

            acceleration = (
                np.gradient(
                    velocity,
                    dt
                )
            )

            peak_velocity = np.max(
                np.abs(velocity)
            )

            peak_acceleration = np.max(
                np.abs(acceleration)
            )

            rao = (
                amplitude_mm
                /
                wave_amplitude_mm
            )

            mean_power = (
                0.5 *
                pto_damping_analysis *
                omega**2 *
                (
                    amplitude_mm
                    /
                    1000
                )**2
            )

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Amplitude",
                f"{amplitude_mm:.2f} mm"
            )

            c2.metric(
                "Frequency",
                f"{dominant_frequency:.3f} Hz"
            )

            c3.metric(
                "Period",
                f"{period:.3f} s"
            )

            c4, c5, c6 = st.columns(3)

            c4.metric(
                "Peak Velocity",
                f"{peak_velocity:.3f} m/s"
            )

            c5.metric(
                "Peak Acceleration",
                f"{peak_acceleration:.3f} m/s²"
            )

            c6.metric(
                "RAO",
                f"{rao:.3f}"
            )

            st.metric(
                "Estimated Mean Power",
                f"{mean_power:.4f} W"
            )

            fig_fft = go.Figure()

            fig_fft.add_trace(
                go.Scatter(
                    x=fft_freq,
                    y=fft_mag,
                    name="FFT"
                )
            )

            fig_fft.update_layout(
                title="Frequency Spectrum",
                xaxis_title="Frequency (Hz)",
                yaxis_title="Magnitude",
                template="plotly_dark"
            )

            st.plotly_chart(
                fig_fft,
                use_container_width=True
            )

        else:

            st.error(
                "Required columns: Time_s and Displacement_mm"
            )

    else:

        st.info(
            "Upload motion extraction CSV to begin analysis."
        )