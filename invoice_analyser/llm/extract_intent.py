from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain


def extract_invoice_intent(email_body):
    prompt = PromptTemplate(
        input_variables=["email_body"],
        template="""
        Extract the following from this email:
        1. Total invoice amount
        2. Invoice period (start and end)
        3. Carrier name
        Email:
        {email_body}
        Return as JSON with keys: total_amount, period, carrier_name.
        """,
    )
    llm = OpenAI(temperature=0)
    chain = LLMChain(llm=llm, prompt=prompt)
    result = chain.run(email_body=email_body)
    return result


if __name__ == "__main__":
    # Example usage
    email_body = "Carrier X claims $50,000 for October 2023."
    print(extract_invoice_intent(email_body))
