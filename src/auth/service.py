from src.db.models import User
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from .schema import UserCreate
from .utils import generate_password_hash


class UserService:
    async def get_user_by_email(self,email:str,session:AsyncSession):
        statement = select(User).where(User.email == email)
        result = await session.exec(statement)
        user = result.first()
        return user
    
    async def user_exists(self,email,session:AsyncSession):
        user = await self.get_user_by_email(email,session)
        return True if user is not None else False
    
    async def create_user(self,user_data:UserCreate,session:AsyncSession):
        user_data_dict = user_data.model_dump()
        print(user_data_dict["password"])
        hashed_password = generate_password_hash(user_data_dict["password"])
        new_user = User(
        username=user_data_dict["username"],
        email=user_data_dict["email"],
        first_name=user_data_dict["first_name"],
        last_name=user_data_dict["last_name"],
        password_hash=hashed_password,
        role="user",
        is_verified=False,
    )

        session.add(new_user)
        await session.commit()
        await session.refresh(new_user)

        return new_user