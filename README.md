# Titanic Data Analysis

## Objective
Analyze the Titanic dataset to identify factors that influence passenger survival.

## Dataset
- Source: Kaggle
- Name: Titanic - Machine learning from disaster

## Steps Performed
- Data understanding using head(), info(), describe()
- Handled missing values (Age, Embarked)
- Dropped Cabin column due to excessive missing data
- Feature engineering:
  - Created FamilySize
  - Created IsAlone
  - Encoded Sex column
 
## Key Insights
- Female had significantly higher survival rate than males
- 1st class passengers had better survival chances
- Children had higher survival rate compared to Adults
- Fare shows slight positive correlation with survival

## Tools used
- Python
- Pandas

## Conclusion
Survival on the Titanic was strongly influenced by gender and passenger class, while age and fare had moderate impact.
