# Testing Module (M3 - Phát Vĩnh)

## Responsibilities
- Write test cases for all workflows
- Integration testing between AI and Odoo
- Performance/stress testing

## Structure
```
├── unit/                # Unit tests
├── integration/         # Integration tests
├── e2e/                 # End-to-end tests
├── fixtures/            # Test data
└── test_plan.md         # Test plan document
```

## Run Tests
```bash
# Unit tests
pytest unit/ -v

# Integration tests
pytest integration/ -v

# All tests
pytest . -v
```
