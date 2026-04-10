from fastapi import Depends,APIRouter,HTTPException
from sqlalchemy.orm import Session
import models
from schema import StudentCreate,StudentUpdate
from database import SessionLocal
router=APIRouter()
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

# POST → Insert students
@router.post("/")
def create_students(students: StudentCreate, db: Session = Depends(get_db)):
    new_student = models.Students(name=students.name, email=students.email, age=students.age)
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


# GET → Fetch all students
@router.get("/")
def get_students(db: Session = Depends(get_db)):
    return db.query(models.Students).all()

# GET STUDENT BY ID
@router.get("/{id}")
def get_student(id: int, db: Session = Depends(get_db)):
    student = db.query(models.Students).filter(models.Students.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

# PUT → Update existing students records
@router.put("/{id}")
def update_students(students_id: int, students: StudentUpdate, db: Session = Depends(get_db)):
    
    existing = db.query(models.Students).filter(models.Students.id == students_id).first()
    
    if not existing:
        return {"message": "Student not found"}
    
    existing.name = students.name
    existing.email = students.email
    existing.age = students.age

    db.commit()
    db.refresh(existing)
    
    return existing

# DELETE → Delete Students records
@router.delete("/{id}")
def delete_students(students_id: int, db: Session = Depends(get_db)):

    stud= db.query(models.Students).filter(models.Students.id == students_id).first()
    if not stud:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(stud)
    db.commit()
    return {"message": "Student deleted successfully"}