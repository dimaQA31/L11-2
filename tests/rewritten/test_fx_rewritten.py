"""AI-assisted rewrites by Codex; separate from the manual baseline."""

import pytest

from app.engines import fx


# R-01: rewrite of G-07. Expected limits are copied from the requirements;
# they must not be read from policy or derived from the returned quote.
@pytest.mark.parametrize(
    "tier, expected_allowance_eur",
    [("tier1", 500), ("tier2", 1000), ("tier3", 5000)],
)
def test_r01_quote_reports_monthly_allowance_for_each_tier(
    tier, expected_allowance_eur
):
    q = fx.quote(100, "EUR", "EUR", tier)

    assert q.allowance_total_eur == expected_allowance_eur
    assert q.allowance_applied is True
    assert q.spread_pct == 0.0
    assert q.spread_amount == 0.0
    assert q.final_amount == 100


# R-02: rewrite of G-18. Tariffs and totals for EUR 250 are fixed
# expectations from the requirements, not calculated from policy at runtime.
@pytest.mark.parametrize(
    "transfer_type, expected_flat_eur, expected_percent, expected_total_eur",
    [
        ("internal", 0.0, 0.0, 0.0),
        ("sepa", 0.35, 0.0, 0.35),
        ("swift", 15.0, 0.3, 15.75),
        ("card", 0.0, 1.2, 3.0),
    ],
)
def test_r02_transfer_fee_matches_fixed_tariffs(
    transfer_type, expected_flat_eur, expected_percent, expected_total_eur
):
    result = fx.transfer_fee(250.0, transfer_type)

    assert result == {
        "transfer_type": transfer_type,
        "amount_eur": 250.0,
        "flat_fee_eur": expected_flat_eur,
        "percent_fee": expected_percent,
        "total_fee_eur": expected_total_eur,
    }
