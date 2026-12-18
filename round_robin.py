# # RR scheduling

import matplotlib.pyplot as plt


def findWaitingTime(processes, n, bt, at, wt, tat, completion, quantum):
    rem_bt = bt.copy()
    gantt = []
    t = 0
    completed = 0

    while completed < n:
        progress_made = False

        for i in range(n):
            if rem_bt[i] > 0 and at[i] <= t:
                progress_made = True

                if rem_bt[i] > quantum:
                    start = t
                    t += quantum
                    rem_bt[i] -= quantum
                    gantt.append((processes[i], start, t))
                else:
                    start = t
                    t += rem_bt[i]
                    rem_bt[i] = 0
                    gantt.append((processes[i], start, t))
                    completion[i] = t
                    tat[i] = completion[i] - at[i]
                    wt[i] = tat[i] - bt[i]
                    completed += 1

        if not progress_made:
            future_arrivals = [at[i] for i in range(n) if rem_bt[i] > 0]
            if future_arrivals:
                t = max(t, min(future_arrivals))

    return gantt


def findavgTime(processes, n, bt, at, quantum):
    if n == 0:
        print("No processes to schedule.")
        return
    if quantum <= 0:
        raise ValueError("Time quantum must be greater than zero.")
    if any(burst < 0 for burst in bt):
        raise ValueError("Burst times cannot be negative.")
    if any(arrival < 0 for arrival in at):
        raise ValueError("Arrival times cannot be negative.")

    wt = [0] * n
    tat = [0] * n
    completion = [0] * n

    gantt = findWaitingTime(
        processes, n, bt, at, wt, tat, completion, quantum
    )

    print("Processes    Arrival Time    Burst Time    Waiting Time    "
          "Turn-Around Time    Completion Time")
    total_wt = 0
    total_tat = 0

    table_rows = []
    for i in range(n):
        total_wt += wt[i]
        total_tat += tat[i]
        table_rows.append([
            processes[i],
            at[i],
            bt[i],
            wt[i],
            tat[i],
            completion[i],
        ])
        print(
            f" {processes[i]}\t\t {at[i]}\t\t {bt[i]}"
            f"\t\t {wt[i]}\t\t {tat[i]}\t\t {completion[i]}"
        )

    average_wt = total_wt / n
    average_tat = total_tat / n
    print(f"\nAverage waiting time = {average_wt:.5f}")
    print(f"Average turn around time = {average_tat:.5f}")

    showScheduleTable(table_rows, gantt, average_wt, average_tat)


def showScheduleTable(table_rows, gantt, average_wt, average_tat):
    figure, (table_axis, gantt_axis) = plt.subplots(
        2, 1, figsize=(12, 7),
        gridspec_kw={"height_ratios": [2, 1]},
    )

    table_axis.axis("off")
    table = table_axis.table(
        cellText=table_rows,
        colLabels=[
            "Process",
            "Arrival",
            "Burst",
            "Waiting",
            "Turn-Around",
            "Completion",
        ],
        loc="center",
        cellLoc="center",
    )
    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1, 1.5)
    table_axis.set_title(
        f"Round Robin Scheduling  |  Average Waiting: {average_wt:.5f}"
        f"  |  Average Turn-Around: {average_tat:.5f}"
    )

    colors = {}
    for process, start, end in gantt:
        if process not in colors:
            colors[process] = (0.2 + 0.1 * len(colors),
                               0.5,
                               0.7)
        gantt_axis.barh(
            str(process),
            end - start,
            left=start,
            height=0.6,
            color=colors[process],
            edgecolor="black",
        )
        gantt_axis.text(
            (start + end) / 2,
            str(process),
            f"P{process}",
            ha="center",
            va="center",
        )

    gantt_axis.set_xlabel("Time")
    gantt_axis.set_ylabel("Process")
    gantt_axis.set_title("Execution Timeline")
    gantt_axis.grid(axis="x", linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.show()


# Driver code
if __name__ == "__main__":
    # Process identifiers
    proc = [1, 2, 3]
    n = len(proc)

    # Burst and arrival times
    burst_time = [10, 5, 8]
    arrival_time = [0, 1, 2]

    # Time quantum
    quantum = 2
    findavgTime(proc, n, burst_time, arrival_time, quantum)

