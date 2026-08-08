import pandas as pd
import numpy as np


# ============================================================
# STEP 1: LOAD DATASET
# ============================================================

df = pd.read_csv("hotel_bookings_data.csv")

print("=" * 60)
print("HOTEL BOOKING DATASET - INITIAL ANALYSIS")
print("=" * 60)

print("\nDataset Shape:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])


# ============================================================
# STEP 2: COLUMN INFORMATION
# ============================================================

print("\n" + "=" * 60)
print("COLUMN INFORMATION")
print("=" * 60)

df.info()


# ============================================================
# STEP 3: MISSING VALUES
# ============================================================

print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)

missing_values = df.isnull().sum()

print(missing_values[missing_values > 0])


# ============================================================
# STEP 4: DUPLICATE ROWS
# ============================================================

print("\n" + "=" * 60)
print("DUPLICATE ROWS")
print("=" * 60)

duplicates = df.duplicated().sum()

print("Number of duplicate rows:", duplicates)


# ============================================================
# STEP 5: HOTEL TYPES
# ============================================================

print("\n" + "=" * 60)
print("HOTEL TYPES")
print("=" * 60)

print(df["hotel"].value_counts())


# ============================================================
# STEP 6: CANCELLATION STATUS
# ============================================================

print("\n" + "=" * 60)
print("CANCELLATION STATUS")
print("=" * 60)

print(df["is_canceled"].value_counts())


# ============================================================
# STEP 7: MEAL TYPES
# ============================================================

print("\n" + "=" * 60)
print("MEAL TYPES")
print("=" * 60)

print(df["meal"].value_counts())


# ============================================================
# STEP 8: ARRIVAL YEARS
# ============================================================

print("\n" + "=" * 60)
print("ARRIVAL YEARS")
print("=" * 60)

print(df["arrival_date_year"].value_counts().sort_index())


# ============================================================
# STEP 9: DATA CLEANING
# ============================================================

print("\n" + "=" * 60)
print("DATA CLEANING")
print("=" * 60)

# Store original number of rows
original_rows = len(df)


# ------------------------------------------------------------
# 9.1 Missing children
# ------------------------------------------------------------

df["children"] = df["children"].fillna(0)

print("\nMissing children after cleaning:")
print(df["children"].isnull().sum())


# ------------------------------------------------------------
# 9.2 Missing city
# ------------------------------------------------------------

df["city"] = df["city"].fillna("Unknown")

print("Missing city after cleaning:")
print(df["city"].isnull().sum())


# ------------------------------------------------------------
# 9.3 Missing agent
# ------------------------------------------------------------

df["agent"] = df["agent"].fillna(0)

print("Missing agent after cleaning:")
print(df["agent"].isnull().sum())


# ------------------------------------------------------------
# 9.4 Missing company
# ------------------------------------------------------------

df["company"] = df["company"].fillna(0)

print("Missing company after cleaning:")
print(df["company"].isnull().sum())


# ------------------------------------------------------------
# 9.5 Undefined meal
# ------------------------------------------------------------

df["meal"] = df["meal"].replace("Undefined", "No Meal")

print("\nMeal values after cleaning:")
print(df["meal"].value_counts())


# ------------------------------------------------------------
# 9.6 Remove duplicate rows
# ------------------------------------------------------------

before_duplicates = len(df)

df = df.drop_duplicates()

duplicates_removed = before_duplicates - len(df)

print("\nDuplicate rows removed:", duplicates_removed)


# ============================================================
# STEP 10: FEATURE ENGINEERING
# ============================================================

print("\n" + "=" * 60)
print("FEATURE ENGINEERING")
print("=" * 60)


# Total stay duration
df["total_stay_nights"] = (
    df["stays_in_weekend_nights"]
    + df["stays_in_weekdays_nights"]
)

print("\nCreated: total_stay_nights")


# Total guests
df["total_guests"] = (
    df["adults"]
    + df["children"]
    + df["babies"]
)

print("Created: total_guests")


# ============================================================
# STEP 11: CHECK ANOMALOUS BOOKINGS
# ============================================================

print("\n" + "=" * 60)
print("INVALID / ANOMALOUS BOOKINGS")
print("=" * 60)


# Negative ADR
negative_adr = (df["adr"] < 0).sum()

print("\nNegative ADR records:", negative_adr)


# Zero guests
zero_guest_bookings = (df["total_guests"] == 0).sum()

print("Zero-guest bookings:", zero_guest_bookings)


# Extreme ADR
extreme_adr = (df["adr"] > 1000).sum()

print("ADR above 1000:", extreme_adr)


# ============================================================
# STEP 12: REMOVE INVALID RECORDS
# ============================================================

# Remove negative ADR
df = df[df["adr"] >= 0]

