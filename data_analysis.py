import pandas as pd

# Data import
url = 'https://raw.githubusercontent.com/guilhermeonrails/data-jobs/refs/heads/main/salaries.csv'
df = pd.read_csv(url)

# Data shape
lines, colmns = df.shape

# Data print
if __name__ == '__main__':
    
    print(df.describe(include='object')) # Data description
    print(df.columns) # List of attributes
    
    # Data shape
    print(f'Number of instances: {lines}')
    print(f'Number of attributes: {colmns}')
    
    # Attributes count
    print(df['work_year'].value_counts())
    print(df['experience_level'].value_counts())
    print(df['employment_type'].value_counts())
