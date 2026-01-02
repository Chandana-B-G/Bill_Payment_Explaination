from ollama_client import call_llm
from tools.billing import extract_bill_amount
from tools.analytics import analyze_usage
from tools.payment import process_payment
import json

def run_llm_task(payment_method=None):
    prompt = """ Explain this bill simply: ... """

    response = call_llm(prompt)
    print(response)
    return response, None
