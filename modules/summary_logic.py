def summarize_person(transactions: list[dict]) -> dict:
    """
    Input: list of rows for one person, each row has amount.
    Positive amount = money paid to them
    Negative amount = deduction
    """
    total_paid = sum(t["amount"] for t in transactions if t["amount"] > 0)
    total_deducted = sum(abs(t["amount"]) for t in transactions if t["amount"] < 0)
    balance = total_paid - total_deducted
    return {
        "total_paid": total_paid,
        "total_deducted": total_deducted,
        "balance": balance
    }

def summarize_all(all_transactions: list[dict]) -> dict:
    """
    Group by person_name and run summarize_person.
    Returns: { person_name: {total_paid, total_deducted, balance} }
    """
    bucket = {}
    for tx in all_transactions:
        person = tx["person_name"]
        bucket.setdefault(person, []).append(tx)

    summary = {}
    for person, txs in bucket.items():
        summary[person] = summarize_person(txs)
    return summary
