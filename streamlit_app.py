
import streamlit as st
import pandas as pd
import re
import io

st.set_page_config(
    page_title="ARASU AI",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #f5f8fc;
}
.block-container {
    max-width: 1000px;
    padding-top: 2rem;
}
h1 {
    color: #173b70;
}
</style>
""", unsafe_allow_html=True)

st.title("🚀 ARASU AI")
st.subheader("OK WIN – Historical Results Analyzer")

st.info(
    "Analytics tool only. Historical patterns cannot guarantee "
    "future game results."
)

st.markdown("---")

st.header("📥 Upload Your Results")

tab1, tab2 = st.tabs([
    "📝 Paste Text",
    "📂 Upload File"
])

raw_text = ""

with tab1:
    raw_text = st.text_area(
        "Paste historical numbers",
        placeholder="3, 7, 1, 9, 4, 6, 2, 8, 5, 0",
        height=180
    )

with tab2:
    uploaded_file = st.file_uploader(
        "Upload TXT or CSV",
        type=["txt", "csv"]
    )

    if uploaded_file is not None:
        try:
            content = uploaded_file.getvalue().decode("utf-8-sig")

            if uploaded_file.name.endswith(".txt"):
                raw_text = content
            else:
                csv_df = pd.read_csv(io.StringIO(content))

                st.write("CSV Preview")
                st.dataframe(
                    csv_df.head(),
                    use_container_width=True
                )

                column = st.selectbox(
                    "Select number column",
                    csv_df.columns
                )

                raw_text = " ".join(
                    csv_df[column].astype(str).tolist()
                )

        except Exception as e:
            st.error(f"File reading error: {e}")

st.markdown("---")

if st.button("🔍 ANALYSE RESULTS", type="primary",
             use_container_width=True):

    # Extract only standalone single-digit values.
    tokens = re.findall(r"(?<!\d)\d(?!\d)", raw_text)

    if not tokens:
        st.error("Please enter valid single-digit results.")
        st.stop()

    numbers = [int(x) for x in tokens]

    df = pd.DataFrame({
        "Round": range(1, len(numbers) + 1),
        "Number": numbers
    })

    df["Size"] = df["Number"].apply(
        lambda x: "BIG" if x >= 5 else "SMALL"
    )

    st.success(f"Successfully analysed {len(numbers)} results!")

    st.header("📊 Overview")

    big_count = (df["Size"] == "BIG").sum()
    small_count = (df["Size"] == "SMALL").sum()

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Results", len(df))
    c2.metric("BIG", int(big_count))
    c3.metric("SMALL", int(small_count))

    st.markdown("---")

    st.header("📈 Big / Small Distribution")

    size_counts = df["Size"].value_counts()

    st.bar_chart(size_counts)

    st.write("Big percentage:",
             round(big_count / len(df) * 100, 2), "%")

    st.write("Small percentage:",
             round(small_count / len(df) * 100, 2), "%")

    st.markdown("---")

    st.header("🔢 Number Frequency")

    frequency = (
        df["Number"]
        .value_counts()
        .reindex(range(10), fill_value=0)
        .sort_index()
    )

    st.bar_chart(frequency)

    st.markdown("---")

    st.header("🧠 Recent Results")

    recent_count = min(10, len(df))
    recent = df.tail(recent_count)

    st.write("Last", recent_count, "results")

    st.dataframe(
        recent.iloc[::-1],
        use_container_width=True,
        hide_index=True
    )

    recent_big = (recent["Size"] == "BIG").sum()
    recent_small = (recent["Size"] == "SMALL").sum()

    r1, r2 = st.columns(2)

    r1.metric("Recent BIG", int(recent_big))
    r2.metric("Recent SMALL", int(recent_small))

    st.markdown("---")

    st.header("📋 Complete History")

    st.dataframe(
        df.iloc[::-1],
        use_container_width=True,
        hide_index=True
    )

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Analysis CSV",
        data=csv_data,
        file_name="arasu_ai_analysis.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.caption(
        "ARASU AI | Historical statistics only. "
        "No guaranteed predictions."
    )

else:
    st.info(
        "Paste your historical results or upload a file, "
        "then tap ANALYSE RESULTS."
    )
    
