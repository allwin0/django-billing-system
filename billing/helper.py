def calculate_balance_denominations(balance, available_notes):

    balance = int(balance)

    result = {}

    notes = sorted(
        [int(i) for i in available_notes.keys()],
        reverse=True
    )

    for note in notes:

        available = int(available_notes[str(note)])

        if available <= 0:
            continue

        count = min(balance // note, available)

        if count > 0:

            result[note] = count

            balance -= note * count

    if balance > 0:

        return None

    return result