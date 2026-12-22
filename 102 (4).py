import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="BOOKING TRAVEL THAILAND",
    page_icon=" ✈️"
)

#กำหนดราคาตั๋วท่องเที่ยว 3 จังหวัด
prices = {
    "เชียงใหม่": 1500,
    "ภูเก็ต": 2500,
    "พระนครศรีอยุธยา": 800
}

#แสดงหัวข้อเว็บไซต์
st.title("✈️ BOOKING TRAVEL THAILAND")
st.write("ระบบจองตั๋วท่องเที่ยว 3 จังหวัด")

st.divider()

#แสดงแพ็กเกจท่องเที่ยว 3 จังหวัด
st.subheader("แพ็กเกจท่องเที่ยว 3 จังหวัด")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("🏔️ เชียงใหม่")
  st.write("1,500 บาท")

with col2:
  st.info("🏝️ ภูเก็ต")
  st.write("2,500 บาท")

with col3:
  st.info("🏛️ พระนครศรีอยุธยา")
  st.write("800 บาท")

st.divider()

#แบบฟอร์มจองตั๋ว
st.subheader("แบบฟอร์มจองตั๋ว")
name = st.text_input("ชื่อผู้จอง")
ticket = st.selectbox(
   "เลือกจังหวัดที่ต้องการเดินทาง",
    ["เชียงใหม่", "ภูเก็ต", "พระนครศรีอยุธยา"]
)
quantity = st.number_input("วันที่เดินทาง"
    "จำนวนผู้เดินทาง (ท่าน)",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาตั๋ว
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อท่าน:", f"{price:,}", "บาท")
st.write("จำนวน:", quantity, "ท่าน")
st.subheader(f"ยอดรวม {total:,} บาท")
st.divider()
# การยืนยันการจอง
if st.button("ยืนยันการจองตั๋ว"):
    if name.strip() == "":
        st.error("กรุณากรอกชื่อผู้จอง")
    else:
        st.success("จองตั๋วท่องเที่ยวเรียบร้อยแล้ว!")

        st.subheader("สรุปข้อมูลการจอง")

        st.write("ชื่อผู้จอง:", name)
        st.write("จังหวัดที่เดินทาง:เชียงใหม่", ticket)
        st.write("วันที่เดินทาง:", travel_date.strftime("%d/%m/%Y"))
        st.write("จำนวน:", quantity, "ท่าน")
        st.write("ราคาต่อท่าน:", f"{price:,}", "บาท")

        st.success(f"ยอดชำระ {total:,} บาท")

st.caption("BOOKING TRAVEL THAILAND")
