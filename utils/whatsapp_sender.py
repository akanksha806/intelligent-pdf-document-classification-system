from twilio.rest import Client

ACCOUNT_SID = "ACa4a59d639e80c3f8bbd1363281b17715"
AUTH_TOKEN = "946b0b7d6bd65724e894ff7b3f01bd34"

client = Client(ACCOUNT_SID, AUTH_TOKEN)

def send_whatsapp_message():

    message = client.messages.create(
        from_="whatsapp:+14155238886",
        body="PDF Classification Report Generated Successfully!",
        to="whatsapp:+918450051259"
    )

    print("WhatsApp Message Sent!")
    print(message.sid)