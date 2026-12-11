"""
Lost Bitcoin — Estate Valuation Pack (watch-only).

A plain-English valuation report for an estate: given a list of
public Bitcoin addresses and a valuation date (normally the date of
death), it works out, for each address, the balance on that date and
its Canadian-dollar value that day, plus whether anything moved
after the date. It is the software form of idea #5 from the
income-ideas research (watch-only wallet monitor + estate valuation
reports) and of kit Section D's "defensible value as of the date of
death" — the record an executor hands to the estate's accountant.

Watch-only by design:
  - Inputs are public Bitcoin addresses only. Every address is
    checked with bitcoin_address_validation.validate_bitcoin_address,
    which refuses anything that looks like a seed phrase, private
    key, or password with the protective message. This module never
    asks for, accepts, or stores secrets of any kind.
  - Balances come from the public blockchain (Blockstream Esplora,
    via blockchain_provider) and prices from Coinbase/Bank of Canada
    (via historical_price). No new paid services, no new credentials.

Honesty rules (same as the kit and the guides):
  - A figure is stated only when it was actually retrieved. If the
    balance on the date or the price for the date cannot be fetched,
    that figure is omitted and the report says so plainly — never
    estimated, never guessed.
  - The pack is general information only, not legal or tax advice.
    It values what the public record shows; it does not prove
    ownership, and it does not say what the estate owes in tax.
    The estate's accountant decides that.
  - Findings use plain language. Recovery is never promised and
    never mentioned as an outcome of this report.

This module is pure logic: it stores nothing and makes no HTTP
calls of its own — the fetchers are injected (defaulting to the
real blockchain_provider / historical_price functions) so tests
can stub them. It is NOT wired into app.py. To expose it, one
route is enough, e.g. in app.py:

    from estate_valuation import build_valuation_pack, render_pack_text
    # POST /api/kit/valuation  {"addresses": [...], "valuation_date": "YYYY-MM-DD"}
    #   -> build_valuation_pack(...) and return render_pack_text(pack)

That wiring is deliberately left undone here — this build is
dev-only, nothing is deployed, nothing is live.

Future step this enables without changing this module: the
watch-only monitor. Snapshot one pack per address per month, diff
successive snapshots, and report new activity in plain English.
That is a separate build (storage + scheduling); this module is
the valuation engine it would call.
"""

from datetime import date, datetime, time, timezone

import blockchain_provider
import historical_price
from bitcoin_address_validation import validate_bitcoin_address

SATOSHIS_PER_BTC = 100_000_000
MAX_ADDRESSES = 25
GENESIS_DATE = date(2009, 1, 3)

DISCLAIMER = (
    "General information only — not legal or tax advice. This pack "
    "values what the public blockchain record shows for the addresses "
    "listed, on the date given. It does not prove who owned the coins, "
    "and it does not work out what the estate owes in tax. The estate's "
    "accountant decides that, using this pack as a record, not as a "
    "filing. Lost Bitcoin never asks for seed phrases, private keys, or "
    "wallet passwords."
)

LIMITS = [
    "Only the addresses listed were checked. Other wallets, exchanges, "
    "or devices the deceased used are not in this pack — the kit's "
    "inventory worksheet (Section A) is how an executor finds those.",
    "A balance on an address does not prove the deceased owned it, and "
    "it does not say whether the coins can be moved. Ownership and "
    "access are separate questions this pack does not answer.",
    "Prices are the published daily close for the valuation date "
    "(Coinbase BTC-USD close converted at the Bank of Canada USD/CAD "
    "rate, CoinGecko fallback). If no published price could be "
    "retrieved for that date, the Canadian-dollar figure is left out "
    "rather than estimated.",
    "If an address's history could not be read in full, its balance on "
    "the valuation date is left out rather than estimated.",
    "Coins that moved after the valuation date are flagged, but this "
    "pack does not say who moved them or why.",
]


