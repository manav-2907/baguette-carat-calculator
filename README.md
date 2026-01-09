# Baguette Diamond Carat Calculator

A Python-based engineering tool to estimate the carat weight of baguette diamonds from their physical dimensions.

## Problem
Jewelry manufacturers have carat values only for a limited set of baguette sizes.  
For custom sizes, manual estimation is slow and inaccurate.

## Solution
This tool reads real size–carat data from Excel and uses scientific interpolation to predict the carat for any Length × Width combination.

## How it Works
1. Reads size–weight data from Excel  
2. Splits "Length x Width" into numeric values  
3. Applies 2D interpolation using SciPy  
4. Returns precise carat value  
5. Displays result in a GUI

## Tech Stack
Python, Pandas, NumPy, SciPy, Tkinter, Excel

## Use Cases
- Jewelry pricing
- CAD validation
- Stone planning

## Dataset

The size-to-carat table used in this project is compiled from publicly available diamond size charts (e.g., baguette size vs mm to carat tables).

This Excel sheet serves as the reference dataset for interpolation.
