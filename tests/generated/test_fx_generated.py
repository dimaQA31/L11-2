"""Згенеровані unit-тести для app/engines/fx.py.

Очікування обчислюються з констант policy, тож тести не залежать
від конкретних значень тарифів.
"""
import pytest

from app.engines import fx, policy

CURRENCIES = sorted(policy.RATES_TO_EUR)
TIERS = sorted(policy.TIERS)
TRANSFER_TYPES = sorted(policy.TRANSFER_FEES)
FROM_CUR = CURRENCIES[0]
TO_CUR = CURRENCIES[-1]


def _tier_with_spread():
    for t in TIERS:
        if policy.FX_SPREAD_PCT[t] > 0:
            return t
    pytest.skip("немає тіру з ненульовим спредом")


# ---------- mid_rate ----------

def test_mid_rate_same_currency_is_one():
    assert fx.mid_rate(FROM_CUR, FROM_CUR) == pytest.approx(1.0)


def test_mid_rate_formula():
    expected = policy.RATES_TO_EUR[FROM_CUR] / policy.RATES_TO_EUR[TO_CUR]
    assert fx.mid_rate(FROM_CUR, TO_CUR) == pytest.approx(expected)


def test_mid_rate_inverse():
    assert fx.mid_rate(FROM_CUR, TO_CUR) * fx.mid_rate(TO_CUR, FROM_CUR) == pytest.approx(1.0)


@pytest.mark.parametrize("a,b", [("XXX", None), (None, "XXX")])
def test_mid_rate_unknown_currency(a, b):
    a = a or FROM_CUR
    b = b or FROM_CUR
    with pytest.raises(ValueError, match="Unknown currency"):
        fx.mid_rate(a, b)


# ---------- quote: валідація ----------

def test_quote_unknown_tier():
    with pytest.raises(ValueError, match="Unknown tier"):
        fx.quote(100, FROM_CUR, TO_CUR, "no-such-tier")


def test_quote_unknown_currency():
    with pytest.raises(ValueError, match="Unknown currency"):
        fx.quote(100, "XXX", TO_CUR, TIERS[0])
    with pytest.raises(ValueError, match="Unknown currency"):
        fx.quote(100, FROM_CUR, "XXX", TIERS[0])


# ---------- quote: у межах ліміту ----------

@pytest.mark.parametrize("tier", TIERS)
def test_quote_within_allowance_has_no_spread(tier):
    q = fx.quote(1, FROM_CUR, TO_CUR, tier)
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[tier]
    if policy.to_eur(1, FROM_CUR) > total:
        pytest.skip("ліміт тіру менший за 1 одиницю")
    assert q.allowance_applied is True
    assert q.spread_pct == 0.0
    assert q.spread_amount == 0.0
    assert q.final_amount == pytest.approx(q.gross_amount)
    assert q.allowance_total_eur == total


def test_quote_fields_echo_inputs():
    q = fx.quote(10, FROM_CUR, TO_CUR, TIERS[0], allowance_used_eur=3.5)
    assert (q.from_currency, q.to_currency, q.amount, q.tier) == (FROM_CUR, TO_CUR, 10, TIERS[0])
    assert q.allowance_used_before_eur == 3.5
    assert q.mid_rate == pytest.approx(fx.mid_rate(FROM_CUR, TO_CUR))
    assert q.gross_amount == pytest.approx(10 * q.mid_rate)


def test_quote_exactly_at_allowance_boundary_is_within():
    tier = TIERS[0]
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[tier]
    amount_eur = policy.to_eur(1, FROM_CUR)
    used = total - amount_eur
    if used < 0:
        pytest.skip("ліміт менший за 1 одиницю")
    q = fx.quote(1, FROM_CUR, TO_CUR, tier, allowance_used_eur=used)
    assert q.allowance_applied is True
    assert q.spread_amount == 0.0


# ---------- quote: понад ліміт ----------

def test_quote_over_allowance_charges_tier_spread():
    tier = _tier_with_spread()
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[tier]
    q = fx.quote(1, FROM_CUR, TO_CUR, tier, allowance_used_eur=total + 1)
    pct = policy.FX_SPREAD_PCT[tier]
    assert q.allowance_applied is False
    assert q.spread_pct == pct
    assert q.spread_amount == pytest.approx(q.gross_amount * pct / 100)
    assert q.final_amount == pytest.approx(q.gross_amount - q.spread_amount)


