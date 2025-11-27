from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.output_parsers import StructuredOutputParser
from langchain.prompts import PromptTemplate


def generate_dispute_email(
    carrier_name,
    invoice_number,
    destination_name,
    carrier_rate,
    our_rate,
    minutes,
    reason,
):
    prompt = PromptTemplate(
        input_variables=[
            "carrier_name",
            "invoice_number",
            "destination_name",
            "carrier_rate",
            "our_rate",
            "minutes",
            "reason",
        ],
        template="""
        Write a formal dispute email for the following:
        - Carrier: {carrier_name}
        - Invoice #: {invoice_number}
        - Disputed line: {destination_name}, Carrier rate: {carrier_rate}, Our rate: {our_rate}, Minutes: {minutes}
        - Reason: {reason}
        Format as a business email.
        """,
    )
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
    parser = StructuredOutputParser.from_response_schemas([])
    email_text = llm(
        prompt.format(
            carrier_name=carrier_name,
            invoice_number=invoice_number,
            destination_name=destination_name,
            carrier_rate=carrier_rate,
            our_rate=our_rate,
            minutes=minutes,
            reason=reason,
        )
    )
    return email_text


if __name__ == "__main__":
    print(
        generate_dispute_email(
            "Carrier X",
            "999",
            "Destination X",
            "0.06",
            "0.05",
            "12000",
            "Volume qualifies for lower rate",
        )
    )
