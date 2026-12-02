SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]

def make_staff():
    return [s[:] for s in SAMPLE_STAFF]

def format_staff(s):
    return f"{s[0]} | {s[1]} | {s[2]} triệu"

def parse_positive(text, message):
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)

def find_staff(staff, code):
    code = code.strip().upper()

    for person in staff:
        if person[0].upper() == code:
            return person

    return None

def add_sales(staff, code, amount_text):
    code = code.strip().upper()
    person = find_staff(staff, code)

    if person is None:
        raise ValueError(f"Không có nhân viên {code}")

    amount = parse_positive(amount_text, "Doanh số phải là số nguyên dương")

    person[2] += amount
    return person

def remove_staff(staff, code):
    code = code.strip().upper()
    person = find_staff(staff, code)

    if person is None:
        raise ValueError(f"Không có nhân viên {code}")

    staff.remove(person)
    return person

def ranking(staff):
    return sorted(staff, key=lambda person: person[2], reverse=True)

def best_and_worst(staff):
    if not staff:
        return None, None

    best = staff[0]
    worst = staff[0]

    for person in staff[1:]:
        if person[2] > best[2]:
            best = person

        if person[2] < worst[2]:
            worst = person

    return best, worst

def count_kpi(staff, threshold_text):
    threshold = parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")

    count = 0

    for person in staff:
        if person[2] >= threshold:
            count += 1

    return count

def average_sales(staff):
    if not staff:
        return None

    total = 0

    for person in staff:
        total += person[2]

    return total / len(staff)