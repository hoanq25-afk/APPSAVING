
import streamlit as st
import pandas as pd
from datetime import datetime
import io

# ==========================================
# CẤU HÌNH ỨNG DỤNG
# ==========================================

st.set_page_config(
    page_title="Tính lãi tiền gửi tiết kiệm",
    page_icon="🏦",
    layout="wide"
)

# ==========================================
# GIAO DIỆN CSS
# ==========================================

st.markdown("""
<style>
    .main {
        background-color: #f5f7fb;
    }

    .header {
        background: linear-gradient(90deg, #123c69, #1e6091);
        padding: 25px;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin-bottom: 25px;
    }

    .result-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e0e5ec;
        text-align: center;
        min-height: 120px;
    }

    .result-title {
        color: #64748b;
        font-size: 15px;
    }

    .result-value {
        color: #123c69;
        font-size: 25px;
        font-weight: bold;
        margin-top: 10px;
    }

    .profit {
        color: #159957;
    }

    .footer {
        text-align: center;
        color: #888888;
        padding: 20px;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# HÀM ĐỊNH DẠNG TIỀN TỆ
# ==========================================

def format_money(value):
    return "{:,.0f} VNĐ".format(value)


# ==========================================
# HÀM TÍNH LÃI
# ==========================================

def calculate_interest(
    principal,
    annual_rate,
    months,
    interest_type,
    frequency
):
    """
    principal: Số tiền gốc
    annual_rate: Lãi suất năm (%)
    months: Thời hạn gửi (tháng)
    interest_type: simple hoặc compound
    frequency: Chu kỳ ghép lãi
    """

    rate = annual_rate / 100
    years = months / 12

    # Lãi đơn
    if interest_type == "Lãi đơn":
        interest = principal * rate * years
        total = principal + interest

    # Lãi kép
    else:
        if frequency == "Hàng ngày":
            n = 365
        elif frequency == "Hàng tháng":
            n = 12
        elif frequency == "Hàng quý":
            n = 4
        else:
            n = 1

        total = principal * (1 + rate / n) ** (n * years)
        interest = total - principal

    return interest, total


# ==========================================
# TIÊU ĐỀ
# ==========================================

st.markdown("""
<div class="header">
    <h1>🏦 ỨNG DỤNG TÍNH LÃI TIỀN GỬI TIẾT KIỆM</h1>
    <p>Công cụ tính toán tiền gốc - tiền lãi - tổng tiền đáo hạn</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# NHẬP THÔNG TIN
# ==========================================

st.subheader("📋 1. Thông tin tiền gửi")

col1, col2 = st.columns(2)

with col1:

    principal = st.number_input(
        "Số tiền gửi ban đầu (VNĐ)",
        min_value=100000.0,
        value=100000000.0,
        step=1000000.0,
        format="%.0f"
    )

    annual_rate = st.number_input(
        "Lãi suất ngân hàng (%/năm)",
        min_value=0.0,
        max_value=100.0,
        value=5.0,
        step=0.1
    )

with col2:

    duration = st.number_input(
        "Thời hạn gửi",
        min_value=1,
        max_value=600,
        value=12,
        step=1
    )

    duration_unit = st.selectbox(
        "Đơn vị thời hạn",
        ["Tháng", "Năm"]
    )

    months = duration if duration_unit == "Tháng" else duration * 12


st.divider()

st.subheader("⚙️ 2. Phương pháp tính lãi")

interest_type = st.radio(
    "Chọn hình thức tính lãi",
    ["Lãi đơn", "Lãi kép"],
    horizontal=True
)

if interest_type == "Lãi kép":

    frequency = st.selectbox(
        "Chu kỳ ghép lãi",
        [
            "Hàng ngày",
            "Hàng tháng",
            "Hàng quý",
            "Hàng năm"
        ],
        index=1
    )

else:
    frequency = "Không áp dụng"


# ==========================================
# NÚT TÍNH TOÁN
# ==========================================

st.divider()

if st.button("🧮 TÍNH TIỀN LÃI", type="primary", use_container_width=True):

    if principal <= 0:
        st.error("Số tiền gửi phải lớn hơn 0.")

    elif annual_rate < 0:
        st.error("Lãi suất không hợp lệ.")

    else:

        interest, total = calculate_interest(
            principal,
            annual_rate,
            months,
            interest_type,
            frequency
        )

        # ==================================
        # HIỂN THỊ KẾT QUẢ
        # ==================================

        st.success("Tính toán thành công!")

        st.subheader("📊 3. Kết quả tính toán")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="result-card">
                <div class="result-title">💰 Tiền gốc ban đầu</div>
                <div class="result-value">
                    {format_money(principal)}
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="result-card">
                <div class="result-title">📈 Tổng tiền lãi</div>
                <div class="result-value profit">
                    {format_money(interest)}
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="result-card">
                <div class="result-title">🏆 Tổng tiền đáo hạn</div>
                <div class="result-value">
                    {format_money(total)}
                </div>
            </div>
            """, unsafe_allow_html=True)

        # ==================================
        # BẢNG CHI TIẾT
        # ==================================

        st.markdown("### Chi tiết khoản tiền gửi")

        result_data = {
            "Nội dung": [
                "Số tiền gốc ban đầu",
                "Lãi suất (%/năm)",
                "Thời hạn gửi (tháng)",
                "Hình thức tính lãi",
                "Chu kỳ ghép lãi",
                "Tổng tiền lãi",
                "Tổng tiền nhận khi đáo hạn"
            ],
            "Giá trị": [
                format_money(principal),
                f"{annual_rate:.2f}%",
                months,
                interest_type,
                frequency,
                format_money(interest),
                format_money(total)
            ]
        }

        df = pd.DataFrame(result_data)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        # ==================================
        # BIỂU ĐỒ
        # ==================================

        st.markdown("### 📉 Cơ cấu tiền nhận được")

        chart_data = pd.DataFrame({
            "Khoản mục": ["Tiền gốc", "Tiền lãi"],
            "Số tiền": [principal, interest]
        })

        st.bar_chart(
            chart_data.set_index("Khoản mục")
        )

        # ==================================
        # XUẤT BÁO CÁO CSV
        # ==================================

        csv_data = df.to_csv(
            index=False,
            encoding="utf-8-sig"
        )

        st.download_button(
            label="📥 TẢI BÁO CÁO KẾT QUẢ (CSV)",
            data=csv_data,
            file_name="bao_cao_tien_gui_tiet_kiem.csv",
            mime="text/csv",
            use_container_width=True
        )

        # ==================================
        # GHI CHÚ
        # ==================================

        st.info(
            "Lưu ý: Kết quả là số liệu mô phỏng theo công thức "
            "lãi đơn hoặc lãi kép. Chưa bao gồm thuế, phí, "
            "quy tắc làm tròn và điều kiện riêng của từng ngân hàng."
        )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div class="footer">
    <b>Ứng dụng tính lãi tiền gửi tiết kiệm</b><br>
    Công cụ hỗ trợ lập kế hoạch tài chính cá nhân<br>
    © 2026 - Python & Streamlit
</div>
""", unsafe_allow_html=True)
