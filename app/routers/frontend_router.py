from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter()

templates = Jinja2Templates(
    directory="app/template"
)

@router.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="base.html",
        context={
            "request": request
        }
    )


@router.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={
            "request": request
        }
    )

@router.get("/register")
def register_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="register.html",
        context={
            "request": request
        }
    )


@router.get("/dashboard")
def dashboard(request: Request):

    return templates.TemplateResponse(

       request=request,
       name="dashboard.html",
       context={
           "request": request
       }
    )



@router.get("/verify-email")
def verify_email_page(request: Request):

    return templates.TemplateResponse(

        request=request,
        name="verify_email.html",
        context={
            "request": request
        }

    )

@router.get("/patient-dashboard")
def patient_dashboard(request: Request):
    return templates.TemplateResponse(
       request=request,
       name="patient_dashboard.html",
       context={
           "request": request
       }
    )
        
@router.get("/forgot-password")
def forgot_password_page(request: Request):
    return templates.TemplateResponse(
       request=request,
       name="forgot_password.html",
       context={
           "request": request
       }
    )


@router.get("/reset-password")
def reset_password_page(request: Request):
    return templates.TemplateResponse(
       request=request,
       name="reset_password.html",
       context={
           "request": request
       }
    )

@router.get("/resend-verification-email")
def resend_verification_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="resend_verification.html",
        context={
            "request": request
        }
    )