from sklearn.datasets import load_iris
import pandas as pd

# Load Iris dataset
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['species'] = iris.target

# Save as CSV
df.to_csv('iris.csv', index=False)
print("iris.csv created successfully!")
from sklearn.datasets import load_iris
import pandas as pd

# Load Iris dataset
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['species'] = iris.target

# Save as CSV
df.to_csv('iris.csv', index=False)
print("iris.csv created successfully!")
