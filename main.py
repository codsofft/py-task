from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Employee salary")

data = {
    "E1": [25000, 8000, 5000],
    "E2": [30000, 10000, 7000]
}

class Salary(BaseModel):
    basic: int
    pf: int
    other: int

@app.get("/salary/{emp_id}")
def salary(emp_id: str):
    if emp_id in data:
        basic, pf, other = data[emp_id]
        return {
            "Employee ID": emp_id,
            "Basic": basic,
            "PF": pf,
            "OTHER": other,
            "Total Salary": basic + pf + other
        }
    raise HTTPException(status_code=404,detail="not found")

    
@app.post("/salary/{emp_id}")
def addsalary(emp_id: str, salary: Salary):
    if id in data:
        raise HTTPException(status_code=400,detail="Employee already exists")
    data[emp_id] = [salary.basic, salary.pf, salary.other]
    return {"Employee salary added successfully"}

@app.put("/salary/{emp_id}")
def updatesalary(emp_id: str, salary: Salary):
    if id not in data:
        raise HTTPException(status_code=404,detail="employee not found")

    data[emp_id] = [salary.basic, salary.pf, salary.other]
    return {"Employee salary updated successfully"}


@app.delete("/salary/{emp_id}")
def deletesalary(emp_id: str):
    if id not in data:
        raise HTTPException(status_code=404,detail="Employee not found")
    del data[emp_id]
    return {"Employee salary deleted successfully"}