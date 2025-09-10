from controllers.base_controller import BaseController
from services.application_service import ApplicationService
from schemas import application_schema, applications_schema

class ApplicationController(BaseController):
    def __init__(self, app):
        super().__init__(app, ApplicationService(), application_schema, applications_schema, "/applications")
