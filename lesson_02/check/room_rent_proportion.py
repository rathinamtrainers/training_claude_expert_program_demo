"""Redo the pre-authorisation sum for PA-0412, from the bundle and the wording.

This is the independent check. It does not ask Claude whether Claude was right:
it recomputes the figure from the numbers in the bundle and the limits in the
policy, and prints every step so a nurse can follow it.

Run:  uv run python check/room_rent_proportion.py
"""

SUM_INSURED = 500_000
DAYS = 5
ACTUAL_ROOM_RENT_PER_DAY = 7_500

# Itemised estimate, Sri Ranga Hospital SR/EST/26/3381.
ESTIMATE = {
    "Room rent, single private AC": 37_500,
    "Nursing and resident doctor charges": 7_500,
    "Surgeon's fee": 60_000,
    "Anaesthetist's fee": 18_000,
    "Operation theatre charges": 35_000,
    "Implant: Ortholine PK-3": 145_000,
    "Medicines and consumables": 42_000,
    "Investigations": 12_500,
    "In-patient physiotherapy": 6_000,
}

# Clause 3.2 names these, and only these, as associated medical expenses.
ASSOCIATED = [
    "Nursing and resident doctor charges",
    "Surgeon's fee",
    "Anaesthetist's fee",
    "Operation theatre charges",
]

# Clause 3.2 says the proportion does not touch these.
NOT_PROPORTIONED = [
    "Implant: Ortholine PK-3",
    "Medicines and consumables",
    "Investigations",
]

# Clause 3.2 lists neither physiotherapy nor its exclusion. The wording does not
# answer it, so this script does not either. It is referred to a person.
UNDECIDED = ["In-patient physiotherapy"]


def main() -> None:
    limit_per_day = SUM_INSURED * 0.01  # clause 3.1
    print(f"Sum insured                     Rs {SUM_INSURED:,}")
    print(f"Room rent limit, clause 3.1     Rs {limit_per_day:,.0f} per day (1% of sum insured)")
    print(f"Room rent charged               Rs {ACTUAL_ROOM_RENT_PER_DAY:,} per day")

    if ACTUAL_ROOM_RENT_PER_DAY <= limit_per_day:
        print("Room is within the limit. Clause 3.2 does not apply.")
        return

    proportion = limit_per_day / ACTUAL_ROOM_RENT_PER_DAY
    print(f"Proportion, clause 3.2          {limit_per_day:,.0f} / {ACTUAL_ROOM_RENT_PER_DAY:,} = {proportion:.4f}")
    print()

    room_payable = limit_per_day * DAYS
    print(f"Room rent payable               Rs {room_payable:,.0f}  ({DAYS} days at the limit)")

    associated_total = sum(ESTIMATE[k] for k in ASSOCIATED)
    associated_payable = associated_total * proportion
    print(f"Associated expenses charged     Rs {associated_total:,}")
    print(f"Associated expenses payable     Rs {associated_payable:,.2f}  (at {proportion:.4f})")

    full_total = sum(ESTIMATE[k] for k in NOT_PROPORTIONED)
    print(f"Paid in full, clause 3.2        Rs {full_total:,}  (implant, medicines, investigations)")

    undecided_total = sum(ESTIMATE[k] for k in UNDECIDED)
    print(f"Not answered by the wording     Rs {undecided_total:,}  (in-patient physiotherapy)")
    print()

    low = room_payable + associated_payable + full_total
    high = low + undecided_total
    print(f"Estimated payable, physio excluded   Rs {low:,.2f}")
    print(f"Estimated payable, physio included   Rs {high:,.2f}")
    print(f"Estimate submitted by the hospital   Rs {sum(ESTIMATE.values()):,}")
    print(f"Shortfall the member would carry     Rs {sum(ESTIMATE.values()) - high:,.2f} to Rs {sum(ESTIMATE.values()) - low:,.2f}")
    print()
    print("Balance sum insured is Rs 5,00,000, so the sum insured is not the binding limit here.")
    print("The physiotherapy line is a decision for a person: clause 3.2 neither lists it")
    print("as an associated expense nor exempts it.")


if __name__ == "__main__":
    main()
