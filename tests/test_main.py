import pytest
from unittest.mock import patch
from fastapi.testclient import TestClient
from main import app  # Assuming the FastAPI app is defined in main.py

client = TestClient(app)


@pytest.fixture(scope="module")
def mocked_kafka():
    with patch("main.KafkaProducer") as mock_kafka_producer:
        yield mock_kafka_producer


@pytest.fixture(scope="module")
def mocked_tfx():
    with patch("main.tfx") as mock_tfx:
        yield mock_tfx


@pytest.fixture(scope="module")
def mocked_pandas():
    with patch("main.pandas") as mock_pandas:
        yield mock_pandas


def test_feature_retrieval_success(mocked_kafka, mocked_tfx, mocked_pandas):
    response = client.get("/features?feature_name=test_feature")
    assert response.status_code == 200
    assert "feature_value" in response.json()


def test_feature_retrieval_not_found(mocked_kafka, mocked_tfx, mocked_pandas):
    response = client.get("/features?feature_name=non_existent_feature")
    assert response.status_code == 404


def test_kafka_ingestion_success(mocked_kafka, mocked_tfx, mocked_pandas):
    response = client.post(
        "/ingest", json={"feature_name": "test_feature", "value": 123}
    )
    assert response.status_code == 200
    assert "message" in response.json()
    mocked_kafka.assert_called_once()


def test_kafka_ingestion_invalid_data(mocked_kafka, mocked_tfx, mocked_pandas):
    response = client.post("/ingest", json={"invalid_key": "test_feature"})
    assert response.status_code == 400


def test_dynamic_transformation(mocked_kafka, mocked_tfx, mocked_pandas):
    mocked_pandas.DataFrame.return_value.transform.return_value = {
        "transformed_feature": 456
    }
    response = client.post(
        "/transform", json={"feature_name": "test_feature", "value": 123}
    )
    assert response.status_code == 200
    assert response.json() == {"transformed_feature": 456}
