import pandas as pd
import numpy as np

def generate_data():

    np.random.seed(42)

    n=50000

    wards=[f"Ward_{i}" for i in range(1,151)]

    complaint_types=[
        "Low Pressure",
        "No Water Supply",
        "Pipeline Leakage",
        "Water Contamination",
        "Sewer Water Mixing",
        "Tanker Delay",
        "Illegal Connection",
        "Billing Service Issue"
    ]

    data=pd.DataFrame({
        "Complaint_ID":[f"WG_{i}" for i in range(n)],
        "Ward":np.random.choice(wards,n),
        "Latitude":np.random.uniform(28.30,29.05,n),
        "Longitude":np.random.uniform(76.70,77.35,n),
        "Complaint_Type":np.random.choice(complaint_types,n)
    })

    return data