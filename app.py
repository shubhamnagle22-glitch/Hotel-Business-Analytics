import streamlit as st
import pandas as pd
import plotly.express as px


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Hotel Business Analytics",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM CSS / THEME
# ============================================================

st.markdown(
    """
    <style>

    /* ======================================================
       MAIN APP
       ====================================================== */

    .stApp {
        background-color: #0b0f17;
    }

    /* Main content */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }


    /* ======================================================
       SIDEBAR
       ====================================================== */

    section[data-testid="stSidebar"] {
        background-color: #090d14;
        border-right: 1px solid rgba(100, 180, 255, 0.18);
    }


    /* ======================================================
       TITLE
       ====================================================== */

    .dashboard-title {
        font-size: 38px;
        font-weight: 800;
        margin-bottom: 5px;

        background: linear-gradient(
            90deg,
            #64b5ff,
            #a78bfa,
            #67e8f9
        );

        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }


    .dashboard-subtitle {
        color: #9ca8b8;
        font-size: 16px;
        margin-bottom: 20px;
    }


    /* ======================================================
       KPI CARDS
       ====================================================== */

    div[data-testid="stMetric"] {

        background: rgba(255, 255, 255, 0.035);

        border: 1px solid rgba(120, 190, 255, 0.35);

        border-radius: 16px;

        padding: 20px 20px 18px 20px;

        min-height: 125px;

        box-shadow:
            0 0 8px rgba(80, 170, 255, 0.15),
            0 0 22px rgba(80, 170, 255, 0.08);

        transition:
            transform 0.2s ease,
            box-shadow 0.2s ease,
            border-color 0.2s ease;
    }


    div[data-testid="stMetric"]:hover {

        transform: translateY(-4px);

        border-color: rgba(120, 210, 255, 0.8);

        box-shadow:
            0 0 12px rgba(80, 170, 255, 0.4),
            0 0 35px rgba(80, 170, 255, 0.18);
    }


    div[data-testid="stMetricLabel"] {

        font-size: 14px;

        font-weight: 600;

        color: #aeb9c8;
    }


    div[data-testid="stMetricValue"] {

        font-size: 30px;

        font-weight: 750;

        color: #f4f8ff;
    }


    /* ======================================================
       SECTION HEADINGS
       ====================================================== */

    .section-title {

        font-size: 27px;

        font-weight: 750;

        margin-top: 10px;

        margin-bottom: 20px;

        color: #eef5ff;
    }


    /* ======================================================
       INSIGHT CARDS
       ====================================================== */

    .insight-card {
        background: rgba(255, 255, 255, 0.035);
        border: 1px solid rgba(120, 190, 255, 0.28);
        border-radius: 16px;
        padding: 22px;
        height: 205px;
        box-sizing: border-box;
        margin-bottom: 18px;
        display: flex;
        flex-direction: column;
        justify-content: flex-start;
        box-shadow:
            0 0 10px rgba(80, 170, 255, 0.07),
            inset 0 0 20px rgba(80, 170, 255, 0.015);
        transition:
            transform 0.2s ease,
            border-color 0.2s ease,
            box-shadow 0.2s ease;
    }

    .insight-card:hover {
        transform: translateY(-3px);
        border-color: rgba(120, 200, 255, 0.7);
        box-shadow:
            0 0 12px rgba(80, 170, 255, 0.3),
            0 0 28px rgba(80, 170, 255, 0.12);
    }

    .insight-card h3 {
        margin: 0 0 16px 0;
        font-size: 25px;
        font-weight: 700;
        color: #f4f8ff;
    }

    .insight-card p {
        margin: 6px 0;
        font-size: 16px;
        line-height: 1.55;
        color: #e6edf7;
    }


    /* ======================================================
       RECOMMENDATION CARDS
       ====================================================== */

    .recommendation-card {
        background: rgba(255, 255, 255, 0.035);
        border: 1px solid rgba(120, 190, 255, 0.22);
        border-radius: 15px;
        padding: 20px 22px;
        min-height: 125px;
        box-sizing: border-box;
        margin-bottom: 16px;
        box-shadow:
            0 0 8px rgba(80, 170, 255, 0.05),
            inset 0 0 18px rgba(80, 170, 255, 0.015);
        transition:
            transform 0.2s ease,
            border-color 0.2s ease,
            box-shadow 0.2s ease;
    }

    .recommendation-card:hover {
        transform: translateY(-3px);
        border-color: rgba(120, 200, 255, 0.65);
        box-shadow:
            0 0 12px rgba(80, 170, 255, 0.28),
            0 0 25px rgba(80, 170, 255, 0.1);
    }

    .recommendation-card h4 {
        margin: 0 0 10px 0;
        font-size: 18px;
        font-weight: 700;
        color: #f4f8ff;
    }

    .recommendation-card p {
        margin: 0;
        font-size: 15px;
        line-height: 1.5;
        color: #cbd5e1;
    }


    /* ======================================================
       STATUS CARDS
       ====================================================== */

    .status-card {

        padding: 15px;

        border-radius: 12px;

        background: rgba(100, 180, 255, 0.05);

        border: 1px solid rgba(100, 180, 255, 0.2);

        margin-top: 10px;
    }


    /* ======================================================
       FOOTER
       ====================================================== */

    .footer {

        text-align: center;

        color: #778396;

        font-size: 13px;

        padding-top: 20px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# DATA SOURCE
# ============================================================

st.sidebar.header("📂 Data Source")


uploaded_file = st.sidebar.file_uploader(
    "Upload Hotel Booking CSV",
    type=["csv"],
    help="Upload the original or cleaned hotel booking CSV."
)


# ============================================================
# DEFAULT DATA
# ============================================================

@st.cache_data
def load_default_data():

    return pd.read_csv(
        "eda_outputs/cleaned_hotel_bookings.csv"
    )


# ============================================================
# AUTOMATIC DATA CLEANING
# ============================================================

@st.cache_data
def prepare_data(data):

    data = data.copy()


    # --------------------------------------------------------
    # Missing values
    # --------------------------------------------------------

    if "children" in data.columns:

        data["children"] = data["children"].fillna(0)


    if "city" in data.columns:

        data["city"] = data["city"].fillna("Unknown")


    if "agent" in data.columns:

        data["agent"] = data["agent"].fillna(0)


    if "company" in data.columns:

        data["company"] = data["company"].fillna(0)


    # --------------------------------------------------------
    # Meal cleanup
    # --------------------------------------------------------

    if "meal" in data.columns:

        data["meal"] = data["meal"].replace(
            {
                "Undefined": "No Meal"
            }
        )


    # --------------------------------------------------------
    # Create total stay nights
    # --------------------------------------------------------

    if "total_stay_nights" not in data.columns:

        if (
            "stays_in_weekend_nights" in data.columns
            and
            "stays_in_weekdays_nights" in data.columns
        ):

            data["total_stay_nights"] = (
                data["stays_in_weekend_nights"]
                +
                data["stays_in_weekdays_nights"]
            )


    # --------------------------------------------------------
    # Create total guests
    # --------------------------------------------------------

    if "total_guests" not in data.columns:

        if (
            "adults" in data.columns
            and
            "children" in data.columns
            and
            "babies" in data.columns
        ):

            data["total_guests"] = (
                data["adults"]
                +
                data["children"]
                +
                data["babies"]
            )


    # --------------------------------------------------------
    # Remove zero guest bookings
    # --------------------------------------------------------

    if "total_guests" in data.columns:

        data = data[
            data["total_guests"] > 0
        ]


    # --------------------------------------------------------
    # Remove negative ADR
    # --------------------------------------------------------

    if "adr" in data.columns:

        data = data[
            data["adr"] >= 0
        ]


    # --------------------------------------------------------
    # Remove duplicates
    # --------------------------------------------------------

    data = data.drop_duplicates()


    return data


# ============================================================
# LOAD DATA
# ============================================================

if uploaded_file is not None:

    try:

        raw_data = pd.read_csv(
            uploaded_file
        )

        df = prepare_data(
            raw_data
        )

        st.sidebar.success(
            f"✅ File loaded: {uploaded_file.name}"
        )

        st.sidebar.caption(
            f"{len(df):,} rows • {len(df.columns)} columns"
        )

    except Exception as e:

        st.sidebar.error(
            f"❌ Could not process file: {e}"
        )

        st.stop()

else:

    df = load_default_data()

    st.sidebar.info(
        "Using default hotel dataset"
    )

    st.sidebar.caption(
        f"{len(df):,} rows • {len(df.columns)} columns"
    )


# ============================================================
# CHECK REQUIRED COLUMNS
# ============================================================

required_columns = [
    "hotel",
    "is_canceled",
    "lead_time",
    "arrival_date_year",
    "arrival_date_month",
    "total_stay_nights"
]


missing_columns = [
    column
    for column in required_columns
    if column not in df.columns
]


if missing_columns:

    st.error(
        "❌ The uploaded CSV is missing required columns:"
    )

    st.write(missing_columns)

    st.info(
        "Please upload a hotel booking dataset containing "
        "the required booking columns."
    )

    st.stop()


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

st.sidebar.divider()

st.sidebar.header("🧭 Navigation")


section = st.sidebar.radio(
    "Select Section",
    [
        "📌 Dashboard",
        "📅 Seasonality",
        "❌ Cancellations",
        "🛏️ Stay Analysis",
        "⏱️ Lead Time",
        "💡 Insights"
    ]
)


# ============================================================
# FILTERS
# ============================================================

st.sidebar.divider()

st.sidebar.header("🔎 Filters")


hotel_options = [
    "All Hotels"
] + sorted(
    df["hotel"].dropna().unique().tolist()
)


selected_hotel = st.sidebar.selectbox(
    "Hotel Type",
    hotel_options
)


year_options = [
    "All Years"
] + sorted(
    df["arrival_date_year"].dropna().unique().tolist()
)


selected_year = st.sidebar.selectbox(
    "Arrival Year",
    year_options
)


# ============================================================
# APPLY FILTERS
# ============================================================

filtered_df = df.copy()


if selected_hotel != "All Hotels":

    filtered_df = filtered_df[
        filtered_df["hotel"] == selected_hotel
    ]


if selected_year != "All Years":

    filtered_df = filtered_df[
        filtered_df["arrival_date_year"] == selected_year
    ]


# ============================================================
# KPI CALCULATIONS
# ============================================================

total_bookings = len(
    filtered_df
)


cancellation_rate = (

    filtered_df["is_canceled"].mean() * 100

    if len(filtered_df) > 0

    else 0
)


average_lead_time = (

    filtered_df["lead_time"].mean()

    if len(filtered_df) > 0

    else 0
)


average_stay = (

    filtered_df["total_stay_nights"].mean()

    if len(filtered_df) > 0

    else 0
)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="dashboard-title">'
    '🏨 Hotel Business Analytics'
    '</div>',
    unsafe_allow_html=True
)


st.markdown(
    '<div class="dashboard-subtitle">'
    'Booking, Seasonality & Cancellation Analysis'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# DASHBOARD SECTION
# ============================================================

if section == "📌 Dashboard":

    st.markdown(
        '<div class="section-title">'
        '📊 Key Performance Indicators'
        '</div>',
        unsafe_allow_html=True
    )


    # --------------------------------------------------------
    # KPI CARDS
    # --------------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.metric(
            label="Total Bookings",
            value=f"{total_bookings:,}"
        )


    with col2:

        st.metric(
            label="Cancellation Rate",
            value=f"{cancellation_rate:.1f}%"
        )


    with col3:

        st.metric(
            label="Average Lead Time",
            value=f"{average_lead_time:.0f} days"
        )


    with col4:

        st.metric(
            label="Average Stay",
            value=f"{average_stay:.1f} nights"
        )


    st.divider()


    # --------------------------------------------------------
    # HOTEL BOOKING SHARE
    # --------------------------------------------------------

    st.markdown(
        '<div class="section-title">'
        '🏨 Booking Share by Hotel Type'
        '</div>',
        unsafe_allow_html=True
    )


    hotel_share = (
        filtered_df["hotel"]
        .value_counts()
        .rename_axis("Hotel")
        .reset_index(
            name="Bookings"
        )
    )


    if len(hotel_share) > 0:

        hotel_share["Booking Share (%)"] = (

            hotel_share["Bookings"]
            /
            hotel_share["Bookings"].sum()
            *
            100
        )


        col1, col2 = st.columns(2)


        with col1:

            fig_hotel = px.bar(
                hotel_share,
                x="Hotel",
                y="Booking Share (%)",
                text="Booking Share (%)",
                title="Booking Share by Hotel"
            )


            fig_hotel.update_traces(
                texttemplate="%{text:.1f}%",
                textposition="outside"
            )


            fig_hotel.update_layout(
                xaxis_title="Hotel Type",
                yaxis_title="Booking Share (%)"
            )


            st.plotly_chart(
                fig_hotel,
                use_container_width=True
            )


        with col2:

            fig_pie = px.pie(
                hotel_share,
                names="Hotel",
                values="Bookings",
                hole=0.45,
                title="Booking Distribution"
            )


            st.plotly_chart(
                fig_pie,
                use_container_width=True
            )


# ============================================================
# SEASONALITY SECTION
# ============================================================

elif section == "📅 Seasonality":

    st.markdown(
        '<div class="section-title">'
        '📅 Booking Seasonality'
        '</div>',
        unsafe_allow_html=True
    )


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


    monthly_bookings = (
        filtered_df
        .groupby(
            [
                "arrival_date_month",
                "hotel"
            ],
            observed=True
        )
        .size()
        .reset_index(
            name="Bookings"
        )
    )


    monthly_bookings[
        "arrival_date_month"
    ] = pd.Categorical(

        monthly_bookings[
            "arrival_date_month"
        ],

        categories=month_order,

        ordered=True
    )


    monthly_bookings = (
        monthly_bookings
        .sort_values(
            "arrival_date_month"
        )
    )


    fig_monthly = px.line(

        monthly_bookings,

        x="arrival_date_month",

        y="Bookings",

        color="hotel",

        markers=True,

        title="Monthly Bookings by Hotel Type"
    )


    fig_monthly.update_layout(

        xaxis_title="Arrival Month",

        yaxis_title="Number of Bookings"
    )


    st.plotly_chart(

        fig_monthly,

        use_container_width=True
    )


    # --------------------------------------------------------
    # Busiest / Quietest
    # --------------------------------------------------------

    monthly_total = (

        filtered_df

        .groupby(
            "arrival_date_month",
            observed=True
        )

        .size()

        .reindex(
            month_order
        )
    )


    if monthly_total.notna().any():

        busiest_month = (
            monthly_total.idxmax()
        )

        busiest_count = int(
            monthly_total.max()
        )


        quietest_month = (
            monthly_total.idxmin()
        )

        quietest_count = int(
            monthly_total.min()
        )


        col1, col2 = st.columns(2)


        with col1:

            st.metric(

                "🔥 Busiest Month",

                busiest_month,

                f"{busiest_count:,} bookings"
            )


        with col2:

            st.metric(

                "📉 Quietest Month",

                quietest_month,

                f"{quietest_count:,} bookings"
            )


# ============================================================
# CANCELLATIONS SECTION
# ============================================================

elif section == "❌ Cancellations":

    st.markdown(
        '<div class="section-title">'
        '❌ Cancellation Analysis'
        '</div>',
        unsafe_allow_html=True
    )


    cancellation_by_hotel = (

        filtered_df

        .groupby(
            "hotel"
        )["is_canceled"]

        .mean()

        .mul(100)

        .reset_index(
            name="Cancellation Rate (%)"
        )
    )


    fig_cancel = px.bar(

        cancellation_by_hotel,

        x="hotel",

        y="Cancellation Rate (%)",

        text="Cancellation Rate (%)",

        title="Cancellation Rate by Hotel Type"
    )


    fig_cancel.update_traces(

        texttemplate="%{text:.1f}%",

        textposition="outside"
    )


    fig_cancel.update_layout(

        xaxis_title="Hotel Type",

        yaxis_title="Cancellation Rate (%)"
    )


    st.plotly_chart(

        fig_cancel,

        use_container_width=True
    )


    if len(cancellation_by_hotel) > 0:

        highest = cancellation_by_hotel.loc[

            cancellation_by_hotel[
                "Cancellation Rate (%)"
            ].idxmax()
        ]


        st.markdown(

            f"""
            <div class="status-card">

            ⚠️ <b>Highest Cancellation Exposure</b><br><br>

            {highest['hotel']} has the highest cancellation
            rate at <b>{highest['Cancellation Rate (%)']:.1f}%</b>.

            </div>
            """,

            unsafe_allow_html=True
        )


# ============================================================
# STAY ANALYSIS
# ============================================================

elif section == "🛏️ Stay Analysis":

    st.markdown(
        '<div class="section-title">'
        '🛏️ Stay Duration vs Cancellation'
        '</div>',
        unsafe_allow_html=True
    )


    stay_analysis = (

        filtered_df

        .groupby(

            [
                "hotel",
                "total_stay_nights"
            ],

            observed=True
        )

        .agg(

            Bookings=(
                "is_canceled",
                "count"
            ),

            Cancellations=(
                "is_canceled",
                "sum"
            )
        )

        .reset_index()
    )


    stay_analysis[
        "Cancellation Rate (%)"
    ] = (

        stay_analysis[
            "Cancellations"
        ]

        /

        stay_analysis[
            "Bookings"
        ]

        *

        100
    )


    # Remove very small groups

    stay_analysis = stay_analysis[
        stay_analysis[
            "Bookings"
        ] >= 30
    ]


    fig_stay = px.line(

        stay_analysis,

        x="total_stay_nights",

        y="Cancellation Rate (%)",

        color="hotel",

        markers=True,

        title="Cancellation Rate vs Total Stay Duration"
    )


    fig_stay.update_layout(

        xaxis_title="Total Stay Duration (Nights)",

        yaxis_title="Cancellation Rate (%)"
    )


    st.plotly_chart(

        fig_stay,

        use_container_width=True
    )


    st.markdown(

        """
        <div class="insight-card">

        🛏️ <b>Finding:</b><br><br>

        Longer stays show a stronger relationship with
        cancellation for <b>City Hotel</b>, while Resort Hotel
        shows a weaker and more variable pattern.

        </div>
        """,

        unsafe_allow_html=True
    )


# ============================================================
# LEAD TIME SECTION
# ============================================================

elif section == "⏱️ Lead Time":

    st.markdown(
        '<div class="section-title">'
        '⏱️ Lead Time vs Cancellation'
        '</div>',
        unsafe_allow_html=True
    )


    lead_bins = [

        -1,

        7,

        30,

        60,

        90,

        180,

        365,

        float("inf")
    ]


    lead_labels = [

        "0–7 days",

        "8–30 days",

        "31–60 days",

        "61–90 days",

        "91–180 days",

        "181–365 days",

        "366+ days"
    ]


    lead_data = filtered_df.copy()


    lead_data[
        "lead_time_group"
    ] = pd.cut(

        lead_data[
            "lead_time"
        ],

        bins=lead_bins,

        labels=lead_labels
    )


    lead_analysis = (

        lead_data

        .groupby(

            [
                "hotel",
                "lead_time_group"
            ],

            observed=True
        )

        .agg(

            Bookings=(
                "is_canceled",
                "count"
            ),

            Cancellations=(
                "is_canceled",
                "sum"
            )
        )

        .reset_index()
    )


    lead_analysis[
        "Cancellation Rate (%)"
    ] = (

        lead_analysis[
            "Cancellations"
        ]

        /

        lead_analysis[
            "Bookings"
        ]

        *

        100
    )


    fig_lead = px.line(

        lead_analysis,

        x="lead_time_group",

        y="Cancellation Rate (%)",

        color="hotel",

        markers=True,

        title="Cancellation Rate by Lead Time"
    )


    fig_lead.update_layout(

        xaxis_title="Lead Time",

        yaxis_title="Cancellation Rate (%)"
    )


    st.plotly_chart(

        fig_lead,

        use_container_width=True
    )


    st.markdown(

        """
        <div class="status-card">

        ⏱️ <b>Finding:</b><br><br>

        Longer lead times generally correspond to higher
        cancellation rates, particularly for
        <b>City Hotel</b>.

        </div>
        """,

        unsafe_allow_html=True
    )


# ============================================================
# INSIGHTS SECTION
# ============================================================

elif section == "💡 Insights":

    st.markdown(
        '<div class="section-title">'
        '💡 Business Insights & Recommendations'
        '</div>',
        unsafe_allow_html=True
    )


    # --------------------------------------------------------
    # Dynamic hotel share
    # --------------------------------------------------------

    hotel_share = (

        filtered_df["hotel"]

        .value_counts()

        .rename_axis("Hotel")

        .reset_index(
            name="Bookings"
        )
    )


    hotel_share[
        "Share"
    ] = (

        hotel_share["Bookings"]

        /

        hotel_share["Bookings"].sum()

        *

        100
    )


    # --------------------------------------------------------
    # Dynamic cancellation
    # --------------------------------------------------------

    cancellation = (

        filtered_df[
            "is_canceled"
        ].mean()

        *

        100
    )


    # --------------------------------------------------------
    # Dynamic seasonality
    # --------------------------------------------------------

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


    monthly_total = (

        filtered_df

        .groupby(
            "arrival_date_month",
            observed=True
        )

        .size()

        .reindex(
            month_order
        )
    )


    if monthly_total.notna().any():

        busiest = monthly_total.idxmax()

        quietest = monthly_total.idxmin()

    else:

        busiest = "N/A"

        quietest = "N/A"
# --------------------------------------------------------
    # INSIGHT CARDS
    # --------------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            f"""<div class="insight-card">
<h3>🏨 Hotel Demand</h3>
<p>City Hotel has the larger share of bookings in the selected dataset.</p>
<p><b>Current cancellation rate:</b> {cancellation:.1f}%</p>
</div>""",
            unsafe_allow_html=True
        )

        st.markdown(
            f"""<div class="insight-card">
<h3>📅 Seasonality</h3>
<p><b>Busiest period:</b> {busiest}</p>
<p><b>Quietest period:</b> {quietest}</p>
</div>""",
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """<div class="insight-card">
<h3>❌ Cancellation</h3>
<p>City Hotel shows greater cancellation exposure than Resort Hotel in the overall analysis.</p>
</div>""",
            unsafe_allow_html=True
        )

        st.markdown(
            """<div class="insight-card">
<h3>⏱️ Lead Time</h3>
<p>Longer advance bookings generally show greater cancellation risk, particularly for City Hotel.</p>
</div>""",
            unsafe_allow_html=True
        )

    # --------------------------------------------------------
    # RECOMMENDED BUSINESS ACTIONS
    # --------------------------------------------------------

    st.markdown(
        '<div class="section-title">🎯 Recommended Business Actions</div>',
        unsafe_allow_html=True
    )

    recommendations = [
        ("🔥 Peak-season planning",
         "Increase staffing and operational capacity during high-demand periods."),
        ("📉 Low-season promotions",
         "Use targeted offers and packages during weaker booking periods."),
        ("❌ Cancellation management",
         "Consider deposits or stricter cancellation policies for high-risk bookings."),
        ("⏱️ Long lead-time bookings",
         "Use confirmation messages and reminders to reduce cancellations."),
        ("💰 Revenue management",
         "Adjust pricing and promotional strategies according to seasonal demand."),
        ("⭐ Customer experience",
         "Use booking patterns and special requests to improve guest service.")
    ]

    rec_col1, rec_col2 = st.columns(2)

    for index, (title, description) in enumerate(recommendations):
        target_column = rec_col1 if index % 2 == 0 else rec_col2

        with target_column:
            st.markdown(
                f"""<div class="recommendation-card">
<h4>{title}</h4>
<p>{description}</p>
</div>""",
                unsafe_allow_html=True
            )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div class="footer">
    🏨 Hotel Business Analytics
    <br>
    Python • Pandas • Plotly • Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
