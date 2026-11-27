with open("2024/Day2.txt", "r") as f:
    day2Data = f.read().strip().split('\n')

def areLevelsIncreasing(report):
    levels = list(map(int, report.split()))
    return all(levels[i] < levels[i + 1] for i in range(len(levels) - 1))

def areLevelsDecreasing(report):
    levels = list(map(int, report.split()))
    return all(levels[i] > levels[i + 1] for i in range(len(levels) - 1))

def isReportSafe(report):
    if (not areLevelsIncreasing(report)) and not areLevelsDecreasing(report):
        return False
    levels = list(map(int, report.split()))
    for i in range(len(levels) - 1):
        if 1 > abs(levels[i] - levels[i + 1]) or abs(levels[i] - levels[i + 1]) > 3:
            return False
    return True

safeReports = []
for report in day2Data:
    if isReportSafe(report):
        safeReports.append(report)

print("Number of safe reports:", len(safeReports))

# Number of safe reports: 326 GOOD!
