Scenario: Run a pytest test suite and report each test as a step
tfs_id: 0

*********************************
Given:
    setups:
      - label: system1
        cnodes: 2
        mnodes: 1
        hosts: []

    all_of_these_scheduler_tags: [pytest_integration]
    none_of_these_scheduler_tags: []
*********************************

Do: FINISH run_pytest_integration_tests on system [system1]
