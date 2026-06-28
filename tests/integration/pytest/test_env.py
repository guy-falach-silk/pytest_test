"""Validates that the knafe pytest_integration wrapper propagated the standard
context env vars into the test subprocess. If these fail, the wrapper's env
plumbing is broken (not the deployment)."""
import os


def test_deployment_name_is_set():
    assert os.environ.get("DEPLOYMENT_NAME"), "wrapper should set DEPLOYMENT_NAME"


def test_deployer_endpoint_is_set():
    assert os.environ.get("DEPLOYER_ENDPOINT"), "wrapper should set DEPLOYER_ENDPOINT"


def test_deployer_token_is_set():
    assert os.environ.get("DEPLOYER_TOKEN"), "wrapper should set DEPLOYER_TOKEN"