# Remove bookings where there are no guests
df = df[df["total_guests"] > 0]


# ============================================================
# STEP 13: FINAL CLEAN DATASET
# ============================================================

print("\n" + "=" * 60)
print("FINAL CLEAN DATASET")
print("=" * 60)

print("\nOriginal rows:", original_rows)
print("Cleaned rows:", len(df))
print("Rows removed:", original_rows - len(df))

print("\nFinal shape:")
print(df.shape)


# ============================================================
# STEP 14: CHECK REMAINING MISSING VALUES
# ============================================================

print("\n" + "=" * 60)
print("REMAINING MISSING VALUES")
print("=" * 60)

remaining_missing = df.isnull().sum()

print(remaining_missing[remaining_missing > 0])


# ============================================================
# STEP 15: FINAL HOTEL COUNTS
# ============================================================

print("\n" + "=" * 60)
print("FINAL HOTEL COUNTS")
print("=" * 60)

print(df["hotel"].value_counts())


# ============================================================
# STEP 16: FINAL CANCELLATION COUNTS
# ============================================================

print("\n" + "=" * 60)
print("FINAL CANCELLATION COUNTS")
print("=" * 60)

print(df["is_canceled"].value_counts())


print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED SUCCESSFULLY")
print("=" * 60)
# ============================================================
# STEP 17: HOTEL BOOKING SHARE
# ============================================================

import matplotlib.pyplot as plt
import seaborn as sns


print("\n" + "=" * 60)
print("HOTEL BOOKING SHARE")
print("=" * 60)


# Count bookings by hotel type
hotel_bookings = df["hotel"].value_counts()

print("\nBooking count:")
print(hotel_bookings)


# Calculate percentage
hotel_percentage = (
    df["hotel"]
    .value_counts(normalize=True)
    .mul(100)
)

print("\nBooking percentage:")
print(hotel_percentage.round(2))


# ============================================================
# BAR CHART
# ============================================================

plt.figure(figsize=(8, 5))

ax = sns.barplot(
    x=hotel_percentage.index,
    y=hotel_percentage.values,
    hue=hotel_percentage.index,
    legend=False
)

plt.title("Booking Share by Hotel Type")
plt.xlabel("Hotel Type")
plt.ylabel("Share of Bookings (%)")


# Display percentage on top of bars
for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.1f%%",
        padding=3
    )


plt.tight_layout()

# Save chart
plt.savefig(
    "hotel_booking_share.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ============================================================
# BUSINESS INSIGHT
# ============================================================

most_booked_hotel = hotel_percentage.idxmax()
most_booked_percentage = hotel_percentage.max()

print("\nBusiness Insight:")
print(
    f"{most_booked_hotel} is the most frequently booked hotel type, "
    f"accounting for approximately {most_booked_percentage:.1f}% "
    f"of cleaned bookings."
)
# ============================================================
# STEP 18: MONTHLY BOOKING ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("MONTHLY BOOKING ANALYSIS")
print("=" * 60)


# Define correct month order
month_order = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]


# Count bookings by month and hotel type
monthly_bookings = (
    df.groupby(
        ["arrival_date_month", "hotel"],
        observed=True
    )
    .size()
    .reset_index(name="bookings")
)


# Convert month into ordered categorical data
monthly_bookings["arrival_date_month"] = pd.Categorical(
    monthly_bookings["arrival_date_month"],
    categories=month_order,
    ordered=True
)


# Sort by month
monthly_bookings = monthly_bookings.sort_values(
    "arrival_date_month"
)


print("\nMonthly bookings:")
print(monthly_bookings)


# ============================================================
# MONTHLY BOOKING CHART
# ============================================================

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=monthly_bookings,
    x="arrival_date_month",
    y="bookings",
    hue="hotel",
    marker="o"
)

plt.title("Monthly Bookings by Hotel Type")
plt.xlabel("Arrival Month")
plt.ylabel("Number of Bookings")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "monthly_bookings_by_hotel.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ============================================================
# TOTAL MONTHLY BOOKINGS
# ============================================================

monthly_total = (
    df.groupby(
        "arrival_date_month",
        observed=True
    )
    .size()
    .reindex(month_order)
)


print("\nTotal bookings by month:")
print(monthly_total)


# ============================================================
# BUSIEST AND QUIETEST MONTH
# ============================================================

busiest_month = monthly_total.idxmax()
busiest_bookings = monthly_total.max()

quietest_month = monthly_total.idxmin()
quietest_bookings = monthly_total.min()


print("\n" + "=" * 60)
print("SEASONALITY INSIGHTS")
print("=" * 60)

print(
    f"\nBusiest month: {busiest_month} "
    f"({busiest_bookings:,} bookings)"
)

