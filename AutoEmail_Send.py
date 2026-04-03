import streamlit as st
import smtplib
import config

st.title("Email sending Automation")

# Inputs

receiver_email=st.text_input('Enter receiver emails (comma separated): ').split(",")
subject=st.text_input('Enter subject: ')
message=st.text_area('Enter message: ')

# send button
if st.button("Send Email"):
    if receiver_email and subject and message:
        try:
            sender_email=config.EMAIL_ADDRESS
            password=config.APP_PASSWORD
            text=f"Subject: {subject}\n\n{message}"



            server=smtplib.SMTP("smtp.gmail.com",587)
            server.starttls()
            server.login(sender_email,password)
            server.sendmail(sender_email,receiver_email,text)
            server.quit()
            st.success(f"Email sent successfully{receiver_email}")
        except Exception as e:
            st.error(f"Failed to send email to {receiver_email} error: {e}")
    else:
        st.warning(f"Email sent successfully{receiver_email}")

























