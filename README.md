# Plivo Multi-Level IVR Demo

A multi-level Interactive Voice Response (IVR) system built with Plivo Voice API for automated phone interactions.

## Overview

This project demonstrates a two-level IVR menu system that:
- Initiates outbound calls programmatically
- Provides bilingual language selection (English/Spanish)
- Routes callers through interactive menu options
- Supports audio playback and call forwarding

## Features

- **Outbound Call Initiation**: Trigger calls via API endpoint
- **Multi-Level Menu Navigation**: Two-tier menu structure (Language → Action)
- **Bilingual Support**: English and Spanish language options
- **Call Actions**: Play audio messages, forward calls, or disconnect
- **REST API Integration**: Uses Plivo Voice API for call handling

## Tech Stack

- Python 3.x
- Flask (Web framework)
- Plivo SDK (Voice API)
- ngrok (Local tunneling for webhooks)

## Setup Instructions

### Prerequisites
- Python 3.x installed
- Plivo account with Auth ID and Auth Token
- ngrok installed (for local development)

### Installation

1. Clone the repository:

git clone https://github.com/saumyaawakchaure/plivo-ivr-demo.git
cd plivo-ivr-demo

2. Create virtual environment:


python -m venv venv
venv\Scripts\activate  

3. Install dependencies:

pip install -r requirements.txt

4. Configure credentials in app.py:

python
PLIVO_AUTH_ID = "your_auth_id"
PLIVO_AUTH_TOKEN = "your_auth_token"

Running the Application

1. Start the Flask server:

python app.py

2. In a new terminal, start ngrok:

ngrok http 5000

3. Use the ngrok URL as your webhook endpoint in Plivo

Project Structure:
plivo-ivr-demo/
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
├── .gitignore         # Git ignore rules
└── README.md          # Project documentation

Usage:
Trigger an outbound call by accessing the appropriate endpoint, which initiates the IVR flow with language selection followed by action menu.

Author:
Saumyaa Wakchaure

Purpose:
Technical assignment for Forward Deployed Engineer position at Plivo.