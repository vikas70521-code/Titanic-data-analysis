import pandas as pd

# Load the Data
data = pd.read_csv("train.csv")

# -------------------------------
# Understanding the Data
# -------------------------------
print(data.head())
print(data.info())
print(data.describe())

# Insight:
# 1. Missing values in Age column
# 2. Cabin column is mostly empty
# 3. Fare has high variation 

# -------------------------------
# Cleaning the Data
# -------------------------------
# Filling Age coloumn missing values by using median 
data["Age"] = data.groupby("Pclass")["Age"].transform(lambda x: x.fillna(x.median()))

# Filling Embarked missing values
data["Embarked"] = data["Embarked"].fillna(data["Embarked"].mode()[0])

# Dropping cabin column 
data.drop("Cabin", axis = 1, inplace = True)

# -------------------------------
# Feature Engineering
# -------------------------------
data["FamilySize"] = data["SibSp"] + data["Parch"]
data["IsAlone"] = data["Family"] == 0
data["Sex"] = data["Sex"].map({"male" : 0, "female" : 1}) 

# -------------------------------
# Analysis
# -------------------------------

# Gender vs survival
print(data.groupby("Sex")["Survived"].mean())
# Insight : Females had much higher survival rate more compared to males

# Class vs Survival
print(data.groupby("Pclass")["Survived"].mean())
# Insight : Higher class(1st class) passengers survival rate is more

# Age vs Survival
def age_group(age):
    if age<18:
        return "Child"
    elif age>=18 and age<61:
        return "Adult"
    else:
        return "Old"  
data["Age_group"] = data["Age"].apply(age_group)
print(data.groupby("Age_group")["Survived"].mean())
# Insight : Children had higher survival rates compared to Adults and old poeple had very low survival chance

# Fare correlation
print(data["Fare"].corr(data["Survived"]))
# Insight : Fare has slight +ve correlation

# -------------------------------
# Conclusion
# -------------------------------

# 1. Females had higher survival rate
# 2. 1st class passengers survived more
# 3. Children had better survival chances
# 4. Fare has some influence in survival
