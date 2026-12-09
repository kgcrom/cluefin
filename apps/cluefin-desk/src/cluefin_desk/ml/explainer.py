"""
SHAP-based model explainer for stock prediction models.

This module provides model interpretability using SHAP (SHapley Additive exPlanations)
for understanding feature importance and individual prediction explanations.
"""

import logging

import numpy as np
import pandas as pd
import shap

logger = logging.getLogger(__name__)


class SHAPExplainer:
    """
    SHAP-based explainer for stock prediction models.

    Provides model interpretability using SHAP values to explain
    feature importance and individual predictions.
    """

    def __init__(self, model, model_type: str = "tree"):
        """
        Initialize SHAP explainer with trained model.

        Args:
            model: Trained ML model (LightGBM, sklearn, etc.)
            model_type: Type of SHAP explainer (only "tree" is supported)
        """
        self.model = model
        self.model_type = model_type
        self.explainer: shap.Explainer | None = None
        self.shap_values: np.ndarray | None = None
        self.feature_names: list[str] = []

    def initialize_explainer(self, X_background: pd.DataFrame) -> None:
        """
        Initialize SHAP explainer with background data.

        Args:
            X_background: Background dataset for SHAP explainer
        """
        try:
            self.feature_names = list(X_background.columns)

            if self.model_type == "tree":
                # Use unified Explainer API (automatically detects TreeExplainer for tree models)
                self.explainer = shap.Explainer(self.model, X_background)
            else:
                raise ValueError(f"Unknown model_type: {self.model_type}")

            logger.info(f"SHAP Explainer initialized successfully with {self.model_type} backend")

        except Exception as e:
            logger.error(f"Error initializing SHAP explainer: {e}")
            raise

    def calculate_shap_values(self, X: pd.DataFrame) -> np.ndarray:
        """
        Calculate SHAP values for given data.

        Args:
            X: Feature dataframe

        Returns:
            SHAP values array
        """
        if self.explainer is None:
            raise ValueError("SHAP explainer must be initialized first")

        try:
            # Unified API returns an Explanation object
            explanation = self.explainer(X)

            # Handle binary classification 3D array: (n_samples, n_features, 2)
            if len(explanation.values.shape) == 3 and explanation.values.shape[2] == 2:
                # Extract positive class (index 1)
                self.shap_values = explanation.values[:, :, 1]
                logger.debug(f"Extracted positive class from shape {explanation.values.shape}")
            elif len(explanation.values.shape) == 2:
                # Single output (already correct shape)
                self.shap_values = explanation.values
            else:
                logger.warning(f"Unexpected SHAP shape: {explanation.values.shape}")
                self.shap_values = explanation.values

            logger.info(f"SHAP values calculated for {len(X)} samples with shape {self.shap_values.shape}")
            return self.shap_values

        except Exception as e:
            logger.error(f"Error calculating SHAP values: {e}")
            raise
