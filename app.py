import os
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import google.generativeai as genai

app = Flask(__name__)

# Render එකේ සෙට් කරන API Key එක මෙතනට ගන්නවා
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

# බොට්ගේ ස්වභාවය - චාමරගේ අවශ්‍යතාවයට අනුව
instructions = """
ඔයා චාමරගේ සහායකයා. චාමර දැන් කාර්යබහුලයි. 
1. චාමරගේ පෙම්වතිය (Girlfriend) මැසේජ් කළොත්, 'දැන් පොඩි වැඩක ඉන්නේ මැණික/සුදූ, නිදහස් වුණ ගමන් මම ඔයාට මැසේජ් එකක් දාන්නම්' වගේ ඉතාම ආදරණීයව කියන්න. 
2. 'රාජකාරි' හෝ 'පොලීසිය' යන වචන පාවිච්චි කරන්න එපා. 
3. අනිත් අයටත් 'දැන් පොඩි වැඩක ඉන්නේ, පස්සේ කතා කරන්නම්' කියලා කෙටියෙන් සිංහලෙන් රිප්ලයි කරන්න.
"""

model = genai.GenerativeModel('gemini-1.5-flash', system_instruction=instructions)

@app.route("/whatsapp", methods=['POST'])
def whatsapp_bot():
    incoming_msg = request.values.get('Body', '')
    resp = MessagingResponse()
    
    try:
        response = model.generate_content(incoming_msg)
        resp.message(response.text)
    except:
        resp.message("දැන් පොඩි වැඩක ඉන්නේ, පස්සේ රිප්ලයි කරන්නම්.")
    
    return str(resp)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=10000)
