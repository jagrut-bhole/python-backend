from pwdlib import PasswordHash
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.user import UserRepository
from app.schemas.user import UserCreate

password_hash = PasswordHash.recommended()


class UserService:

    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.repository = UserRepository(db)

    async def create_user(self, payload: UserCreate):
        existing_user = await self.repository.get_user_by_emaIl(
            str(payload.email)
        )

        if existing_user:
            raise ValueError("Email already exists")

        hashed_password = password_hash.hash(str(payload.password))

        try:
            user = await self.repository.create_user(
                email = str(payload.email),
                password=hashed_password
            )

            await self.db.commit()
            await self.db.refresh(user)

            return user

        except Exception as e:
            await self.db.rollback()
            raise e