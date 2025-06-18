#!/usr/bin/env python3

def _merge(stack, l1, l2):
    if not l1:
        stack.extend(l2)
        return stack
    if not l2:
        stack.extend(l1)
        return stack

    if l1[0] <=l2[0]:
        stack.append(l1[0])
        return _merge(stack, l1[1:], l2)
    else:
        stack.append(l2[0])
        return _merge(stack, l1, l2[1:])

def merge(L1, L2):
    return _merge([], L1, L2)

def main():
    pass

if __name__ == "__main__":
    main()
