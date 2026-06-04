import pandas as pd
import io
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# gotta put the master data wages here exactly as given in the assignment
MALE_HOURLY_RATE = 800 / 8
FEMALE_HOURLY_RATE = 700 / 8

# copying over the process details from the pdf so the math works out
MASTER_DATA = {
    "Process A": {
        "time_mins": 30,
        "yield_pct": 98,
        "males": 5,
        "females": 3,
        "input_per_lot": 600
    },
    "Process B": {
        "time_mins": 30,
        "yield_pct": 96,
        "males": 5,
        "females": 1,
        "input_per_lot": 200
    },
    "Process C": {
        "time_mins": 29,
        "yield_pct": 95,
        "males": 2,
        "females": 1,
        "input_per_lot": 200
    }
}

@app.get("/")
async def serve_home():
    return FileResponse("index.html")

def calculate_process_metrics(process_name, lot_qty):
    standards = MASTER_DATA.get(process_name)
    
    if not standards:
        return None
        
    # doing the math for hourly cost based on male/female counts
    hourly_cost = (standards['males'] * MALE_HOURLY_RATE) + \
                  (standards['females'] * FEMALE_HOURLY_RATE)
    
    time_hours = standards['time_mins'] / 60
    cost_per_lot = hourly_cost * time_hours
    
    output_per_lot = standards['input_per_lot'] * (standards['yield_pct'] / 100)
    
    total_cost = cost_per_lot * lot_qty
    total_output = output_per_lot * lot_qty
    
    cost_per_kg = cost_per_lot / output_per_lot if output_per_lot > 0 else 0
    
    return {
        "cost_per_kg": round(cost_per_kg, 3),
        "total_cost": total_cost,
        "total_output": total_output
    }

@app.post("/analyze-costs")
async def analyze_costs(file: UploadFile = File(...)):
    contents = await file.read()
    df = pd.read_excel(io.BytesIO(contents))
    
    # cleaning up the headers just in case there are weird spaces in the excel file
    df.columns = df.columns.astype(str).str.strip().str.lower()
    
    # trying to find the column with the process names, hopefully they named it normally
    process_col = next((col for col in df.columns if 'process' in col), None)
    
    # looking for the lot quantity... tried a few different names just to be safe
    lot_col = next((col for col in df.columns if 'lot' in col or 'qty' in col or 'quantity' in col), None)
    
    if not process_col:
        return {
            "status": "error",
            "message": "Could not find a 'Process' column in the uploaded Excel file.",
            "your_actual_columns_are": df.columns.tolist()
        }

    if not lot_col:
        return {
            "status": "error",
            "message": "Could not find a 'Lot Quantity' column in the uploaded Excel file.",
            "your_actual_columns_are": df.columns.tolist()
        }

    results = {}
    total_overall_cost = 0.0
    total_overall_output = 0.0

    try:
        # going through each row in the sheet one by one
        for index, row in df.iterrows():
            raw_process_name = str(row[process_col]).strip()
            
            # making sure "process a" matches "Process A" even if they typed it weird
            process_name = None
            for key in MASTER_DATA.keys():
                if key.lower() == raw_process_name.lower():
                    process_name = key
                    break
            
            if not process_name:
                continue # just ignoring stuff that isnt in our master data

            try:
                lot_qty = float(row[lot_col])
            except (ValueError, TypeError):
                lot_qty = 0.0
                
            metrics = calculate_process_metrics(process_name, lot_qty)
            
            if metrics:
                # keeping track of everything so i can do the overall math at the very end
                results[process_name] = metrics["cost_per_kg"]
                total_overall_cost += metrics["total_cost"]
                total_overall_output += metrics["total_output"]
            
        if total_overall_output > 0:
            overall_cost_per_kg = total_overall_cost / total_overall_output
        else:
            overall_cost_per_kg = 0.0

        results["Overall Cost"] = round(overall_cost_per_kg, 3)
        return {"status": "success", "data": results}

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }