def read_rows(lines):
    header = None
    rows = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        fields = [field.strip() for field in line.split(",")]
        if header is None:
            header = fields
            continue
        if len(fields) != len(header):
            continue
        row = {}
        for i in range(len(header)):
            row[header[i]] = fields[i]
        rows.append(row)
    return rows


def count_types(rows):
    counts = {}
    for row in rows:
        kind = row["тип"]
        counts[kind] = counts.get(kind, 0) + 1
    return counts


def total_minutes(rows, kind):
    total = 0.0
    for row in rows:
        if row["тип"] != kind:
            continue
        try:
            total += float(row["минуты"].replace(",", "."))
        except ValueError:
            continue
    return round(total, 1)


def to_csv(counts):
    text = "тип,количество\n"
    for kind in sorted(counts):
        text += f"{kind},{counts[kind]}\n"
    return text