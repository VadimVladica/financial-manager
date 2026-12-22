# Financial Manager

A simple console-based financial manager written in Python. This learning project evolves as new Python concepts are introduced.

## About

The program helps users track their income, expenses, and current balance during a session. The console interface is in Russian.

## Features

- Add income and expenses, including fractional amounts.
- View the current balance.
- Accept a decimal point or comma in amounts.
- Validate positive amounts and handle unknown commands.
- Accept commands regardless of letter case or surrounding whitespace.
- Display amounts with thousands separators and two decimal places.
- Display the amount of each added transaction.
- Exit the program.

## Requirements

- Python 3.6 or later
- No external dependencies

## How to Run

Open a terminal in the project directory and run:

```bash
python main.py
```

If your system uses `python3`, run `python3 main.py` instead. On Windows, `py main.py` may also work.

## Commands

| Command | Description |
| --- | --- |
| `доход` | Add income |
| `расход` | Add an expense |
| `баланс` | View the current balance |
| `выход` | Exit the program |

## Limitations

- Data is stored in memory and is lost when the program exits.
- Invalid text or empty input for amounts can terminate the program.
- Positive infinity is not rejected.
- Floating-point arithmetic may introduce rounding errors; formatting does not change the stored value.
- Transaction history is not available yet.

## Version

**v0.2.0** — improved input handling, amount formatting, and code readability.

See [CHANGELOG.md](CHANGELOG.md) for version history.

## Future Improvements

- Add transaction history.
- Handle invalid numeric input and reject non-finite amounts.
- Use decimal arithmetic for monetary calculations.
- Organize the code using functions.
- Save financial data between sessions.
