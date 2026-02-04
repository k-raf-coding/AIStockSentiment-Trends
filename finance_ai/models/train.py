# models/train.py
import numpy as np
from models.bayesian_model import NewsBayesianRegressor

def train_model(dataset):
    X = np.vstack(dataset["embedding"])
    y = dataset["label"].values

    model = NewsBayesianRegressor()
    model.train(X, y)

    return model
