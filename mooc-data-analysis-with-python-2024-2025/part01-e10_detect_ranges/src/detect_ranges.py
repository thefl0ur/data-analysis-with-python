#!/usr/bin/env python3

def detect_ranges(L):
    data = sorted(L)
    ranges = []
    current_range = [data[0]]
    for i, value in enumerate(data[1:], 1):
        current_range = current_range or [value]

        if i < len(data) and value == (current_range[-1] + 1):
            current_range.append(data[i])
        else:
            if len(current_range) == 1:
                ranges.append(current_range[0])
            else:
                ranges.append((current_range[0], current_range[-1] + 1,))

            current_range = [data[i]]

    if len(current_range) == 1:
        ranges.append(current_range[0])
    else:
        ranges.append((current_range[0], current_range[-1] + 1,))

    print(ranges)
    return ranges

def main():
    ...

if __name__ == "__main__":
    main()
