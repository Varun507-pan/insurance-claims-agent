
///////Varun Devi
Junior Software Developer Candidate/////


//....Project Overview

This project is a lightweight AI-based insurance claims processing system that automatically reads FNOL (First Notice of Loss) documents such as PDFs or text files.

The system extracts important claim information, identifies missing data, classifies the claim, and recommends the correct workflow with a short explanation.

This helps automate manual insurance claim processing and improves efficiency.//

///.....Problem Statement

Insurance companies receive many claim documents manually.
The goal of this project is to automate:

Extracting key information from insurance claim documents

Detecting missing or inconsistent data

Classifying claims automatically

Routing claims to the correct workflow

Providing reasoning for the routing decision....////

////...Tech Stack Used
Backend

Python

FastAPI (API framework)

Uvicorn (server runner)

pdfplumber (PDF text extraction)

Regex (field extraction logic)

Pydantic (data validation)

Frontend

React (JSX with Vite)

Axios (API communication).....///

/////.....How It Works (Simple Explanation)

User uploads a claim PDF or text file

Backend extracts text from the document

Important claim fields are detected

Missing required fields are identified

Routing rules are applied

JSON result is returned and shown on UI....////

////....How To Run The Project
Backend Setup
1. Go to backend folder
cd backend

2. Create virtual environment
python -m venv venv


Activate environment:

Windows

venv\Scripts\activate


Mac/Linux

source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Start backend server
uvicorn app.main:app --reload


Backend will run at:

http://127.0.0.1:8000


API documentation:

http://127.0.0.1:8000/docs

Frontend Setup
1. Go to frontend folder
cd frontend

2. Install packages
npm install

3. Run React app
npm run dev


Frontend runs at:

http://localhost:5173   ..../////

///...Key Features

Automatic insurance document reading

Claim data extraction

Missing data detection

Rule-based claim classification

JSON API response

Simple React user interface ...///

////...... Future Improvements

AI/LLM-based smarter extraction

Database storage for claims

Authentication system

Better UI design

Cloud deployment

Advanced fraud detection ...///