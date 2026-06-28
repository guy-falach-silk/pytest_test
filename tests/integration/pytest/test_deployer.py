"""Real connectivity check: from inside the wrapped pytest run, use the env vars
the wrapper set to query the deployer about THIS deployment. Proves the whole
chain works end to end against a live deployment — not just that the wrapper ran.

Uses only stdlib (urllib) so the sample repo needs nothing but pytest.
"""
import json
import os
import urllib.request

import pytest


@pytest.fixture(scope="module")
def deployment():
    endpoint = os.environ.get("DEPLOYER_ENDPOINT")
    name = os.environ.get("DEPLOYMENT_NAME")
    token = os.environ.get("DEPLOYER_TOKEN")
    if not (endpoint and name and token):
        pytest.skip("deployer env not set — run under the knafe pytest_integration wrapper")
    req = urllib.request.Request(
        f"{endpoint}/api/v1/deployer/deployments/{name}",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:  # noqa: S310 (trusted first-party endpoint)
        return json.loads(resp.read())


def test_deployment_is_running(deployment):
    assert deployment.get("state") == "running", f"deployment state: {deployment.get('state')!r}"


def test_deployment_exposes_flex_url(deployment):
    assert deployment.get("flex_url"), "deployment should expose a flex_url"
