import pandas as pd
import numpy as np
from scipy.optimize import curve_fit, brentq


def biexp_decay(x, yinf, a1, tau1, a2, tau2):
    return yinf + a1 * np.exp(-x/tau1) + a2 * np.exp(-x/tau2)


def exp_decay(x, yinf, a, tau):
    return yinf + a * np.exp(-x/tau)


def fit_exp(x: np.ndarray, y: np.ndarray) -> list[np.ndarray | float]:
    est_yinf = np.min(y)
    est_a = np.max(y) - est_yinf

    mask = (y - est_yinf) > 0.05
    est_tau = -1.0 / np.polyfit(x[mask], np.log(y[mask] - est_yinf), 1)[0]
    p0: list[float] = [est_yinf, est_a, est_tau]

    fit, _ = curve_fit(exp_decay, x, y, p0=p0)

    x = np.linspace(0, np.max(x), 400)
    y = exp_decay(x, *fit)

    return [x, y, *fit]


def fit_biexp(x: np.ndarray, y: np.ndarray) -> list[np.ndarray]:
    est_yinf = np.min(y)
    est_a = np.max(y) - est_yinf
    est_tau = np.ptp(x) / 5
    p0 = [est_yinf, est_a / 2, est_tau / 3, est_a / 2, est_tau * 3]

    fit, _ = curve_fit(biexp_decay, x, y, p0=p0)

    x = np.linspace(0, np.max(x), 400)
    y = biexp_decay(x, *fit)

    return [x, y, *fit]


def squared_diff(y: np.ndarray, curve: np.ndarray) -> float:
    return np.sum((y - curve) ** 2)
