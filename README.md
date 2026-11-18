# Training data leakage check

Exit code 1 means an entity appears in both splits. Exit code 2 means an input is invalid. Choose an entity column with --key.

## Run locally

Use Python 3.8 or newer. Run these commands in the project directory.

```sh
python app.py train.csv test.csv
```

Run `python app.py --help` for options and `python -m unittest -v` to check the command-line workflow.