def _parse_valuation_date(value):
    """Return a date, or raise ValueError with a plain-English reason."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("A valuation date is needed, in YYYY-MM-DD form.")
    try:
        day = datetime.strptime(value.strip(), "%Y-%m-%d").date()
    except ValueError:
        raise ValueError(
            "The valuation date must be a real date in YYYY-MM-DD form, "
            "for example 2026-01-15.") from None
    if day < GENESIS_DATE:
        raise ValueError(
            "The valuation date cannot be before 3 January 2009, when "
            "Bitcoin began.")
    if day > date.today():
        raise ValueError(
            "The valuation date cannot be in the future. For an estate, "
            "it is normally the date of death.")
    return day


def validate_inputs(addresses, valuation_date):
    """
    Clean and check the inputs. Returns (addresses, day) where
    addresses are deduplicated, validated public addresses in the
    order first given. Raises ValueError with a plain-English reason
    for anything wrong — including the protective refusal when an
    input looks like a seed phrase or private key.
    """
    if not isinstance(addresses, (list, tuple)):
        raise ValueError("Addresses must be given as a list.")
    if not addresses:
        raise ValueError(
            "At least one Bitcoin address is needed. Addresses are "
            "public — they can be listed safely, and nobody can spend "
            "from an address alone.")
    if len(addresses) > MAX_ADDRESSES:
        raise ValueError(
            f"This pack covers up to {MAX_ADDRESSES} addresses at a "
            "time. Split a longer list into more than one pack.")
    day = _parse_valuation_date(valuation_date)
    cleaned = []
    for raw in addresses:
        if not isinstance(raw, str):
            raise ValueError("Every address must be text.")
        # validate_bitcoin_address raises ValueError with the
        # protective message for seed phrases / private keys.
        validate_bitcoin_address(raw)
        address = raw.strip()
        if address not in cleaned:
            cleaned.append(address)
    return cleaned, day


def _format_btc(satoshis):
    """Satoshis -> '1.23456789 BTC' with trailing zeros trimmed."""
    btc = satoshis / SATOSHIS_PER_BTC
    text = f"{btc:.8f}".rstrip("0").rstrip(".")
    return f"{text} BTC"


def _format_cad(value):
    """A float -> '$12,345.67'."""
    return f"${value:,.2f}"


def _end_of_day_timestamp(day):
    return int(datetime.combine(day, time.max, tzinfo=timezone.utc).timestamp())


def _value_one_address(address, day, address_info_fn, balance_on_date_fn,
                       price_fn):
    """Build the per-address entry. Never raises for data problems —
    an address that cannot be read is reported as unvalued, with the
    reason stated, so the rest of the pack still builds."""
    date_iso = day.isoformat()
    entry = {
        "address": address,
        "type": None,
        "tx_count": None,
        "balance_now_btc": None,
        "balance_on_date_btc": None,
        "cad_value_on_date": None,
        "price_cad_per_btc": None,
        "price_source": None,
        "moved_after_date": None,
        "net_change_after_date_btc": None,
        "latest_activity": None,
        "notes": [],
    }
    try:
        info = address_info_fn(address)
    except blockchain_provider.BlockchainUnavailable:
        entry["notes"].append(
            "The public blockchain record for this address could not be "
            "read, so nothing is stated for it. Try again later — the "
            "figure is left out, never estimated.")
        return entry
    try:
        entry["type"] = validate_bitcoin_address(address).get("type")
    except ValueError:
        entry["type"] = None
    entry["tx_count"] = info.get("tx_count")
    entry["balance_now_btc"] = info["balance_satoshis"] / SATOSHIS_PER_BTC
    latest = info.get("latest_confirmed_timestamp")
    if latest:
        entry["latest_activity"] = datetime.fromtimestamp(
            latest, tz=timezone.utc).date().isoformat()
        entry["moved_after_date"] = latest > _end_of_day_timestamp(day)
    try:
        balance_on_date = balance_on_date_fn(address, date_iso)
    except blockchain_provider.BlockchainUnavailable:
        entry["notes"].append(
            f"The balance on {date_iso} could not be worked out — the "
            "address history could not be read in full. That figure is "
            "left out, never estimated.")
        return entry
    entry["balance_on_date_btc"] = balance_on_date / SATOSHIS_PER_BTC
    entry["net_change_after_date_btc"] = (
        info["balance_satoshis"] - balance_on_date) / SATOSHIS_PER_BTC
    if entry["moved_after_date"] is None:
        entry["moved_after_date"] = (
            entry["net_change_after_date_btc"] != 0)
    if entry["moved_after_date"]:
        entry["notes"].append(
            "The balance changed after the valuation date. The estate "
            "should ask who moved the coins and when — this pack records "
            "that it happened, not who did it.")
    price = price_fn(date_iso)
    if price is None:
        entry["notes"].append(
            f"No published Bitcoin price could be retrieved for "
            f"{date_iso}, so the Canadian-dollar value is left out "
            "rather than estimated.")
        return entry
    entry["price_cad_per_btc"] = price["cad"]
    entry["price_source"] = price.get("source")
    entry["cad_value_on_date"] = (
        balance_on_date / SATOSHIS_PER_BTC) * price["cad"]
    return entry


def build_valuation_pack(addresses, valuation_date, *,
                         address_info_fn=None,
                         balance_on_date_fn=None,
                         price_fn=None,
                         today=None):
    """
    Build an Estate Valuation Pack.

    addresses: list of public Bitcoin address strings (watch-only).
    valuation_date: "YYYY-MM-DD", normally the date of death.
    The *_fn arguments default to the real blockchain_provider /
    historical_price functions; tests pass stubs.

    Returns a dict: valuation_date, generated_on, per-address
    entries, totals, limits, disclaimer. Totals are stated only
    when every address could be valued (and, for the CAD total,
    priced); otherwise the pack says plainly that the total is
    partial and which addresses are missing from it.
    """
    cleaned, day = validate_inputs(addresses, valuation_date)
    address_info_fn = address_info_fn or blockchain_provider.fetch_address_info
    balance_on_date_fn = (
        balance_on_date_fn or blockchain_provider.fetch_balance_on_date)
    price_fn = price_fn or historical_price.price_on

    entries = [
        _value_one_address(address, day, address_info_fn,
                           balance_on_date_fn, price_fn)
        for address in cleaned
    ]

    valued = [e for e in entries if e["balance_on_date_btc"] is not None]
    priced = [e for e in entries if e["cad_value_on_date"] is not None]
    totals = {
        "addresses_checked": len(entries),
        "addresses_valued": len(valued),
        "btc_on_date": (
            sum(e["balance_on_date_btc"] for e in valued)
            if len(valued) == len(entries) else None),
        "cad_on_date": (
            sum(e["cad_value_on_date"] for e in priced)
            if len(priced) == len(entries) else None),
        "btc_now": sum(
            e["balance_now_btc"] for e in entries
            if e["balance_now_btc"] is not None),
        "fully_valued": len(valued) == len(entries),
        "fully_priced": len(priced) == len(entries),
    }

    return {
        "valuation_date": day.isoformat(),
        "generated_on": (today or date.today()).isoformat(),
        "addresses": entries,
        "totals": totals,
        "limits": list(LIMITS),
        "disclaimer": DISCLAIMER,
    }


def render_pack_text(pack):
    """Render a pack as a plain-English printable text report."""
    lines = []
    lines.append("ESTATE VALUATION PACK — Lost Bitcoin")
    lines.append("Watch-only: built from public addresses only. "
                 "No seed phrases, private keys, or passwords were "
                 "used or asked for.")
    lines.append("")
    lines.append(f"Valuation date: {pack['valuation_date']}")
    lines.append(f"Prepared: {pack['generated_on']}")
    lines.append("")
    totals = pack["totals"]
    lines.append("TOTALS")
    if totals["btc_on_date"] is not None:
        lines.append(
            f"  Total held on {pack['valuation_date']}: "
            f"{_format_btc(int(round(totals['btc_on_date'] * SATOSHIS_PER_BTC)))}")
    else:
        lines.append(
            f"  Total held on {pack['valuation_date']}: not stated — "
            f"{totals['addresses_checked'] - totals['addresses_valued']} "
            "of the addresses below could not be valued, so a total "
            "would be incomplete. See the notes on each address.")
    if totals["cad_on_date"] is not None:
        lines.append(
            f"  Total value on {pack['valuation_date']}: "
            f"{_format_cad(totals['cad_on_date'])} CAD")
    else:
        lines.append(
            f"  Total value on {pack['valuation_date']}: not stated — "
            "a Canadian-dollar price could not be retrieved for every "
            "address, so a total would be incomplete.")
    lines.append(
        f"  Total held now: "
        f"{_format_btc(int(round(totals['btc_now'] * SATOSHIS_PER_BTC)))}")
    lines.append("")
    for entry in pack["addresses"]:
        lines.append(f"ADDRESS: {entry['address']}")
        if entry["type"]:
            lines.append(f"  Type: {entry['type']}")
        if entry["tx_count"] is not None:
            lines.append(f"  Confirmed transactions: {entry['tx_count']}")
        if entry["balance_now_btc"] is not None:
            lines.append(
                "  Balance now: "
                f"{_format_btc(int(round(entry['balance_now_btc'] * SATOSHIS_PER_BTC)))}")
        if entry["balance_on_date_btc"] is not None:
            lines.append(
                f"  Balance on {pack['valuation_date']}: "
                f"{_format_btc(int(round(entry['balance_on_date_btc'] * SATOSHIS_PER_BTC)))}")
        if entry["cad_value_on_date"] is not None:
            lines.append(
                f"  Value on {pack['valuation_date']}: "
                f"{_format_cad(entry['cad_value_on_date'])} CAD "
                f"(at {_format_cad(entry['price_cad_per_btc'])} per BTC)")
            if entry["price_source"]:
                lines.append(f"  Price source: {entry['price_source']}")
        if entry["latest_activity"]:
            lines.append(
                f"  Most recent activity: {entry['latest_activity']}")
        if entry["moved_after_date"]:
            lines.append(
                "  NOTE: the balance changed after the valuation date.")
        for note in entry["notes"]:
            lines.append(f"  NOTE: {note}")
        lines.append("")
    lines.append("WHAT THIS PACK DOES NOT DO")
    for limit in pack["limits"]:
        lines.append(f"  - {limit}")
    lines.append("")
    lines.append(pack["disclaimer"])
    lines.append("")
    lines.append("Lost Bitcoin · lostbitcoin.org · Investigation and "
                 "guidance — recovery is never guaranteed.")
    return "\n".join(lines)
