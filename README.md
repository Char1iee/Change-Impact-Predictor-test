# Change Impact Predictor Test Repository

This repository is used to test a program that aims to find all test files affected by function signature changes.

## Project Structure

- `src/` - Contains the source code with function definitions
- `tests/` - Contains test files that test the functions

## Example Scenario

In the initial version:
- `foo(int a, float b)` has a test file
- Later, the signature changes to `foo(int a, int b)`
- The corresponding test file needs to be updated

## Running Tests

```bash
python -m pytest tests/
# or
python -m unittest discover tests
```

