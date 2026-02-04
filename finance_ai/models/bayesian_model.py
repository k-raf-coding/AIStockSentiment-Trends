# models/bayesian_model.py
from sklearn.linear_model import BayesianRidge
import numpy as np

class NewsBayesianRegressor:
    def __init__(self):
        self.model = BayesianRidge()

    def train(self, X, y):
        self.model.fit(X, y)

    def predict(self, X):
        mean, std = self.model.predict(X, return_std=True)
        return mean, std
