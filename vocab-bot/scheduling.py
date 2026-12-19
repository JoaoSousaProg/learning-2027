
def next_interval(interval,correct):
    if correct:
        return interval*2
    else:
        return max(1, interval // 2)