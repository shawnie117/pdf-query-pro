# PDF Query Pro

An interactive chat application that allows you to upload PDF documents and ask questions about their content using AI.

## Features
- **Instant Analysis:** Quickly parses PDF content.
- **Context-Aware Chat:** Ask complex questions and get accurate answers based on the document.
- **Multi-Page Support:** Handles large documents efficiently.
- **Clean UI:** Simple and intuitive interface built with Streamlit.

## Tech Stack
- **Frontend/Backend:** Streamlit
- **AI Model:** Google Gemini 1.5 Flash
- **PDF Parsing:** PyPDF2

## Setup Instructions
1. Navigate to the project folder.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file and add your Google API Key:
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```
4. Run the application:
   ```bash
   streamlit run app.py
   ```

## Deployment
This project can be easily deployed on **Streamlit Community Cloud** or **Render**. Ensure you set the `GOOGLE_API_KEY` in your deployment platform's environment variables.
