JWT Decoder

A simple JWT Decoder built with Python and Streamlit.

This project allows you to paste a JSON Web Token (JWT) and inspect its Header, Payload, and Signature.

Features
Split JWT into Header, Payload, and Signature
Decode Base64URL-encoded Header
Decode Base64URL-encoded Payload
Restore missing Base64URL padding
Convert decoded JSON into readable data
Display decoded Header and Payload
Display JWT Signature
Handle invalid JWT input
Tech Stack
Python
Streamlit
Base64 / Base64URL
JSON
How JWT Works

A JWT consists of three parts:

Header.Payload.Signature

Screenshot
![JWT Decoder Screenshot](assests/screenshot.png)

Project Structure

jwt-decoder/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── assets/
    └── screenshot.png


Running Locally

1. Clone the repository
git clone https://github.com/ShivanshPokhriyal/jwt-decoder.git
2. Navigate to the project
cd jwt-decoder
3. Create a virtual environment
python -m venv venv
4. Activate the virtual environment

Windows:

venv\Scripts\activate
5. Install dependencies
pip install -r requirements.txt
6. Run the application
streamlit run app.py


Example JWT

eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjMifQ.test
Header
{
  "alg": "HS256"
}
Payload
{
  "sub": "123"
}
Signature
test

Important Note

This project is a JWT decoder and inspector.

It does not:

Verify JWT signatures
Authenticate users
Validate whether a JWT was actually issued by a trusted server

JWT Header and Payload data are Base64URL-encoded, not encrypted. Anyone who has the token can decode these parts.

Learning Outcomes

Through this project, I learned:

JWT structure
Header, Payload, and Signature
Base64 encoding and Base64URL encoding
Base64 padding
Encoding vs decoding
JSON parsing with Python
Error handling
Building a simple Streamlit application