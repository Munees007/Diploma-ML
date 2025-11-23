import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from statistics import NormalDist
# ---------------------------------------------------------
# SAMPLE DATA
# ---------------------------------------------------------
data = {
    'Year': [2018, 2019, 2020, 2021, 2022],
    'Sales': [100, 120, 90, 150, 200],
    'Profit': [20, 25, 15, 30, 45],
    'Category': ['A', 'B', 'A', 'C', 'B']
}

df = pd.DataFrame(data)

# ---------------------------------------------------------
# 1️⃣ LINE PLOT
# ---------------------------------------------------------
plt.figure(figsize=(6,4))
plt.plot(df['Year'], df['Sales'], marker='o')
plt.title("Line Plot - Sales Over Years")
plt.xlabel("Year")
plt.ylabel("Sales")
plt.grid()
plt.show()

# ---------------------------------------------------------
# 2️⃣ BAR CHART
# ---------------------------------------------------------
plt.figure(figsize=(6,4))
plt.bar(df['Year'], df['Sales'])
plt.title("Bar Chart - Sales by Year")
plt.xlabel("Year")
plt.ylabel("Sales")
plt.show()

# ---------------------------------------------------------
# 3️⃣ HISTOGRAM
# ---------------------------------------------------------
plt.figure(figsize=(6,4))
plt.hist(df['Sales'], bins=5)
plt.title("Histogram - Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.show()

# ---------------------------------------------------------
# 4️⃣ SCATTER PLOT
# ---------------------------------------------------------
plt.figure(figsize=(6,4))
plt.scatter(df['Sales'], df['Profit'], color='red')
plt.title("Scatter Plot - Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()

# ---------------------------------------------------------
# 5️⃣ PIE CHART
# ---------------------------------------------------------
plt.figure(figsize=(6,6))
plt.pie(df['Sales'], labels=df['Year'], autopct="%0.1f%%")
plt.title("Pie Chart - Sales Percentage")
plt.show()

# ---------------------------------------------------------
# 6️⃣ BOX PLOT
# ---------------------------------------------------------
plt.figure(figsize=(6,4))
sns.boxplot(df['Sales'])
plt.title("Box Plot - Sales Distribution")
plt.show()

# ---------------------------------------------------------
# 7️⃣ HEATMAP
# ---------------------------------------------------------
plt.figure(figsize=(6,4))
sns.heatmap(df[['Sales', 'Profit']].corr(), annot=True)
plt.title("Heatmap - Correlation")
plt.show()

# ---------------------------------------------------------
# 8️⃣ PAIR PLOT
# ---------------------------------------------------------
sns.pairplot(df[['Sales', 'Profit']])
plt.show()

# ---------------------------------------------------------
# 9️⃣ COUNTPLOT
# ---------------------------------------------------------
plt.figure(figsize=(6,4))
sns.countplot(x=df['Category'])
plt.title("Count Plot - Category Frequency")
plt.show()

# ---------------------------------------------------------
# 🔟 DISTRIBUTION PLOT
# ---------------------------------------------------------
plt.figure(figsize=(6,4))
sns.distplot(df['Profit'])
plt.title("Distribution Plot - Profit")
plt.show()

# ---------------------------------------------------------
# 1️⃣1️⃣ SUBPLOTS (Multiple plots in one window)
# ---------------------------------------------------------
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.plot(df['Year'], df['Sales'], marker='o', color='green')
plt.title("Sales Line Plot")

plt.subplot(1,2,2)
plt.bar(df['Year'], df['Profit'], color='orange')
plt.title("Profit Bar Chart")

plt.suptitle("Multiple Subplots Example")
plt.show()