def test_quote_override_applies_only_when_over_allowance():
    tier = TIERS[0]
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[tier]
    over = fx.quote(1, FROM_CUR, TO_CUR, tier, allowance_used_eur=total + 1,
                    spread_pct_override=2.5)
    assert over.spread_pct == 2.5
    assert over.spread_amount == pytest.approx(over.gross_amount * 0.025)

    if policy.to_eur(1, FROM_CUR) <= total:
        within = fx.quote(1, FROM_CUR, TO_CUR, tier, spread_pct_override=2.5)
        assert within.spread_pct == 0.0
        assert within.spread_amount == 0.0


def test_quote_override_zero_is_respected():
    tier = _tier_with_spread()
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[tier]
    q = fx.quote(1, FROM_CUR, TO_CUR, tier, allowance_used_eur=total + 1,
                 spread_pct_override=0.0)
    assert q.spread_pct == 0.0
    assert q.spread_amount == 0.0


# ---------- quote: partial_allowance ----------

def test_partial_allowance_charges_only_excess_share():
    tier = _tier_with_spread()
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[tier]
    unit_eur = policy.to_eur(1, FROM_CUR)
    amount = (total * 2) / unit_eur  # рівно половина покривається лімітом
    q = fx.quote(amount, FROM_CUR, TO_CUR, tier, partial_allowance=True)
    pct = policy.FX_SPREAD_PCT[tier]
    assert q.allowance_applied is False
    assert q.spread_amount == pytest.approx(q.gross_amount * 0.5 * pct / 100)


def test_partial_allowance_fully_used_equals_full_spread():
    tier = _tier_with_spread()
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[tier]
    q = fx.quote(5, FROM_CUR, TO_CUR, tier, allowance_used_eur=total + 100,
                 partial_allowance=True)
    full = fx.quote(5, FROM_CUR, TO_CUR, tier, allowance_used_eur=total + 100)
    assert q.spread_amount == pytest.approx(full.spread_amount)


def test_partial_allowance_flag_ignored_when_within():
    tier = TIERS[0]
    if policy.to_eur(1, FROM_CUR) > policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[tier]:
        pytest.skip("ліміт менший за 1 одиницю")
    q = fx.quote(1, FROM_CUR, TO_CUR, tier, partial_allowance=True)
    assert q.allowance_applied is True
    assert q.spread_amount == 0.0


def test_partial_allowance_zero_amount_no_division_error():
    tier = _tier_with_spread()
    total = policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[tier]
    q = fx.quote(0, FROM_CUR, TO_CUR, tier, allowance_used_eur=total + 1,
                 partial_allowance=True)
    assert q.spread_amount == 0.0
    assert q.final_amount == 0.0


# ---------- FxQuote.as_dict ----------

def test_as_dict_rounds_floats_and_keeps_strings():
    q = fx.FxQuote("A", "B", 1.123456789, 0.1234567891, "t", 0.0, 1.0, 0.0,
                   True, 1.0000004, 0.0, 1.0)
    d = q.as_dict()
    assert d["amount"] == 1.123457
    assert d["mid_rate"] == 0.123457
    assert d["from_currency"] == "A"
    assert d["allowance_applied"] is True
    assert set(d) == {
        "from_currency", "to_currency", "amount", "mid_rate", "tier",
        "spread_pct", "allowance_total_eur", "allowance_used_before_eur",
        "allowance_applied", "gross_amount", "spread_amount", "final_amount"}


# ---------- transfer_fee ----------

@pytest.mark.parametrize("ttype", TRANSFER_TYPES)
def test_transfer_fee_formula(ttype):
    flat, pct = policy.TRANSFER_FEES[ttype]
    r = fx.transfer_fee(250.0, ttype)
    assert r == {"transfer_type": ttype, "amount_eur": 250.0,
                 "flat_fee_eur": flat, "percent_fee": pct,
                 "total_fee_eur": round(flat + 250.0 * pct / 100.0, 2)}


@pytest.mark.parametrize("ttype", TRANSFER_TYPES)
def test_transfer_fee_zero_amount_is_flat_only(ttype):
    flat, _ = policy.TRANSFER_FEES[ttype]
    assert fx.transfer_fee(0, ttype)["total_fee_eur"] == round(flat, 2)


def test_transfer_fee_unknown_type():
    with pytest.raises(ValueError, match="Unknown transfer type"):
        fx.transfer_fee(100, "no-such-type")
