# Technical Report
## Executive Summary
This report presents an exploratory data analysis (EDA) of the Titanic dataset, followed by a modelling proposal for predicting passenger survival. The EDA provides insights into the dataset structure and identifies potential areas for further analysis or feature engineering.


## Introduction
The Titanic dataset contains 12 columns with a total of 891 rows. The target variable is identified as `Survived`, which indicates whether the passenger survived or not (0 = No, 1 = Yes).


## Exploratory Data Analysis (EDA)
### Column Names and Dataset Shape


| Column Name | Data Type | Missing Values |
| --- | --- | --- |
| PassengerId | int64 | 0 |
| Survived | int64 | 0 |
| Pclass | int64 | 0 |
| Name | object | 0 |
| Sex | object | 0 |
| Age | float64 | 177 |
| SibSp | int64 | 0 |
| Parch | int64 | 0 |
| Ticket | object | 0 |
| Fare | float64 | 0 |
| Cabin | object | 687 |
| Embarked | object | 2 |


### Data Types Classification


**Numerical Columns:**


1. PassengerId (int64)
2. Survived (int64)
3. Pclass (int64)
4. Age (float64)
5. SibSp (int64)
6. Parch (int64)
7. Fare (float64)


**Categorical Columns:**


1. Name (object)
2. Sex (object)
3. Ticket (object)
4. Cabin (object)
5. Embarked (object)


### Conclusion


The Titanic dataset contains a mix of numerical and categorical columns, with some missing values in the `Age` column and most of the missing values in the `Cabin` column.


## Modelling Proposal
We propose three baseline models for predicting passenger survival: Logistic Regression, Decision Tree Classifier, and Random Forest Classifier. These models will provide a starting point for further analysis and model selection.


### Model 1: Logistic Regression


* Independent Variables: All numerical columns (`PassengerId`, `Pclass`, `Age`, `SibSp`, `Parch`, `Fare`) and all categorical columns (`Sex`, `Ticket`, `Cabin`, `Embarked`)
* Target Variable: `Survived` (0 = No, 1 = Yes)
* Evaluation Metrics:
    + Accuracy
    + Precision
    + Recall
    + F1-score


### Model 2: Decision Tree Classifier


* Independent Variables: All numerical columns (`PassengerId`, `Pclass`, `Age`, `SibSp`, `Parch`, `Fare`) and all categorical columns (`Sex`, `Ticket`, `Cabin`, `Embarked`)
* Target Variable: `Survived` (0 = No, 1 = Yes)
* Evaluation Metrics:
    + Accuracy
    + Precision
    + Recall
    + F1-score


### Model 3: Random Forest Classifier


* Independent Variables: All numerical columns (`PassengerId`, `Pclass`, `Age`, `SibSp`, `Parch`, `Fare`) and all categorical columns (`Sex`, `Ticket`, `Cabin`, `Embarked`)
* Target Variable: `Survived` (0 = No, 1 = Yes)
* Evaluation Metrics:
    + Accuracy
    + Precision
    + Recall
    + F1-score


## Conclusion
The modelling proposal provides a starting point for predicting passenger survival using three baseline models. Further analysis and model selection will be necessary to determine the best-performing model.


## Recommendations
Based on the EDA and modelling proposal, we recommend:


* Further feature engineering to improve model performance
* Hyperparameter tuning to optimize model parameters
* Model selection based on evaluation metrics


Note: This report is based solely on the provided tools outputs (EDA) and does not include any additional assumptions or information.
