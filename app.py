import streamlit as st
import base64
import json

st.set_page_config(page_title="JWT Decoder")

st.title("JWT Decoder")
st.write("Decode and inspect a JSON web token.")

token =st.text_input("JWT TOKEN")

if token:
    parts = token.split(".")

    if len(parts) != 3:
        st.error("Invalid JWT: A JWT must have 3 parts Header + Payload + Signature")
    else:
        header = parts[0]
        payload = parts[1]
        signature = parts[2]

        try:
            padding = "=" * (-len(header)%4)

            decoded_header = base64.urlsafe_b64decode( header + padding)
            header_data = json.loads(decoded_header) 


            payload_padding = "=" * (-len(payload)%4)

            decoded_payload = base64.urlsafe_b64decode( payload + payload_padding)
            payload_data = json.loads(decoded_payload)
            st.success("Valid JWT credentials")

            st.subheader("Decoded Header:")
            st.json(header_data)

            st.subheader("Payload")
            st.json(payload_data)

            st.subheader("Signature")
            st.code(signature)

        except Exception:
            st.error("Unable to Decode JWT.Please check the token")

        