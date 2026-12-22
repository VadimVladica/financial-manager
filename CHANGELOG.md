# Changelog

All notable changes to Financial Manager are documented in this file.

## [0.2.0]

### Added

- Support for fractional amounts and decimal comma input.
- Case-insensitive commands and removal of surrounding whitespace.
- Monetary display with space-separated thousands and two decimal places.

### Changed

- Centered the menu title and aligned command descriptions.
- Renamed variables for clarity and documented the main financial variables.
- Simplified command validation and removed duplicate amount input logic.
- Separated amount formatting from output and reused the formatted transaction amount.

### Fixed

- Income and expense confirmations now display the current transaction amount instead of the accumulated total.

## [0.1]

### Added

- Initial console-based financial manager.
- Income and expense tracking using integer amounts.
- Current balance calculation.
- Positive amount validation and unknown command handling.
- Exit command.
