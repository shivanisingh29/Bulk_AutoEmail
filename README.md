##  --------  Bulk AutoEmail Sending --------


## Bulk Email Sender (Streamlit + Python)

## Project Overview

This project is a Bulk Email Sender Web Application built using Python, Streamlit, and smtplib. It allows users to send emails to multiple recipients at once with a clean and interactive UI.


---

## Features 

• Send emails to multiple recipients

• User-friendly Streamlit interface

• Progress bar for email sending status

• Error handling for failed emails

• Delay mechanism to avoid spam detection



---

## Tech Stack 

• Python

• Streamlit

• smtplib (SMTP Protocol)

• Time module



---

## Project Structure 

project/
│── app.py
│── config.py
│── README.md


---

## Setup Instructions  

1. Clone the Repository

git clone <your-repo-link>
cd project

2. Install Dependencies

pip install streamlit

3. Create config.py File

EMAIL_ADDRESS = "your_email@gmail.com"
APP_PASSWORD = "your_app_password"

>  Use Gmail App Password instead of your real password.




---

## Run the Application 

• streamlit run app.py


---

## How to Use 

1. Enter multiple email addresses (comma separated)


2. Enter subject and message


3. Click on Send Bulk Email


4. Track progress using the progress bar




---

## Important Notes 

• Gmail may block too many emails in a short time

• Always use delay (time.sleep()) to prevent spam detection

• Ensure correct email format



---

## Future Improvements 

• CSV file upload for email list
   cv=st.file_uploader("Attach your CV",type=["pdf","docx"])           
   if cv is not None:
      st.success(f"{cv} uploaded successfully")

• Personalized email content (Name-based)

• Attachment support

• Scheduled email sending

• Email logs storage





---

## Resume Description 

Developed a bulk email sender web application using Streamlit and Python, enabling automated email delivery to multiple recipients with progress tracking and error handling.


---

## Author

Shivani Singh


