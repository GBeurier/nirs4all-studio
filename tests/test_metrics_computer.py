"""Tests for the per-sample spectral metrics."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent.parent))

import api.shared  # noqa: F401  (import first to satisfy load-order constraint)
from api.shared.metrics_computer import MetricsComputer


def test_area_metrics():
    X = np.array([[0.0, 1.0, 2.0], [0.0, -1.0, -2.0]])
    computer = MetricsComputer()

    result = computer.compute(X, metrics=["auc", "abs_auc"])
    np.testing.assert_allclose(result["auc"], [2.0, -2.0])
    np.testing.assert_allclose(result["abs_auc"], [2.0, 2.0])

    wavelengths = np.array([1000.0, 1010.0, 1020.0])
    result = computer.compute(X, metrics=["auc", "abs_auc"], wavelengths=wavelengths)
    np.testing.assert_allclose(result["auc"], [20.0, -20.0])
    np.testing.assert_allclose(result["abs_auc"], [20.0, 20.0])
