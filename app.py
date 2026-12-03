import streamlit as st
import streamlit.components.v1 as components

# --- ตั้งค่าหน้าเว็บให้เต็มจอ ---
st.set_page_config(page_title="ระบบซ่อมบำรุงมอเตอร์", layout="wide")

# --- 1. ตั้งค่ารหัสช่างเทคนิคในแผนก ---
TECHNICIANS = {
    "TECH01": "ช่างสมชาย (แผนกเครื่องกล)",
    "TECH02": "ช่างวิชัย (แผนกไฟฟ้า)",
    "ADMIN99": "หัวหน้าแผนกซ่อมบำรุง"
}

# --- 2. หน้าแรก: บังคับใส่รหัสช่างก่อน ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("🔒 ระบบตรวจสอบและซ่อมบำรุงมอเตอร์ไฟฟ้า")
    st.warning("จำกัดสิทธิ์เฉพาะช่างเทคนิคในแผนกเท่านั้น กรุณากรอกรหัสประจำตัวเพื่อเข้าดูข้อมูล")
    
    pin = st.text_input("รหัสประจำตัวช่าง (Technician Code)", type="password")
    if st.button("เข้าสู่ระบบ"):
        if pin in TECHNICIANS:
            st.session_state.logged_in = True
            st.session_state.tech_name = TECHNICIANS[pin]
            st.rerun()
        else:
            st.error("❌ รหัสไม่ถูกต้อง ไม่มีสิทธิ์เข้าถึงระบบ")

# --- 3. หน้าที่สอง: ใส่รหัสผ่านแล้ว -> แสดงกราฟของเพื่อน + เครื่องมือช่าง ---
else:
    col1, col2 = st.columns([4, 1])
    with col1:
        st.success(f"✅ ผู้ใช้งานปัจจุบัน: {st.session_state.tech_name}")
    with col2:
        if st.button("ออกจากระบบ (Logout)"):
            st.session_state.logged_in = False
            st.rerun()

    # แถบเครื่องมือซ่อมบำรุงสำหรับช่าง
    st.subheader("🔧 แผงควบคุมการซ่อมบำรุง")
    if st.button("ยืนยันการเข้าตรวจสอบ / รีเซ็ตสถานะแจ้งเตือน"):
        st.info(f"บันทึกผู้รับผิดชอบงาน: {st.session_state.tech_name} เรียบร้อยแล้ว")

    st.divider()

    # แสดงกราฟสดจาก ThingSpeak ของเพื่อน (Channel ID: 3608168)
    st.subheader("📊 หน้าจอติดตามสถานะมอเตอร์แบบเรียลไทม์")
    
    chart1, chart2 = st.columns(2)
    with chart1:
        st.caption("สถานะมอเตอร์ (0=ปกติ, 1=ไม่สมดุล, 2=เพลาเยื้อง, 3=ลูกปืนเสีย)")
        components.iframe("https://thingspeak.com/channels/3608168/charts/1?bgcolor=%23ffffff&color=%23d62020&dynamic=true&results=60&type=line", height=300)
        
    with chart2:
        st.caption("ค่าความสั่นสะเทือนสูงสุด (Max Amplitude)")
        components.iframe("https://thingspeak.com/channels/3608168/charts/2?bgcolor=%23ffffff&color=%23d62020&dynamic=true&results=60&type=line", height=300)