print(
    f"Quietest month: {quietest_month} "
    f"({quietest_bookings:,} bookings)"
)
# ============================================================
# STEP 19: CANCELLATION RATE BY HOTEL TYPE
# ============================================================

print("\n" + "=" * 60)
print("CANCELLATION RATE BY HOTEL TYPE")
print("=" * 60)


# Calculate cancellation rate
cancellation_rate = (
    df.groupby("hotel")["is_canceled"]
    .mean()
    .mul(100)
)


print("\nCancellation rate:")
print(cancellation_rate.round(2))


# ============================================================
# CANCELLATION RATE BAR CHART
# ============================================================

plt.figure(figsize=(8, 5))

ax = sns.barplot(
    x=cancellation_rate.index,
    y=cancellation_rate.values,
    hue=cancellation_rate.index,
    legend=False
)

plt.title("Cancellation Rate by Hotel Type")
plt.xlabel("Hotel Type")
plt.ylabel("Cancellation Rate (%)")


# Display percentage on bars
for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.1f%%",
        padding=3
    )


plt.tight_layout()

plt.savefig(
    "cancellation_rate_by_hotel.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ============================================================
# BUSINESS INSIGHT
# ============================================================

highest_cancellation_hotel = cancellation_rate.idxmax()
highest_cancellation_rate = cancellation_rate.max()

lowest_cancellation_hotel = cancellation_rate.idxmin()
lowest_cancellation_rate = cancellation_rate.min()


print("\nBusiness Insight:")

print(
    f"{highest_cancellation_hotel} has the higher cancellation rate "
    f"at approximately {highest_cancellation_rate:.1f}%."
)

print(
    f"{lowest_cancellation_hotel} has the lower cancellation rate "
    f"at approximately {lowest_cancellation_rate:.1f}%."
)# ============================================================
# STEP 20: STAY DURATION VS CANCELLATION RATE
# ============================================================

print("\n" + "=" * 60)
print("STAY DURATION VS CANCELLATION RATE")
print("=" * 60)


# Calculate cancellation rate for each stay duration
stay_cancellation = (
    df.groupby(
        ["hotel", "total_stay_nights"],
        observed=True
    )
    .agg(
        bookings=("is_canceled", "count"),
        cancellations=("is_canceled", "sum")
    )
    .reset_index()
)


# Calculate cancellation percentage
stay_cancellation["cancellation_rate"] = (
    stay_cancellation["cancellations"]
    / stay_cancellation["bookings"]
    * 100
)


# Display results
print("\nStay duration cancellation analysis:")
print(stay_cancellation)


# ============================================================
# FILTER VERY SMALL GROUPS
# ============================================================

# Very small groups can create misleading percentages.
# We require at least 30 bookings for a stay duration
# to be included in the visualization.

stay_plot = stay_cancellation[
    stay_cancellation["bookings"] >= 30
].copy()


print("\nStay durations included in visualization:")
print(stay_plot)


# ============================================================
# STAY DURATION CHART
# ============================================================

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=stay_plot,
    x="total_stay_nights",
    y="cancellation_rate",
    hue="hotel",
    marker="o"
)

plt.title("Cancellation Rate vs Total Stay Duration")

plt.xlabel("Total Stay Duration (Nights)")

plt.ylabel("Cancellation Rate (%)")


plt.tight_layout()


plt.savefig(
    "stay_duration_vs_cancellation.png",
    dpi=300,
    bbox_inches="tight"
)


plt.show()


# ============================================================
# BUSINESS INSIGHTS
# ============================================================

print("\n" + "=" * 60)
print("STAY DURATION INSIGHTS")
print("=" * 60)


for hotel in stay_plot["hotel"].unique():

    hotel_data = stay_plot[
        stay_plot["hotel"] == hotel
    ]

    lowest = hotel_data.loc[
        hotel_data["cancellation_rate"].idxmin()
    ]

    highest = hotel_data.loc[
        hotel_data["cancellation_rate"].idxmax()
    ]

    print(f"\n{hotel}")

    print(
        f"Lowest cancellation: "
        f"{lowest['cancellation_rate']:.1f}% "
        f"at {int(lowest['total_stay_nights'])} nights"
    )

    print(
        f"Highest cancellation: "
        f"{highest['cancellation_rate']:.1f}% "
        f"at {int(highest['total_stay_nights'])} nights"
    )# ============================================================
# STEP 21: LEAD TIME VS CANCELLATION RATE
# ============================================================

print("\n" + "=" * 60)
print("LEAD TIME VS CANCELLATION RATE")
print("=" * 60)


# Create lead-time groups
lead_bins = [-1, 7, 30, 60, 90, 180, 365, float("inf")]

