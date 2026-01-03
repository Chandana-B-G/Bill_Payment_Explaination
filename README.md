Bill Payment & Explanation System

Project Overview

Many customers struggle to understand sudden changes in their electricity bills and often need flexible payment options. This leads to confusion, delayed payments, and increased customer support calls.

The Bill Payment & Explanation System solves this problem by allowing users to:

Upload current and previous electricity bills
Automatically extract bill details using OCR
Compare bills month-to-month
Ask questions about bill changes
Receive AI-generated explanations and money-saving tips
Pay bills securely using an integrated payment gateway

Flow of Execution

1.Upload Bills

    User uploads:
        Current electricity bill image
        Previous electricity bill image

2.Extract Bill Data

    Tesseract OCR reads text from images
    Bill components are extracted (units, charges, tax, late fee)

3.Calculate & Compare

    Total bill amount is calculated
    Current bill is compared with previous bill
    Differences are shown in a clear table format

4.Ask Question

    User asks a question (e.g., “Why did my bill increase?”)
    Question and bill context are sent to the AI model

5:AI Explanation

    AI explains the reason for changes in bullet points
    Money-saving suggestions are provided

6.Payment

    User selects a payment method
    Razorpay order is created
    User completes payment securely

Tech Stack Used:

Frontend
    HTML
    CSS
    JavaScript

Backend
    Python
    Flask

OCR
    Tesseract OCR
    PyTesseract

AI / LLM
    Groq API
    LLaMA 3.1 model

Payment Gateway
    Razorpay

Utilities
    Requests
    Python-dotenv

OCR Setup (Important):

This project uses Tesseract OCR to read text from bill images.

Step 1: Download Tesseract

    Official Windows installer:
    👉 https://github.com/UB-Mannheim/tesseract/wiki

Step 2: Install Python Wrapper
    pip install pytesseract

Step 3: Ensure Tesseract is in PATH

    (or installed at C:\Program Files\Tesseract-OCR\tesseract.exe)


Environment Variables

    Create a .env file in the project root:

    GROQ_API_KEY=your_groq_api_key
    RAZORPAY_KEY_ID=your_razorpay_key_id
    RAZORPAY_KEY_SECRET=your_razorpay_key_secret

⚠️ Do not commit .env to GitHub
(It is already ignored via .gitignore)


Security Practices
    API keys are stored using environment variables
    .env file is excluded from GitHub
    No sensitive data is exposed on the frontend
    Razorpay handles secure payment processing


How This Solves the Customer Problem

    Explains bill changes clearly
    Reduces confusion and support calls
    Encourages on-time payments
    Provides actionable money-saving suggestions
    Improves overall payment completion rates