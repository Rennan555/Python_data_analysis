import pandas as pd
import numpy as np

# Data import
url = 'https://raw.githubusercontent.com/guilhermeonrails/data-jobs/refs/heads/main/salaries.csv'
df = pd.read_csv(url)

# Transforming work_year into int
df['work_year'] = df.assign(work_year=df['work_year'].astype('int16'))

# Creating new dataframe
df_salaries = pd.DataFrame({
    'name': ['Guilherme', 'Ana', 'Paulo'],
    'salary': [1000, np.nan, np.nan]
})
df_salaries['mean_salairy'] = df_salaries['salary'].fillna(df_salaries['salary'].mean())

# Data print
if __name__ == '__main__':
    
    print(df_salaries)
