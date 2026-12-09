"""Ручний baseline L11 (крок 1). Пишіть тести тут, асистента не відкривайте.

Модуль під тестом: app/engines/fx.py — функція fx.quote(...).
Очікувані значення беріть із таблиці тарифів app/engines/policy.py,
а не з виводу самої функції.

    fx.quote(amount, from_currency, to_currency, tier, allowance_used_eur=0.0)
    tier: "tier1" | "tier2" | "tier3"
    повертає FxQuote: spread_pct, allowance_applied, gross_amount,
                      spread_amount, final_amount, ...
"""
import pytest

from app.engines import fx

@pytest.mark.parametrize(
    "tier, expected_spread",
    [("tier1", 1.5), ("tier2", 0.9), ("tier3", 0.5)],
)
def test_each_tier_uses_its_spread_above_allowance(tier, expected_spread):
    q = fx.quote(7000, "EUR", "EUR", tier)

    assert q.spread_pct == expected_spread

@pytest.mark.parametrize(
    "tier, amount",
    [("tier1", 500), ("tier2", 1000), ("tier3", 5000)],
)
def test_exact_tier_allowance_is_free(tier, amount):
    q = fx.quote(amount, "EUR", "EUR", tier)

    assert q.allowance_applied is True
    assert q.spread_pct == 0.0
    assert q.spread_amount == 0.0
    assert q.final_amount == amount


def test_tier2_two_cents_above_allowance_charges_full_amount():
    q = fx.quote(1000.02, "EUR", "EUR", "tier2")

    assert q.allowance_applied is False
    assert q.spread_pct == 0.9
    assert q.spread_amount == pytest.approx(9.00018)
    assert q.final_amount == pytest.approx(991.01982)


def test_previous_usage_counts_toward_tier2_allowance():
    q = fx.quote(300, "EUR", "EUR", "tier2", allowance_used_eur=850)

    assert q.allowance_applied is False
    assert q.spread_pct == 0.9
    assert q.spread_amount == pytest.approx(2.7)
    assert q.final_amount == pytest.approx(297.3)


def test_usd_amount_is_converted_to_eur_before_allowance_check():
    # USD 1050 = EUR 966: below the EUR 1000 allowance.
    q = fx.quote(1050, "USD", "EUR", "tier2")

    assert q.mid_rate == 0.92
    assert q.allowance_applied is True
    assert q.spread_amount == 0.0
    assert q.gross_amount == pytest.approx(966)
    assert q.final_amount == pytest.approx(966)


def test_gbp_to_usd_deducts_tier2_spread_from_converted_amount():
    # GBP 1840 = EUR 2152.8 = USD 2340.
    # Spread: USD 2340 × 0.9% = USD 21.06.
    q = fx.quote(1840, "GBP", "USD", "tier2")

    assert q.allowance_applied is False
    assert q.spread_pct == 0.9
    assert q.gross_amount == pytest.approx(2340)
    assert q.spread_amount == pytest.approx(21.06)
    assert q.final_amount == pytest.approx(2318.94)

def test_unknown_tier_raises_value_error():
    with pytest.raises(ValueError, match="^Unknown tier: tier99$"):
        fx.quote(250, "EUR", "USD", "tier99")