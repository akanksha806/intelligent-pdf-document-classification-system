import pandas as pd

def save_results(results):

    df = pd.DataFrame(results)

    df.to_csv(
        "output/classified_documents.csv",
        index=False
    )

    print("\nCSV file generated successfully!")