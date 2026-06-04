from twilio.rest import Client

ACCOUNT_SID = "ACa4a59d639e80c3f8bbd1363281b17715"
AUTH_TOKEN = "ed2c5957fa61af12b55655a5af7cff4b"

client = Client(ACCOUNT_SID, AUTH_TOKEN)

def send_whatsapp_message():

    message = client.messages.create(
    from_="whatsapp:+14155238886",
    to="whatsapp:+918450051259",
    body="PDF Classification Report",
    media_url=[
        "https://raw.githubusercontent.com/akanksha806/intelligent-pdf-document-classification-system/main/output/classification_report.pdf"
    ]
)

    print("WhatsApp PDF Sent!")
    print(message.sid)