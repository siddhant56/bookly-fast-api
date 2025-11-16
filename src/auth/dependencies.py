from fastapi.security import HTTPBearer
from fastapi import Request,status,Depends
from .utils import decode_token
from fastapi.exceptions import HTTPException
from src.db.main import get_session
from src.db.redis import token_in_block_list
from sqlmodel.ext.asyncio.session import AsyncSession
from .service import UserService
from typing import List
from src.db.models import User

user_service = UserService()

class TokenBearer(HTTPBearer):
    def __init__(self,auto_error=True):
        super().__init__(auto_error=auto_error)

    async def __call__(self, request:Request):
        creds = await super().__call__(request)
        token = creds.credentials
        token_data = decode_token(token)

        if not self.token_valid(token):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
        
        if await token_in_block_list(token_data['jti']):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail={"error":"Token Revoked"})
        self.verify_token_data(token_data)
        return token_data
    
    def token_valid(self,token:str) -> bool:

        token_data = decode_token(token)

        if token_data is not None:
            return True 
        return False
    
    def verify_token_data(self,token_data):
        raise NotImplementedError("Please Override this method in child classes")


class AccessTokenBearer(TokenBearer):
    def verify_token_data(self,token_data:dict) -> None:
        if token_data and token_data['refresh']:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED
            )



class RefreshTokenBearer(TokenBearer):
    def verify_token_data(self,token_data:dict) -> None:
        if token_data and not token_data['refresh']:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED
            )
        

async def get_current_user(token_details:dict = Depends(AccessTokenBearer()),session:AsyncSession = Depends(get_session)):
    user_email = token_details['user']['email']

    user = await user_service.get_user_by_email(user_email,session)
    return user


class RoleChecker:
    def __init__(self,allowed_roles:List[str]) -> None:
        self.allowed_roles = allowed_roles

    def __call__(self, current_user:User= Depends(get_current_user)):
        if current_user.role in self.allowed_roles:
            return True 
        
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Operation not Permitted"
        )