lead_labels = [
    "0–7 days",
    "8–30 days",
    "31–60 days",
    "61–90 days",
    "91–180 days",
    "181–365 days",
    "366+ days"
]


df["lead_time_group"] = pd.cut(
    df["lead_time"],
    bins=lead_bins,
    labels=lead_labels
)


# ============================================================
# CALCULATE CANCELLATION RATE
# ============================================================

lead_cancellation = (
    df.groupby(
        ["hotel", "lead_time_group"],
        observed=True
    )
    .agg(
        bookings=("is_canceled", "count"),
        cancellations=("is_canceled", "sum")
    )
    .reset_index()
)


lead_cancellation["cancellation_rate"] = (
    lead_cancellation["cancellations"]
    / lead_cancellation["bookings"]
    * 100
)


print("\nLead-time cancellation analysis:")
print(lead_cancellation)


# ============================================================
# LEAD TIME CHART
# ============================================================

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=lead_cancellation,
    x="lead_time_group",
    y="cancellation_rate",
    hue="hotel",
    marker="o"
)

plt.title("Cancellation Rate by Lead Time")

plt.xlabel("Lead Time")

plt.ylabel("Cancellation Rate (%)")

plt.xticks(rotation=25)

plt.tight_layout()

plt.savefig(
    "lead_time_vs_cancellation.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ============================================================
# LEAD TIME INSIGHTS
# ============================================================

print("\n" + "=" * 60)
print("LEAD TIME INSIGHTS")
print("=" * 60)


for hotel in lead_cancellation["hotel"].unique():

    hotel_data = lead_cancellation[
        lead_cancellation["hotel"] == hotel
    ]

    lowest = hotel_data.loc[
        hotel_data["cancellation_rate"].idxmin()
    ]

    highest = hotel_data.loc[
        hotel_data["cancellation_rate"].idxmax()
    ]

    print(f"\n{hotel}")

    print(
        f"Lowest cancellation: "
        f"{lowest['cancellation_rate']:.1f}% "
        f"({lowest['lead_time_group']})"
    )

    print(
        f"Highest cancellation: "
        f"{highest['cancellation_rate']:.1f}% "
        f"({highest['lead_time_group']})"
    )  # ============================================================
# STEP 22: SAVE EDA OUTPUTS
# ============================================================

import os

print("\n" + "=" * 60)
print("SAVING EDA OUTPUTS")
print("=" * 60)


# Create output folder
output_folder = "eda_outputs"

os.makedirs(output_folder, exist_ok=True)


# ------------------------------------------------------------
# 1. Save cleaned dataset
# ------------------------------------------------------------

df.to_csv(
    f"{output_folder}/cleaned_hotel_bookings.csv",
    index=False
)

print("\nSaved: cleaned_hotel_bookings.csv")


# ------------------------------------------------------------
# 2. Save hotel booking share
# ------------------------------------------------------------

hotel_share_output = (
    df["hotel"]
    .value_counts()
    .rename_axis("hotel")
    .reset_index(name="bookings")
)

hotel_share_output["booking_share_percent"] = (
    hotel_share_output["bookings"]
    / hotel_share_output["bookings"].sum()
    * 100
)

hotel_share_output.to_csv(
    f"{output_folder}/hotel_booking_share.csv",
    index=False
)

print("Saved: hotel_booking_share.csv")


# ------------------------------------------------------------
# 3. Save monthly bookings
# ------------------------------------------------------------

monthly_bookings.to_csv(
    f"{output_folder}/monthly_bookings.csv",
    index=False
)

print("Saved: monthly_bookings.csv")


# ------------------------------------------------------------
# 4. Save cancellation rate by hotel
# ------------------------------------------------------------

cancellation_output = (
    cancellation_rate
    .rename("cancellation_rate_percent")
    .reset_index()
)

cancellation_output.to_csv(
    f"{output_folder}/cancellation_rate_by_hotel.csv",
    index=False
)

print("Saved: cancellation_rate_by_hotel.csv")


# ------------------------------------------------------------
# 5. Save stay duration analysis
# ------------------------------------------------------------

stay_cancellation.to_csv(
    f"{output_folder}/stay_duration_cancellation.csv",
    index=False
)

print("Saved: stay_duration_cancellation.csv")


# ------------------------------------------------------------
# 6. Save lead time analysis
# ------------------------------------------------------------

lead_cancellation.to_csv(
    f"{output_folder}/lead_time_cancellation.csv",
    index=False
)

print("Saved: lead_time_cancellation.csv")


# ============================================================
# FINAL MESSAGE
# ============================================================

print("\n" + "=" * 60)
print("EDA OUTPUTS SAVED SUCCESSFULLY")
print("=" * 60)

print("\nOutput folder:", output_folder)