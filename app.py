from textwrap import dedent
import streamlit as st
import pandas as pd
import hashlib

from io import BytesIO
from cleaner import clean_data


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="DataFlow | Excel Data Cleaner",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "raw_df": None,
    "cleaned_df": None,
    "statistics": None,
    "file_name": None,
    "file_hash": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
);

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--background-color);
    color: var(--text-color);
}

.block-container {
    max-width: 1350px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: var(--secondary-background-color);
    border-right: 1px solid var(--border-color);
}

[data-testid="stSidebar"] * {
    color: var(--text-color);
}

/* HEADER */

.hero {
    background: linear-gradient(
        120deg,
        #20264a 0%,
        #353b78 55%,
        #5554a8 100%
    );

    padding: 42px;
    border-radius: 16px;
    margin-bottom: 32px;
    box-shadow: 0 8px 24px rgba(32, 38, 74, 0.12)
}

.hero h1 {
    color: #ffffff !important;
    font-size: 36px;
    font-weight: 750;
    margin-top: 14px;
}

.hero p {
    color: #e4e7f5 !important;
    font-size: 15px;
}

.hero small {
    color: #c9d0f4 !important;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}

/* SECTION HEADINGS */

.section-title {
    font-size: 23px;
    font-weight: 700;
    color: var(--text-color);
    margin-top: 20px;
    margin-bottom: 10px;
}


/* PROFESSIONAL METRIC CARDS */

.metric-card {
    background: var(--secondary-background-color);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 22px 24px;
    min-height: 125px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-sizing: border-box;
}

.metric-label {
    color: var(--text-color);
    opacity: 0.68;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 0.8px;
    line-height: 1.5;
    text-transform: uppercase;
}

.metric-value {
    color: var(--text-color);
    font-size: 30px;
    font-weight: 700;
    line-height: 1.2;
    margin-top: 15px;
    font-variant-numeric: tabular-nums;
}


/* BUTTONS */

div.stButton > button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 43px;
}

div.stDownloadButton > button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 43px;
}

/* DATAFRAME */

div[data-testid="stDataFrame"] {
    border: 1px solid var(--border-color);
    border-radius: 10px;
    overflow: hidden;
}

/* FOOTER */

