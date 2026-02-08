The purpose of this project is to quickly brush up on various traditional ML to DL approaches using the playground kaggle dataset.  
# Installation and Use

To get the containers running, you can leverage the Makefile with the following commands. 
```bash 
make init # only needed when initializing the project

make start
```

The docker-compose file sets up the following services:
- mlflow on port 5050
- airflow on port 8080

# Sub-Projects

## Predicting Heart Disease
This project comes from Kaggle's [Predicting Heart Disease - Playground Series](https://www.kaggle.com/competitions/playground-series-s6e2/data). A more detailed write up is located [here](./docs/heart_classification_writeup.md)

Exploratory and initial training is available in the [predicting_heart_disease](./notebooks/predicting_heart_disease.ipynb) notebook. There I've done the following:
- Initial EDA work, primarily focused on determining data volume, identifying features in the dataset, and their correlations
- Feature Selection: I utilized RFE and SelectKBest to reduce the number of features to be leveraged during training. Both gave slightly different results. 
    - SelectKBest
- Model Training
    - I trained the following models using sklearn:
        - RandomForestClassifier
        - LogisticRegressionClassifier

### Model Training
- 
### Monitoring


### Next Steps/Future Iterations
- implement monitoring with evidently
- move to larger original dataset, synthetically create 'new data' by partitioning off sections to test out drift detection + monitoring
- add flag from evidently for retraining if performance falls
- add airflow dAG for data processing + retraining and redeployment 