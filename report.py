"""
report.py
This file creates the productivity report using Pandas
and the charts using Matplotlib.
"""

import os

try:
    import pandas as pd
except ImportError:
    pd = None

try:
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MaxNLocator
except ImportError:
    plt = None
    MaxNLocator = None


def show_report(tasks):
    """Show total, completed, pending and category-wise task details."""
    if pd is None:
        print("Pandas is not installed. Please run: pip install -r requirements.txt")
        return

    if len(tasks) == 0:
        print("\nNo tasks found. Please add a task first.")
        return

    df = pd.DataFrame(tasks)

    total = len(df)
    completed = int((df["status"] == "Completed").sum())
    pending = int((df["status"] == "Pending").sum())
    in_progress = int((df["status"] == "In Progress").sum())
    completion = round(completed / total * 100)

    print("\n========= PRODUCTIVITY REPORT =========")
    print()
    print(f"{'Total Tasks':<20}: {total}")
    print(f"{'Completed Tasks':<20}: {completed}")
    print(f"{'Pending Tasks':<20}: {pending}")
    print(f"{'In Progress':<20}: {in_progress}")
    print()
    print(f"{'Completion Rate':<20}: {completion}%")

    print("\nCategory-wise Tasks:")
    category_counts = df["category"].value_counts()
    for category, count in category_counts.items():
        print(f"{category:<20}: {count}")

    print("\nPriority-wise Tasks:")
    for priority in ["High", "Medium", "Low"]:
        count = int((df["priority"] == priority).sum())
        print(f"{priority:<20}: {count}")

    print("\n=======================================")


def generate_charts(tasks):
    """Create four charts and save them in the charts folder."""
    if pd is None:
        print("Pandas is not installed. Please run: pip install -r requirements.txt")
        return

    if plt is None:
        print("Matplotlib is not installed. Please run: pip install -r requirements.txt")
        return

    if len(tasks) == 0:
        print("\nNo tasks found. Please add a task first.")
        return

    os.makedirs("charts", exist_ok=True)
    df = pd.DataFrame(tasks)

    # 1. Pie chart: completed vs pending vs in progress
    statuses = ["Completed", "Pending", "In Progress"]
    status_colors = ["#66bb6a", "#ffa726", "#42a5f5"]
    labels = []
    sizes = []
    colors = []

    for i in range(len(statuses)):
        count = int((df["status"] == statuses[i]).sum())
        if count > 0:
            labels.append(statuses[i])
            sizes.append(count)
            colors.append(status_colors[i])

    plt.figure(figsize=(6, 5))
    plt.pie(sizes, labels=labels, colors=colors, autopct="%1.0f%%", startangle=90)
    plt.title("Task Status Overview")
    plt.tight_layout()
    plt.savefig("charts/completed_vs_pending.png", dpi=120)
    plt.close()
    print("Saved: charts/completed_vs_pending.png")

    # 2. Bar chart: tasks in each category
    category_counts = df["category"].value_counts()

    plt.figure(figsize=(7, 5))
    plt.bar(category_counts.index, category_counts.values, color="#4C72B0")
    plt.title("Tasks in Different Categories")
    plt.xlabel("Category")
    plt.ylabel("Number of Tasks")
    plt.gca().yaxis.set_major_locator(MaxNLocator(integer=True))
    plt.tight_layout()
    plt.savefig("charts/category_tasks.png", dpi=120)
    plt.close()
    print("Saved: charts/category_tasks.png")

    # 3. Bar chart: high, medium and low priority tasks
    priorities = ["High", "Medium", "Low"]
    priority_counts = [int((df["priority"] == priority).sum()) for priority in priorities]

    plt.figure(figsize=(6, 5))
    plt.bar(priorities, priority_counts, color=["#e57373", "#ffb74d", "#81c784"])
    plt.title("Tasks by Priority")
    plt.xlabel("Priority")
    plt.ylabel("Number of Tasks")
    plt.gca().yaxis.set_major_locator(MaxNLocator(integer=True))
    plt.tight_layout()
    plt.savefig("charts/priority_tasks.png", dpi=120)
    plt.close()
    print("Saved: charts/priority_tasks.png")

    # 4. Line chart: tasks completed over time
    completed_df = df[df["status"] == "Completed"].copy()

    if len(completed_df) > 0:
        completed_df["completed_date"] = pd.to_datetime(
            completed_df["completed_date"], format="%d-%m-%Y", errors="coerce"
        )
        completed_df = completed_df.dropna(subset=["completed_date"])

    if len(completed_df) > 0:
        daily = completed_df.groupby("completed_date").size()
        cumulative = daily.cumsum()
        dates = cumulative.index.strftime("%d-%m-%Y")

        plt.figure(figsize=(7, 5))
        plt.plot(dates, cumulative.values, marker="o", color="#4C72B0")
        plt.title("Task Completion Over Time")
        plt.xlabel("Date")
        plt.ylabel("Total Completed Tasks")
        plt.gca().yaxis.set_major_locator(MaxNLocator(integer=True))
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.savefig("charts/completion_over_time.png", dpi=120)
        plt.close()
        print("Saved: charts/completion_over_time.png")
    else:
        print("Not enough completed tasks with dates to draw the line chart.")

    print("\nAll charts are saved in the charts folder.")
