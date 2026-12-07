# Project workflow

1. Create and activate a Python virtual environment.
2. Install dependencies using `pip install -r requirements.txt`.
3. Generate the synthetic telemetry dataset with `python src/generate_synthetic_data.py`.
4. Run notebooks 01 through 05 in numerical order from the repository root.
5. Record only measured results and explain the synthetic-data limitation.
6. Never commit confidential customer or production telemetry.
