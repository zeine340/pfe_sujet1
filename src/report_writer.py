import pandas as pd


class ReportWriter:

    def __init__(self):

        self.rows = []

    def add(
        self,
        codec,
        size,
        ratio
    ):

        self.rows.append({

            "Compression": codec,

            "Size(Bytes)": size,

            "Compression Ratio": round(ratio, 2)

        })

    def save(self, filename):

        df = pd.DataFrame(self.rows)

        df.to_csv(filename, index=False)

        print(df)