.footer {
    text-align: center;
    color: var(--text-color);
    opacity: 0.55;
    font-size: 12px;
    padding-top: 40px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# HELPER FUNCTIONS
# =====================================================


def show_metric(label, value):

    metric_html = f"""
<div class="metric-card">
    <div class="metric-label">{label}</div>
    <div class="metric-value">{value}</div>
</div>
"""

    st.markdown(
        dedent(metric_html),
        unsafe_allow_html=True
    )



def make_excel(df):

    buffer = BytesIO()

    with pd.ExcelWriter(
        buffer,
        engine="openpyxl"
    ) as writer:

        df.to_excel(
            writer,
            index=False,
            sheet_name="Cleaned Data"
        )

    return buffer.getvalue()


def make_report(statistics):

    report = pd.DataFrame(
        list(statistics.items()),
        columns=["Metric", "Value"]
    )

    return report


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("# DataFlow")

    st.caption("EXCEL DATA MANAGEMENT")

    st.divider()

    st.markdown("### Navigation")

    pages = {
        "Dashboard": "Dashboard",
        "Data Cleaning": "Data Cleaning",
        "Reports": "Reports",
        "About": "About"
    }

    selected_page = st.radio(
        "Select Page",
        list(pages.keys()),
        label_visibility="collapsed",
        key="navigation"
    )

    current_page = pages[selected_page]

    st.divider()

    st.markdown("### Workspace Status")

    if st.session_state.raw_df is not None:

        st.success("Dataset available")

        st.caption(
            st.session_state.file_name
        )

    else:

        st.info("No active dataset")

    st.divider()

    st.caption("DataFlow | Version 2.0")


# =====================================================
# COMMON HEADER
# =====================================================

hero_html = """
<div class="hero">
    <small>DATAFLOW / DATA MANAGEMENT</small>
    <h1>Excel Data Cleaner</h1>
    <p>Spreadsheet processing and data quality management.</p>
</div>
"""

st.markdown(
    dedent(hero_html),
    unsafe_allow_html=True
)


# =====================================================
# PAGE 1: DASHBOARD
# =====================================================

if current_page == "Dashboard":

    st.markdown(
        '<div class="section-title">Overview</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Upload and manage your spreadsheet data."
    )

    # ---------------------------------------------
    # FILE UPLOAD
    # ---------------------------------------------

    st.markdown("### Upload Dataset")

    uploaded_file = st.file_uploader(
        "Select an Excel workbook",
        type=["xlsx"],
        key="dashboard_upload"
    )

    if uploaded_file is not None:

        file_bytes = uploaded_file.getvalue()

        current_hash = hashlib.md5(
            file_bytes
        ).hexdigest()

        # Detect new or changed file

        if current_hash != st.session_state.file_hash:

            try:

                df = pd.read_excel(
                    BytesIO(file_bytes)
                )

                st.session_state.raw_df = df
                st.session_state.file_name = uploaded_file.name
                st.session_state.file_hash = current_hash

                st.session_state.cleaned_df = None
                st.session_state.statistics = None

            except Exception as error:

                st.error(
                    f"Unable to read Excel file: {error}"
                )

                st.stop()

    # ---------------------------------------------
    # DATASET INFORMATION
    # ---------------------------------------------

    if st.session_state.raw_df is not None:

        df = st.session_state.raw_df

        st.divider()

        file_col, status_col = st.columns([3, 1])

        with file_col:

            st.markdown("### Dataset Information")

            st.write(
                f"**File:** {st.session_state.file_name}"
            )

        with status_col:

            st.markdown("### File Status")

            st.success("Uploaded")

        # -----------------------------------------
        # STATISTICS
        # -----------------------------------------

        st.markdown("### Dataset Statistics")

        duplicates = int(
            df.duplicated().sum()
        )

        missing = int(
            df.isna().sum().sum()
        )

        c1, c2, c3, c4 = st.columns(4)

        with c1:

            show_metric(
                "TOTAL RECORDS",
                f"{len(df):,}"
            )

        with c2:

            show_metric(
                "TOTAL COLUMNS",
                f"{len(df.columns):,}"
            )

        with c3:

            show_metric(
                "MISSING VALUES",
                f"{missing:,}"
            )

        with c4:

            show_metric(
                "DUPLICATE ROWS",
                f"{duplicates:,}"
            )

        # -----------------------------------------
        # ORIGINAL DATA PREVIEW
        # -----------------------------------------

        st.markdown("### Dataset Preview")

        st.dataframe(
            df.head(10),
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Showing up to 10 of {len(df):,} records."
        )

        # -----------------------------------------
        # DATA CLEANING
        # -----------------------------------------

        st.divider()

        st.markdown("### Data Cleaning")

        st.write(
            "Remove duplicate records, trim unnecessary "
            "spaces and identify data quality issues."
        )

        if st.button(
            "Run Data Cleaning",
            type="primary",
            use_container_width=True
        ):

            with st.spinner("Processing dataset..."):

                cleaned_df, statistics = clean_data(df)

                st.session_state.cleaned_df = cleaned_df

                st.session_state.statistics = statistics

            st.success(
                "Data cleaning completed successfully."
            )

        # -----------------------------------------
        # CLEANING RESULTS
        # -----------------------------------------

        if st.session_state.cleaned_df is not None:

            cleaned_df = st.session_state.cleaned_df

            statistics = st.session_state.statistics

            st.markdown("### Cleaning Summary")

            r1, r2, r3 = st.columns(3)

            with r1:

                show_metric(
                    "ORIGINAL RECORDS",
                    f"{statistics['Original Rows']:,}"
                )

            with r2:

                show_metric(
                    "CLEANED RECORDS",
                    f"{statistics['Final Rows']:,}"
                )

            with r3:

                show_metric(
                    "DUPLICATES REMOVED",
                    f"{statistics['Duplicates Removed']:,}"
                )

            m1, m2 = st.columns(2, gap="medium")

            with m1:

                show_metric(
                    "MISSING VALUES FOUND",
                    f"{statistics["Missing Values Found"]:,}"
                )

            with m2:

                show_metric(
                    "INVALID EMAILS FOUND",
                    f"{statistics["Invalid Emails Found"]:,}"
                )

            # -------------------------------------
            # CLEANED DATA PREVIEW
            # -------------------------------------

            st.markdown("### Cleaned Dataset")

            st.dataframe(
                cleaned_df,
                use_container_width=True,
                hide_index=True
            )

            # -------------------------------------
            # DOWNLOAD FILES
            # -------------------------------------

            st.markdown("### Export Files")

            download_col1, download_col2 = st.columns(2)

            with download_col1:

                st.download_button(
                    "Download Cleaned Excel",

                    data=make_excel(cleaned_df),

                    file_name="cleaned_data.xlsx",

                    mime=(
                        "application/vnd.openxmlformats-officedocument."
                        "spreadsheetml.sheet"
                    ),

                    use_container_width=True
                )

            with download_col2:

                report_df = make_report(statistics)

                st.download_button(
                    "Download Cleaning Report",

                    data=report_df.to_csv(index=False),

                    file_name="cleaning_report.csv",

                    mime="text/csv",

                    use_container_width=True
                )

    else:

        st.info(
            "Upload an Excel workbook above to view dataset statistics and begin cleaning."
        )


# =====================================================
# PAGE 2: DATA CLEANING
# =====================================================

elif current_page == "Data Cleaning":

    st.markdown(
        '<div class="section-title">Data Cleaning</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Review your uploaded and processed dataset."
    )

    if st.session_state.raw_df is not None:

        st.markdown("### Original Dataset")

        st.write(
            f"**File:** {st.session_state.file_name}"
        )

        st.dataframe(
            st.session_state.raw_df,
            use_container_width=True,
            hide_index=True
        )

        if st.session_state.cleaned_df is not None:

            st.divider()

            st.markdown("### Cleaned Dataset")

            st.dataframe(
                st.session_state.cleaned_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "This dataset has not been cleaned yet. "
                "Run the cleaning process from the Dashboard."
            )

    else:

        st.info(
            "No dataset is currently available. "
            "Upload an Excel workbook from the Dashboard."
        )


# =====================================================
# PAGE 3: REPORTS
# =====================================================

elif current_page == "Reports":

    st.markdown(
        '<div class="section-title">Cleaning Reports</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Review data quality statistics and export reports."
    )

    if st.session_state.statistics is not None:

        statistics = st.session_state.statistics

        report_df = make_report(statistics)

        st.success(
            "Cleaning report is available."
        )

        # REPORT TABLE

        st.markdown("### Cleaning Summary")

        st.dataframe(
            report_df,
            use_container_width=True,
            hide_index=True
        )

        # CHART

        st.markdown("### Cleaning Statistics")

        chart_df = report_df.set_index(
            "Metric"
        )

        st.bar_chart(
            chart_df,
            use_container_width=True
        )

        # DOWNLOAD

        st.markdown("### Export Reports")

        col1, col2 = st.columns(2)

        with col1:

            st.download_button(
                "Download CSV Report",

                data=report_df.to_csv(index=False),

                file_name="cleaning_report.csv",

                mime="text/csv",

                use_container_width=True
            )

        with col2:

            st.download_button(
                "Download Cleaned Excel",

                data=make_excel(
                    st.session_state.cleaned_df
                ),

                file_name="cleaned_data.xlsx",

                mime=(
                    "application/vnd.openxmlformats-officedocument."
                    "spreadsheetml.sheet"
                ),

                use_container_width=True
            )

    else:

        st.info(
            "No cleaning report is available. "
            "Upload and clean a dataset from the Dashboard first."
        )



# =====================================================
# PAGE 4: ABOUT
# =====================================================

elif current_page == "About":

    st.markdown(
        '<div class="section-title">About DataFlow</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Product overview, capabilities and technical information."
    )

    # INTRODUCTION

    st.markdown("### Product Overview")

    st.write("""
    DataFlow is a web-based Excel Data Cleaning and Report
    Generation application developed to simplify spreadsheet
    management and improve data quality.

    Spreadsheet files frequently contain duplicate records,
    inconsistent text formatting, missing values and invalid
    email addresses. Identifying and correcting these issues
    manually can be time-consuming.

    DataFlow provides a centralised workspace where users can
    upload Excel files, inspect their contents, perform basic
    cleaning operations and export the processed results.
    """)

    st.divider()

    # PURPOSE

    st.markdown("### Purpose and Objectives")

    st.write("""
    The primary objective of DataFlow is to make routine
    spreadsheet cleaning easier, faster and more organised.

    The application aims to:

    - Reduce repetitive manual data-cleaning work.
    - Improve the consistency of spreadsheet records.
    - Identify common data-quality problems.
    - Provide useful statistics about uploaded datasets.
    - Generate downloadable cleaned datasets and reports.
    - Offer a simple interface without requiring users
      to write data-processing code.
    """)

    st.divider()

    # FEATURES

    st.markdown("### Core Features")

    feature_col1, feature_col2 = st.columns(2, gap="large")

    with feature_col1:

        st.markdown("#### Excel File Upload")

        st.write("""
        Upload Excel workbooks in .xlsx format and load
        spreadsheet records into the application.
        """)

        st.markdown("#### Dataset Preview")

        st.write("""
        Examine the original spreadsheet before cleaning.
        View records and understand the dataset structure.
        """)

        st.markdown("#### Duplicate Detection")

        st.write("""
        Identify repeated rows and remove duplicate records
        to improve dataset consistency.
        """)

        st.markdown("#### Text Standardisation")

        st.write("""
        Remove unnecessary leading and trailing spaces
        from text-based spreadsheet fields.
        """)

    with feature_col2:

        st.markdown("#### Missing Value Analysis")

        st.write("""
        Identify and count missing values in the uploaded
        dataset to highlight incomplete information.
        """)

        st.markdown("#### Email Validation")

        st.write("""
        Check email entries against a basic email-format
        pattern and report entries that do not match.
        """)

        st.markdown("#### Cleaning Statistics")

        st.write("""
        Display original records, cleaned records,
        duplicates removed and data-quality findings.
        """)

        st.markdown("#### Report Generation")

        st.write("""
        Export cleaned spreadsheet data as Excel and
        cleaning statistics as a CSV report.
        """)

    st.divider()

    # WORKFLOW

    st.markdown("### How DataFlow Works")

    workflow = [
        ("01", "Upload", "Select an Excel workbook."),
        ("02", "Inspect", "Preview records and dataset statistics."),
        ("03", "Clean", "Remove duplicate rows and trim text spaces."),
        ("04", "Validate", "Identify missing values and invalid email formats."),
        ("05", "Review", "Examine the cleaning results and summary."),
        ("06", "Export", "Download the cleaned Excel file and CSV report.")
    ]

    for number, heading, description in workflow:

        with st.container(border=True):

            left, right = st.columns([1, 8])

            with left:
                st.markdown(f"### {number}")

            with right:
                st.markdown(f"**{heading}**")
                st.caption(description)

    st.divider()

    # TECHNOLOGIES

    st.markdown("### Technology Stack")

    st.write("""
    DataFlow uses Python-based data-processing libraries
    and a lightweight web framework to provide its
    spreadsheet-cleaning functionality.
    """)

    tech_col1, tech_col2 = st.columns(2)

    with tech_col1:

        show_metric("PROGRAMMING LANGUAGE", "Python")

        show_metric("DATA PROCESSING", "Pandas")

    with tech_col2:

        show_metric("EXCEL FILE HANDLING", "OpenPyXL")

        show_metric("WEB APPLICATION", "Streamlit")

    st.divider()

    # SCOPE AND LIMITATIONS

    st.markdown("### Current Scope")

    st.write("""
    The current version supports Excel .xlsx uploads,
    duplicate-row removal, whitespace trimming, missing
    value detection and basic email-format validation.

    It does not automatically fill missing values,
    guarantee that an email address exists, or perform
    advanced statistical anomaly detection.

    These capabilities can be considered for future
    versions of the application.
    """)

    st.divider()

    # FUTURE ENHANCEMENTS

    st.markdown("### Future Enhancements")

    future_features = [
        "Automatic handling of missing values.",
        "Support for additional spreadsheet formats.",
        "Customisable data-cleaning rules.",
        "Advanced data validation.",
        "Visual data-quality dashboards.",
        "More detailed downloadable reports."
    ]

    for feature in future_features:
        st.markdown(f"- {feature}")

    st.divider()

    # PROJECT SUMMARY

    st.markdown("### Project Summary")

    st.write("""
    DataFlow brings spreadsheet upload, data cleaning,
    validation, analysis and report generation together
    in one accessible application.

    Its modular Python implementation makes it suitable
    for further development into a more comprehensive
    spreadsheet data-management solution.
    """)



# =====================================================
# FOOTER
# =====================================================

footer_html = """
<div class="footer">
    DataFlow | Excel Data Cleaner & Report Generator
    <br><br>
    Built using Python, Pandas, OpenPyXL and Streamlit
</div>
"""

st.divider()

st.markdown(
    dedent(footer_html),
    unsafe_allow_html=True
)
