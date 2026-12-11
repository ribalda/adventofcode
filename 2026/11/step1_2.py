import sys


def validate_cond(cond, acc):
    _, g_s, a = cond.split()
    a = int(a)
    if g_s == "<":
        return acc < a
    return acc > a


def execute_one_val(op, acc):
    _, _, a, plus_minus, b = op.split()
    if plus_minus == "+":
        new_acc = acc + int(b)
    else:
        new_acc = int(a) - acc

    return new_acc


def execute_op(op, acc):
    if " if " in op:
        op, cond = op.split(" if ")
        if not validate_cond(cond, acc):
            return acc
    return execute_one_val(op, acc)


def run_prog(ops, acc):
    for op in ops:
        acc = execute_op(op, acc)
    return acc


def reverse_op(op_orig, acc):
    op = op_orig
    cond = None
    if " if " in op:
        op, cond = op.split(" if ")
    _, _, a, plus_minus, b = op.split()
    if plus_minus == "+":
        old_acc = acc - int(b)
    else:
        old_acc = int(a) - acc

    if cond == None:
        return set((old_acc,))

    out = set()

    if not validate_cond(cond, acc):
        out.add(acc)
    if validate_cond(cond, old_acc):
        out.add(old_acc)
    # if len(out) == 0:
    #    print(acc, op_orig)
    #    print("Error")

    return out


def reverse_prog(ops, accs):
    for idx, op in enumerate(ops[::-1]):
        print(idx, len(ops), len(accs), op)
        out_accs = set()
        for acc in accs:
            out_accs |= reverse_op(op, acc)
        accs = out_accs
    print(accs)
    return accs


def execute_op_range(op, r):
    start = execute_one_val(op, r[0])
    end = execute_one_val(op, r[-1])
    if end > start:
        return range(start, end + 1)
    return range(end, start + 1)


def execute_range(op, r):

    if " if " in op:
        op, cond = op.split(" if ")
    else:
        return [execute_op_range(op, r)]

    _, g_s, a = cond.split()

    out = list()
    a = int(a)
    if g_s == "<":
        if a - 1 in r:
            out.append(execute_op_range(op, range(r[0], a)))
            out.append(range(a, r[-1] + 1))
        elif r[-1] < a:
            out.append(execute_op_range(op, r))
        else:
            out.append(r)
        return out
    if a + 1 in r:
        out.append(range(r[0], a + 1))
        out.append(execute_op_range(op, range(a + 1, r[-1] + 1)))
    elif r[0] > a:
        out.append(execute_op_range(op, r))
    else:
        out.append(r)
    return out


def run_prog_ranges(ops, end_val):
    rs_n = {range(-1_000_000_000_000_000, 1_000_000_000_000_000): 1}
    for idx, op in enumerate(ops):
        print(idx, len(ops), len(rs_n), op)
        out_r = dict()
        for rs in rs_n:
            if len(rs) == 0:
                continue
            op_out = execute_range(op, rs)
            for o in op_out:
                if o in out_r:
                    out_r[o] += rs_n[rs]
                else:
                    out_r[o] = rs_n[rs]
        rs_n = out_r

    out = 0
    for r in rs_n:
        if end_val in r:
            out += rs_n[r]
    return out


ops = [op.strip() for op in sys.stdin.readlines()]

print("Part 1:", run_prog(ops, 2026))
print("Part 2 fast:", run_prog_ranges(ops, 2026))
print("Part 2:", len(reverse_prog(ops, set((2026,)))))
