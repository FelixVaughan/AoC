def is_safe(report):
    diffs = [b - a for a, b in zip(report, report[1:])]
    if all(d > 0 for d in diffs) or all(d < 0 for d in diffs):
        return all(1 <= abs(d) <= 3 for d in diffs)
    return False

def is_safe_with_dampener(report):
    if is_safe(report):
        return True
    for i in range(len(report)):
        modified = report[:i] + report[i+1:]
        if is_safe(modified):
            return True
    return False

def count_safe_reports(text, dampener=False):
    lines = text.strip().splitlines()
    count = 0
    for line in lines:
        report = list(map(int, line.strip().split()))
        if dampener:
            if is_safe_with_dampener(report):
                count += 1
        else:
            if is_safe(report):
                count += 1
    return count

with open("input.txt") as f:
    data = f.read()

print("Safe reports (Part 1):", count_safe_reports(data))
print("Safe reports (Part 2 with dampener):", count_safe_reports(data, dampener=True))
