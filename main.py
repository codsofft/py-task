from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Employee salary")

salary_data = {
    "E1": [25000, 8000, 5000],
    "E2": [30000, 10000, 7000]
}

class Salary(BaseModel):
    basic: int
    pf: int
    other: int

@app.get("/salary/{emp_id}")
def get_salary(emp_id: str):
    if emp_id in salary_data:
        basic, pf, other = salary_data[emp_id]
        return {
            "Employee ID": emp_id,
            "Basic": basic,
            "PF": pf,
            "OTHER": other,
            "Total Salary": basic + pf + other
        }
    
@app.post("/salary/{emp_id}")
def add_salary(emp_id: str, salary: Salary):
    salary_data[emp_id] = [salary.basic, salary.pf, salary.other]
    return {"Employee salary added successfully"}

@app.put("/salary/{emp_id}")
def update_salary(emp_id: str, salary: Salary):
    salary_data[emp_id] = [salary.basic, salary.pf, salary.other]
    return {"Employee salary updated successfully"}

@app.delete("/salary/{emp_id}")
def delete_salary(emp_id: str):
    del salary_data[emp_id]
    return {"Employee salary deleted successfully"}