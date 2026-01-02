# Bill Payment & Explanation System

Project Overview – Bill Payment & Explanation System
Many customers struggle to understand sudden changes in their electricity bills and often require flexible payment options. This leads to increased customer support calls and delayed payments. The Bill Payment & Explanation System is designed to solve this problem by providing clear bill explanations, intelligent comparisons, and easy payment options through a single web-based platform.

The system takes the user’s current and previous electricity bills as input and processes them using OCR and backend logic to extract bill components such as units consumed, charges, taxes, and total amount. It then calculates the bill amount, compares it with the previous month’s bill, and identifies the reasons for any increase or decrease.

Using an AI-powered language model, the system explains bill line items in simple terms, answers user questions (for example, “Why did my bill increase?”), and suggests money-saving adjustments to reduce future bills. This improves transparency and helps customers make informed decisions.

Finally, the system provides multiple payment methods and integrates with a payment processor to allow users to complete bill payments securely and conveniently.

Overall, this project reduces confusion around billing, improves payment rates, and minimizes the need for customer support intervention.


LOW OF EXECUTION

User opens the web application in the browser.

User uploads:

Current electricity bill image
Previous electricity bill image

Backend processes the uploaded images:

OCR (Tesseract) extracts bill text and amounts
Total bill amount is identified from each bill

Bill Comparison:

Current bill amount is compared with the previous bill
Difference in amount is calculated
Summary details are shown to the user

Bill Explanation:

User asks a question (e.g., "Why did my bill increase?")
The question and bill data are sent to the AI model
AI explains the increase in simple bullet points
Money-saving suggestions are provided

Payment:

User clicks the Pay button
Razorpay order is created
User completes payment securely

TECH STACK USED

Frontend:
HTML
CSS
JavaScript

Backend:
Python
Flask

OCR:
Tesseract OCR
PyTesseract (Python wrapper)

AI / LLM:
Groq API
LLaMA 3.1 model

Payment Gateway:
Razorpay

Other Tools:
Requests (API calls)
Python-dotenv (environment variable management)



OCR SETUP (IMPORTANT)

This project uses Tesseract OCR to read text from bill images.

Download Tesseract OCR from the official source:
https://github.com/UB-Mannheim/tesseract/wiki

Install Tesseract and add it to the system PATH.

Install PyTesseract in Python:
pip install pytesseract


SECURITY PRACTICES

API keys are stored in environment variables using a .env file
The .env file is not committed to GitHub
No sensitive information is exposed in frontend code