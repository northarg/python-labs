"""Добавление белого гауссовского шума."""

import numpy as np


def add_noise(signal, sigma=0.15, seed=None):
    rng = np.random.default_rng(seed)
    return signal + rng.normal(0, sigma, np.shape(signal))
