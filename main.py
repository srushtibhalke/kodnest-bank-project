from fastapi import FastAPI,Form,Request
from fastapi.responses import HTMLResponse,RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import models
from database import engine,SessionLocal,Base

Base.metadata.create_all(bind=engine)

app=FastAPI()

app.mount("/static",StaticFiles(directory="static"),name="static")

templates=Jinja2Templates(directory="templates")

current_user=None


@app.get("/")
def register_page(request:Request):
    return templates.TemplateResponse("register.html",{"request":request})


@app.post("/register")
def register(username: str=Form(...),password:str=Form(...),
             email:str=Form(...),phone:str=Form(...)):

    db=SessionLocal()

    user=models.User(
        username=username,
        password=password,
        email=email,
        phone=phone
    )

    db.add(user)
    db.commit()
    db.close()

    return RedirectResponse("/login",status_code=303)



@app.get("/login")
def login_page(request:Request):
    return templates.TemplateResponse("login.html",{"request":request})



@app.post("/login")
def login(username:str=Form(...),password:str=Form(...)):

    global current_user

    db=SessionLocal()

    user=db.query(models.User).filter(
        models.User.username==username,
        models.User.password==password
    ).first()

    if user:
        current_user=user
        return RedirectResponse("/dashboard",status_code=303)

    return {"error":"Invalid login"}



@app.get("/dashboard")
def dashboard(request:Request):

    return templates.TemplateResponse("dashboard.html",
    {"request":request,"balance":current_user.balance})



@app.get("/logout")
def logout():

    global current_user

    current_user=None

    return RedirectResponse("/login",status_code=303)