"""
Main ML prediction pipeline for stock analysis.

This module provides the main StockMLPredictor class that integrates
feature engineering, model training, and SHAP explanation into a
unified pipeline for stock prediction.
"""

import logging
from typing import Any

import pandas as pd

from .diagnostics import MLDiagnostics
from .explainer import SHAPExplainer
from .feature_engineering import FeatureEngineer
from .models import StockPredictor

logger = logging.getLogger(__name__)


class StockMLPredictor:
    """
    Main ML prediction pipeline for stock analysis.

    Integrates feature engineering, model training, and SHAP explanations
    into a unified pipeline for stock price movement prediction.
    """

    def __init__(self, enable_diagnostics: bool = True):
        """
        Initialize the ML prediction pipeline.

        Args:
            enable_diagnostics: Enable diagnostic features
        """
        self.feature_engineer = FeatureEngineer()
        self.model = StockPredictor()
        self.explainer: SHAPExplainer | None = None
        self.diagnostics = MLDiagnostics() if enable_diagnostics else None

        # Pipeline state
        self.is_fitted = False
        self.feature_names: list[str] = []
        self.training_metrics: dict[str, float] = {}

        # Configuration
        self.enable_diagnostics = enable_diagnostics

    def prepare_data(self, stock_data: pd.DataFrame, indicators: dict) -> tuple[pd.DataFrame, list[str]]:
        """
        Prepare data for ML training using feature engineering.

        Args:
            stock_data: Raw stock OHLCV data
            indicators: Dictionary of existing technical indicators

        Returns:
            Tuple of (prepared_dataframe, feature_names)
        """
        try:
            logger.info("Starting data preparation...")

            # Prepare features using feature engineer
            prepared_df, feature_names = self.feature_engineer.prepare_features(stock_data, indicators)

            self.feature_names = feature_names
            logger.info(f"Data preparation completed. {len(feature_names)} features created.")

            return prepared_df, feature_names

        except Exception as e:
            logger.error(f"Error preparing data: {e}")
            raise

    def train_model(
        self,
        prepared_df: pd.DataFrame,
        validation_split: float = 0.2,
    ) -> dict[str, float]:
        """
        Train the ML model on prepared data with improved handling for class imbalance.

        Args:
            prepared_df: DataFrame with features and target
            validation_split: Fraction of data for validation

        Returns:
            Dictionary of training metrics
        """
        try:
            logger.info("🏋️ Starting enhanced model training...")

            # Split features and target
            X = prepared_df[self.feature_names]
            y = prepared_df["target"]

            logger.info(f"📊 Training data shape: {X.shape}")
            logger.info(f"🎯 Original target distribution: {y.value_counts().to_dict()}")

            # Run diagnostics if enabled
            if self.enable_diagnostics and self.diagnostics:
                logger.info("🔍 Running pre-training diagnostics...")
                self.diagnostics.diagnose_training_data(X, y, self.feature_names)

            # Oversampling (SMOTE) was dropped 2026-11-08: it ran on the whole series before the
            # time split, so synthetic rows mixed validation-period bars into training.
            # "balanced" weights are fit by LightGBM on the training split only.
            self.model.model_params["class_weight"] = "balanced"

            # Train model
            self.training_metrics = self.model.train(X, y, validation_split)

            # Log detailed training results
            logger.info("✅ Model training completed successfully")
            logger.info(f"📈 Validation accuracy: {self.training_metrics.get('val_accuracy', 0):.4f}")
            logger.info(f"📈 Validation precision: {self.training_metrics.get('val_precision', 0):.4f}")
            logger.info(f"📈 Validation recall: {self.training_metrics.get('val_recall', 0):.4f}")
            logger.info(f"📈 Validation F1-score: {self.training_metrics.get('val_f1', 0):.4f}")

            # Initialize SHAP explainer
            try:
                self.explainer = SHAPExplainer(self.model.model, model_type="tree")
                # Use a sample of training data as background for SHAP
                background_size = min(100, len(X))
                background_data = X.sample(background_size, random_state=42)
                self.explainer.initialize_explainer(background_data)
                logger.info("🔍 SHAP explainer initialized successfully")
            except Exception as e:
                logger.warning(f"⚠️ SHAP explainer initialization failed: {e}")
                self.explainer = None

            self.is_fitted = True

            return self.training_metrics

        except Exception as e:
            logger.error(f"❌ Error training model: {e}")
            raise

    def predict(self, stock_data: pd.DataFrame, indicators: dict) -> dict[str, Any]:
        """
        Make predictions on new stock data.

        Args:
            stock_data: Raw stock OHLCV data
            indicators: Dictionary of technical indicators

        Returns:
            Dictionary with prediction results
        """
        if not self.is_fitted:
            raise ValueError("Model must be trained before making predictions")

        try:
            logger.info("Making predictions...")

            # Prepare data (without target variable creation for prediction)
            df = stock_data.copy()

            # Add existing indicators
            for name, values in indicators.items():
                if len(values) == len(df):
                    df[name] = values

            # Create TA-Lib and custom features
            df = self.feature_engineer.create_talib_features(df)
            df = self.feature_engineer.create_custom_features(df)
            df = self.feature_engineer.create_regime_detection_features(df)

            # Handle missing values for feature columns only
            feature_df = df[self.feature_names].ffill().bfill().infer_objects(copy=False)
            feature_df = feature_df.dropna()

            if len(feature_df) == 0:
                raise ValueError("No valid data available for prediction after preprocessing")

            # Make predictions
            predictions, probabilities = self.model.predict(feature_df)

            # Get latest prediction
            latest_prediction = predictions[-1]
            latest_probability = probabilities[-1]

            # Calculate SHAP values for explanation
            if self.explainer is not None:
                try:
                    self.explainer.calculate_shap_values(feature_df.tail(1))
                except Exception as e:
                    logger.warning(f"Could not calculate SHAP values: {e}")

            result = {
                "probability_down": float(latest_probability[0]),
                "probability_up": float(latest_probability[1]),
                "confidence": float(max(latest_probability)),
                "signal": "BUY" if latest_prediction == 1 else "SELL",
            }

            logger.info(f"Prediction completed. Signal: {result['signal']}, Confidence: {result['confidence']:.4f}")

            return result

        except Exception as e:
            logger.error(f"Error making predictions: {e}")
            raise
