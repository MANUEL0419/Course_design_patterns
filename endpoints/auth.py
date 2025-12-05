
from flask import request
from flask_restful import Resource
from services.auth_service import AuthService
from config.constants import HTTPStatus, Messages


class AuthenticationResource(Resource):
    """Authentication endpoint."""
    
    def __init__(self):
        self.auth_service = AuthService()
    
    def post(self):
        """
        Authenticate user and return token.
        
        ANTES: Validación hardcoded en el endpoint
        DESPUÉS: Lógica en servicio, endpoint solo maneja HTTP
        """
        data = request.get_json()
        
        if not data:
            return {
                'message': 'Request body is required'
            }, HTTPStatus.BAD_REQUEST
        
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return {
                'message': 'Username and password are required'
            }, HTTPStatus.BAD_REQUEST
        
        # Delegate to service
        token = self.auth_service.authenticate(username, password)
        
        if token:
            return {
                'token': token,
                'message': Messages.LOGIN_SUCCESS
            }, HTTPStatus.OK
        
        return {
            'message': Messages.LOGIN_FAILED
        }, HTTPStatus.UNAUTHORIZED

