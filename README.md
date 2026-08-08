Clinical & Patient Management System

A Python-based CLI application designed to manage hospital workflows, administrative services, patient registration, resource allocation, and billing operations.
Features & System Overview

The application features a role-based navigation flow supporting two primary access modes: Admin Mode and User/Patient Mode.


Division of Labor & Team Responsibilities

    Xian (Main Menu & Control Flow)

        Title printing and screen header rendering.

        Session tracking via position variable initialization.

        Main application execution loop (while loop).

        Access mode routing (Admin Mode vs. User/Patient Mode).

        Displaying primary PMS options (PRA, CRMA, CBPA).

    Aira (Patient Sub-module Logic)

        Variable initialization for PRA and CRMA state management.

        Handling Patient Registration Application (PRA) choices:

            Client Registration

            Visit Registration

        Handling Client-Resource Management Application (CRMA) choices:

            Appointments and Scheduling

            Resource Allocation

            Patient Tracking

    Prince (Backend & Data Integration)

        JSON file I/O operations for persistent data storage.

        Data structures implementation (lists and dictionaries).

        Core functional backend implementation (def blocks).

        System integration and full program execution.

Data Persistence

The system imports and reads from a structured JSON file to store, update, and retrieve patient records, scheduled appointments, and resource allocations dynamically.
Usage

    Ensure Python 3.14 is installed on your system.

    Place main.py and the target .json data file in the same directory.

    Run the application via terminal:
    python main.py
