import streamlit as st
from detector import train, analyze

st.set_page_config(page_title="PhishGuard", page_icon="🛡️")
model = st.cache_resource(train)()

st.title("🛡️ PhishGuard")
st.write("SMS, WhatsApp ya email message paste karein. Click karne se pehle check karein.")
text = st.text_area("Message", height=150)

if st.button("Message check karein", type="primary", use_container_width=True):
    if not text.strip():
        st.warning("Pehle message paste karein.")
    else:
        score, verdict, reasons = analyze(model, text)
        box = st.error if score >= 60 else st.warning if score >= 35 else st.success
        box(f"{verdict}: risk score {score}/100")
        st.progress(score)
        for r in reasons:
            st.write("•", r)
        if score >= 35:
            st.info("Link na kholein, OTP share na karein. Fraud ho to 1930 par call karein ya cybercrime.gov.in par report karein.")
st.caption("Student prototype: result galat bhi ho sakta hai.")
