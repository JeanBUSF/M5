# Module 5 Assignment: Loops and Repetition in Business Applications
# QuickMart Sales Analysis

print("=" * 60)
print("QUICKMART SALES ANALYSIS")
print("=" * 60)

# Sales data (in thousands)
sales_data = {
    "Downtown": [120.5,115.8,131.2,140.5,150.2,160.1,155.3,148.9,152.5,160.8,165.2,180.3],
    "Suburb Mall": [85.6,90.2,93.5,100.8,110.5,115.7,120.2,118.5,125.6,130.2,140.8,155.5],
    "Westside": [95.2,88.7,92.3,100.5,105.8,110.2,115.7,120.5,125.8,130.2,135.5,145.8],
    "University": [55.3,60.2,65.8,70.5,65.2,50.1,45.2,55.8,80.5,85.9,90.2,95.3]
}

locations = list(sales_data.keys())

months = ["January","February","March","April","May","June",
          "July","August","September","October","November","December"]

# 1. Monthly totals (nested for loops)
monthly_totals = []

for i in range(12):
    total = 0
    for store in locations:
        total += sales_data[store][i]
    monthly_totals.append(total)

# 2. Best and worst months
highest_month_index = 0
lowest_month_index = 0
highest_sales = 0
lowest_sales = float('inf')

for i in range(len(monthly_totals)):
    if monthly_totals[i] > highest_sales:
        highest_sales = monthly_totals[i]
        highest_month_index = i

    if monthly_totals[i] < lowest_sales:
        lowest_sales = monthly_totals[i]
        lowest_month_index = i

# 3. Average monthly sales
total_sum = 0
for value in monthly_totals:
    total_sum += value

average_monthly_sales = total_sum / len(monthly_totals)

# 4. Best performing store
best_store = ""
best_store_sales = 0

for store in locations:
    store_total = sum(sales_data[store])
    if store_total > best_store_sales:
        best_store_sales = store_total
        best_store = store

# 5. Performance report (while loop)
performance_report = []

i = 0
while i < len(monthly_totals):

    if monthly_totals[i] >= average_monthly_sales:
        status = "Above Average"
    else:
        status = "Below Average"

    performance_report.append(
        f"{months[i]}: ${monthly_totals[i]:.1f} - {status}"
    )
i = 1

# 6. Longest growth streak (bonus)
longest_growth_streak = 1
growth_streak_start = 0

current_streak = 1
start_index = 0

for i in range(1, len(monthly_totals)):
    if monthly_totals[i] > monthly_totals[i-1]:
        current_streak += 1
    else:
        if current_streak > longest_growth_streak:
            longest_growth_streak = current_streak
            growth_streak_start = start_index
        current_streak = 1
        start_index = i

# final check
if current_streak > longest_growth_streak:
    longest_growth_streak = current_streak
    growth_streak_start = start_index

# FINAL SUMMARY
print("\n" + "=" * 60)
print("QUICKMART SALES ANALYSIS SUMMARY")
print("=" * 60)

print(f"Best Month: {months[highest_month_index]} - ${highest_sales:.1f}")
print(f"Worst Month: {months[lowest_month_index]} - ${lowest_sales:.1f}")
print(f"Average Monthly Sales: ${average_monthly_sales:.1f}")
print(f"Best Performing Store: {best_store} - ${best_store_sales:.1f}")
print(f"Longest Growth Streak: {longest_growth_streak} months starting in {months[growth_streak_start]}")
