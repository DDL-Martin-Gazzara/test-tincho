import pandas as pd
import pyreadstat

df = pd.DataFrame({
    "ID": ["001", "002", "003"],
    "AGE": [34, 45, 29],
    "GENDER": ["Male", "Female", "Male"]
})

pyreadstat.write_sas7bdat(df, "demo.sas7bdat")