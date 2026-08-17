# JWT Decoder

A simple JWT Decoder built with Python and Streamlit.

This project allows you to paste a JSON Web Token and inspect its Header, Payload, and Signature.

## Features

- Split JWT into Header, Payload, and Signature
- Decode Base64URL-encoded Header
- Decode Base64URL-encoded Payload
- Restore missing Base64URL padding
- Display decoded JSON
- Handle invalid JWT input

## Tech Stack

- Python
- Streamlit
- Base64 / Base64URL
- JSON

## How JWT Works

A JWT has three parts:

```text
Header.Payload.Signature