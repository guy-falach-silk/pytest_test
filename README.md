# pytest-integration-sample

A minimal sample suite for exercising the knafe `pytest_integration` wrapper
end to end. Layout follows the wrapper convention:

```
tests/integration/pytest/
  test_env.py        # asserts the wrapper propagated DEPLOYMENT_NAME / DEPLOYER_*
  test_deployer.py   # uses those to query the deployer about THIS deployment (real connectivity)
  test_demo.py       # a basic pass + a skip, to show multiple dashboard states
```

This repo is purely a `--test_source` target — the suite only. The BDD is
generic and lives once in the bdds repo
(`bdds:pytest_integration/pytest_integration.feature`); it is NOT copied here.

## Run it via the wrapper

Point `--test_source` at this directory (local path = used as-is, no clone, no
GitHub token) against a running deployment:

```
--test_source /khome/guy.falach/dev/pytest-integration-sample --test_filter all
```

These tests don't need a Kubernetes cluster, so do NOT pass
`--provision_kubeconfig`. They DO need DEPLOYER_ENDPOINT / DEPLOYER_TOKEN /
DEPLOYMENT_NAME, which the wrapper sets from the run's deployment context.
