import os
import sys
import logging
import pandas as pd
import typer
from rich.console import Console
from rich.logging import RichHandler
from fastapi import FastAPI
import uvicorn
from feast import FeatureStore
from kafka import KafkaConsumer
from dotenv import load_dotenv

# Initialize environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(message)s", datefmt="[%X]", handlers=[RichHandler()]
)
logger = logging.getLogger("rich")
console = Console()

app = FastAPI()
cli = typer.Typer()

# Feature store configuration
FEATURE_STORE_PATH = os.getenv("FEATURE_STORE_PATH", "feature_repo")
KAFKA_BROKER = os.getenv("KAFKA_BROKER", "localhost:9092")
FEATURE_TOPIC = os.getenv("FEATURE_TOPIC", "features")
store = FeatureStore(repo_path=FEATURE_STORE_PATH)

# Initialize Kafka consumer
consumer = KafkaConsumer(
    FEATURE_TOPIC,
    bootstrap_servers=[KAFKA_BROKER],
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="feature-store-group",
)


def process_message(message: bytes) -> pd.DataFrame:
    """
    Process the Kafka message to extract features.

    Args:
        message (bytes): The message from Kafka.

    Returns:
        pd.DataFrame: A DataFrame containing the processed features.
    """
    try:
        df = pd.read_json(message.decode("utf-8"))
        console.log("Message processed successfully", style="green")
        return df
    except Exception as e:
        logger.error(f"Error processing message: {e}")
        return pd.DataFrame()


@app.get("/features/{feature_name}")
async def get_feature(feature_name: str):
    """
    Retrieve a feature by name.

    Args:
        feature_name (str): The name of the feature to retrieve.

    Returns:
        dict: The feature data.
    """
    try:
        feature = store.get_feature_view(feature_name)
        return {"feature": feature.to_dict()}
    except Exception as e:
        logger.error(f"Error retrieving feature: {e}")
        return {"error": str(e)}


def consume_messages():
    """
    Consume messages from Kafka and process them.
    """
    for message in consumer:
        df = process_message(message.value)
        # Additional processing and storing logic here
        console.log(f"Processed message from Kafka: {df.head()}", style="blue")


@cli.command()
def runserver(host: str = "0.0.0.0", port: int = 8000):
    """
    Run the FastAPI server.
    """
    try:
        uvicorn.run(app, host=host, port=port)
    except Exception as e:
        logger.error(f"Error starting server: {e}")
        sys.exit(1)


@cli.command()
def consume():
    """
    Start consuming messages from Kafka.
    """
    try:
        consume_messages()
    except Exception as e:
        logger.error(f"Error consuming messages: {e}")
        sys.exit(1)


if __name__ == "__main__":
    cli()
