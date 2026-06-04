# Production Labor Cost Analyzer

Hey! This is my project for the labor cost analyzer assignment. It uses a Python backend (FastAPI + Pandas) to process Excel files and a simple HTML/JS frontend to show the results.

## How to run this on your machine

Just follow these steps to get the server up and running so you can use the web interface.

### Step 1: Open your terminal
Open up a command prompt or PowerShell and navigate to the folder where this project is located:
```cmd
cd c:\code\laborYeild
```

### Step 2: Activate the Virtual Environment
I already set up a python virtual environment for this project so the dependencies don't mess with your main python install. Activate it by running:
```cmd
.\venv\Scripts\activate
```
*(You should see `(venv)` appear at the start of your command line prompt)*

### Step 3: Run the Python Server
Now, start the backend server using uvicorn:
```cmd
uvicorn main:app --reload
```
Leave this terminal window open! The server needs to be running for the website to do the math.

### Step 4: Open the Website
Now just double-click the `index.html` file in this folder to open it in your web browser (like Chrome or Edge). 

### Step 5: Upload your data
1. Click the "Choose File" button on the website.
2. Select an Excel (`.xlsx`) file. Your file should have a column for the process (like "Process A") and a column for the number of lots (like "Lot Quantity" or "Qty").
3. Click "Analyze Costs".
4. The results will pop up right below it!

## Note on the Math
All the math logic and the tech stack details are explained directly on the `index.html` page, so definitely scroll down and read that part if you want to know exactly how I implemented the assignment requirements.
