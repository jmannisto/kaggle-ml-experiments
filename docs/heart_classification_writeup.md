
## Feature Selection
The data isn't extremely highly dimensional, with only 13 features, excluding the target. However, I wanted to check to see if utilizing all features was necessary for high performance. A correlation matrix of the features indicated that features such as `Thallium`, `Max HR`, `Exercise Angina`, and `Number of vessels fluro` were highly correlated with the target variable `Heart Disease`. 

![Correlation Matrix](./imgs/heart_corr_matrix.png)

Further checks for feature importance were performed with two approaches: RFE and SelectKBest.

### RFE: Recursive Feature Elimination
RFE starts with all features and removes the least important ones based on their contribution to modle performance, until only a specified number of features remain. 

We start by training a Logistic Regression model and rank features by importance (coefficients), and remove the least important ones iteratively until reaching the user defined number of features. 

We don't have a massive number of features so I choose to do RFE with cross-validation as it should provide a more thorough analysis. 

Using ROC AUC as the metric, RFE CV recommends using 12 features, throwing away cholestorol but keeping all others. 10 features seems to provide a very similar accuracy though - a hypothesis as for why we select 12 instead of 10: minute differences in score (opens up the question for should we determine if changes are statistically significant). 

![RFE Results](./imgs/heart_ref_cv.png)

If we were to leverage the 'elbow method', there would be an argument for 10 features, even possibly down to 7 as the amount of improvements we see with more than 7 features is much smaller compared to between 6 and 7 features. 

### SelectKBest
