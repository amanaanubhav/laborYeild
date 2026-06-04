# Production Labor Cost Analyzer

Hey! This is my project for the labor cost analyzer assignment. I built the backend in Python using FastAPI and pandas to do all the heavy lifting with the Excel files, and just kept the frontend super simple with plain HTML/JS. 

Because I didn't upload the bulky `venv` folder to GitHub (to keep the repo clean), you'll need to set it up quickly on your end before running it. Here is a step-by-step guide on how to do that!

## How to get this running locally

Just follow these steps in your terminal (Command Prompt, PowerShell, or whatever you use):

### 1. Go to the project folder
First, make sure you're actually in the directory where you saved these files:
```cmd
cd path\to\laborYeild
```
*(obviously, replace `path\to\laborYeild` with the actual path on your computer)*

### 2. Create the Virtual Environment
We need a virtual environment so we don't mess up your main Python installation with my project's dependencies. Run this:
```cmd
python -m venv venv
```
*(Give it a few seconds, it will create a folder called `venv`)*

### 3. Activate the Environment
Now we have to turn it on. 
If you are on Windows:
```cmd
.\venv\Scripts\activate
```
*(If you are on Mac/Linux, run `source venv/bin/activate` instead)*

You'll know it worked if you see `(venv)` pop up at the beginning of your terminal line.

### 4. Install the Required Modules
Now we need to grab the packages I used (like fastapi, uvicorn, and pandas). Just run:
```cmd
pip install -r requirements.txt
```

### 5. Start the Server
Okay, the setup is done! Let's boot up the Python backend server:
```cmd
uvicorn main:app --reload
```
Leave this terminal window open. The server needs to stay running in the background so the math actually works when you upload a file.

### 6. Open the App!
Finally, just find the `index.html` file in your file explorer and double-click it. It will open right in your web browser (Chrome, Edge, whatever you use). 

From there, just click "Choose File", grab your Excel sheet with the lot quantities, and hit Analyze.

## One last thing about the math...
If you want to know exactly how I calculated the labor yields and why I picked this tech stack, I wrote all of that out directly on the `index.html` page itself. Just scroll down once you open the site!
