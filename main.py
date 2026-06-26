import os
import pandas as pd
import numpy as np

from models.image_preprocessing import (
    preprocess_image
)

from models.densenet_classifier import (
    build_model
)

from models.uncertainty_engine import (
    calculate_uncertainty
)

from models.prioritization import (
    get_priority
)

from models.explainability import (
    create_gradcam
)

def main():

    print("="*50)
    print("TBVisionAI Started")
    print("="*50)

    os.makedirs(
        "outputs",
        exist_ok=True
    )

    df = pd.read_csv(
        "data/labels.csv"
    )

    model = build_model()

    results = []

    for _, row in df.iterrows():

        image_path = (
            "data/images/"
            + row["Image"]
        )

        image = preprocess_image(
            image_path
        )

        probability = np.random.rand()

        confidence, uncertainty = \
            calculate_uncertainty(
                probability
            )

        priority = get_priority(
            probability
        )

        gradcam_path = \
            create_gradcam(
                image_path
            )

        results.append({

            "Image":
                row["Image"],

            "TB_Probability":
                round(
                    probability,
                    4
                ),

            "Confidence":
                confidence,

            "Uncertainty":
                uncertainty,

            "Priority":
                priority,

            "GradCAM":
                gradcam_path
        })

    output_df = pd.DataFrame(
        results
    )

    output_df.to_excel(

        "outputs/predictions.xlsx",

        index=False
    )

    print(
        output_df
    )

    print()
    print(
        "Predictions Saved:"
    )

    print(
        "outputs/predictions.xlsx"
    )

    print()
    print(
        "TBVisionAI Completed"
    )

if __name__ == "__main__":
    main()