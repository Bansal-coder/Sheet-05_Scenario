marks = list(map(int, input().split()))
passed = 0
failed = 0
for mark in marks:
    if mark >= 35:
        passed = passed + 1
    else:
        failed = failed + 1
print("Passed: ", passed)
print("Failed: ", failed)

