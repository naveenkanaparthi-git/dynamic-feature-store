import os


class Config:
    # General settings
    PROJECT_NAME = "Dynamic Feature Store"
    DESCRIPTION = "Scalable, real-time feature engineering for ML models."
    VERSION = "1.0.0"

    # Feast settings
    FEAST_CORE_URL = os.getenv("FEAST_CORE_URL", "localhost:6565")
    FEAST_SERVING_URL = os.getenv("FEAST_SERVING_URL", "localhost:6566")

    # Kafka settings
    KAFKA_BROKER_URL = os.getenv("KAFKA_BROKER_URL", "localhost:9092")
    KAFKA_FEATURE_TOPIC = os.getenv("KAFKA_FEATURE_TOPIC", "feature_topic")

    # Pandas settings
    PANDAS_VERSION = "2.0.0"

    # TensorFlow Extended (TFX) settings
    TFX_PIPELINE_NAME = os.getenv("TFX_PIPELINE_NAME", "my_pipeline")
    TFX_METADATA_STORE = os.getenv("TFX_METADATA_STORE", "metadata.db")
    TFX_SERVING_MODEL_DIR = os.getenv("TFX_SERVING_MODEL_DIR", "/serving_model")

    # FastAPI settings
    FASTAPI_HOST = os.getenv("FASTAPI_HOST", "0.0.0.0")
    FASTAPI_PORT = int(os.getenv("FASTAPI_PORT", 8000))

    # Docker settings
    DOCKER_IMAGE = os.getenv("DOCKER_IMAGE", "dynamic-feature-store:latest")

    # Other settings
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    DEBUG_MODE = os.getenv("DEBUG_MODE", "False").lower() in ("true", "1", "yes")

    @classmethod
    def load_environment_variables(cls):
        """Load environment variables if needed"""
        for attr in dir(cls):
            if not attr.startswith("__") and attr.isupper():
                setattr(cls, attr, os.getenv(attr, getattr(cls, attr)))


# Load environment variables at the start
Config.load_environment_variables()
