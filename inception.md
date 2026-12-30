# Inception: approved context

**Intent:** Calculate an order total accurately.

## Clarifications and decisions
- Input amounts use decimal arithmetic, not binary floating-point.
- Subtotal and delivery fee must be nonnegative.
- Discount percentage must be between 0 and 100 inclusive.
- Discount applies to subtotal only; delivery fee is added afterward.
- Round final total to two decimal places using ROUND_HALF_UP.

## Unit of work
Implement `calculate_total(subtotal, discount_percent, delivery_fee)` with validation and tests.

## Acceptance criteria
- `100.00`, `10`, `5.00` yields `95.00`.
- `0`, `0`, `0` yields `0.00`.
- Negative amounts and out-of-range discounts raise `ValueError`.
- Invalid decimal input raises `ValueError`.

**Human gate:** Review these rules against the real business domain before reuse.
