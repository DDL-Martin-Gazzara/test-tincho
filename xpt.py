import pandas as pd
import pyreadstat
import numpy as np
import datetime

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Carol"],
    "Age": [30, 25, 28],
    "Email": [
        "alice@example.com",
        "bob@example.com",
        "carol@example.com",
    ],
    "Member": [True, False, True],  # boolean
    "Score": [88.5, np.nan, 92.0],   # float with NaN
    "Birthday": [
        datetime.date(1990, 5, 1),
        datetime.date(1985, 11, 23),
        datetime.date(1992, 7, 15),
    ]
})

pyreadstat.write_xport(df, "people.xpt")