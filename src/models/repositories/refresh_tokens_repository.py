import uuid

from sqlalchemy import func, select, update

from src.models.entities.refresh_token import RefreshToken
from src.models.settings.connection_handler import DBConnectionHandler

from .interface.refresh_tokens_repository_interface import IRefreshTokensRepository


class RefreshTokensRepository(IRefreshTokensRepository):
    async def insert_token(self, token_info: dict) -> None:
        async with DBConnectionHandler() as db:
            db.session.add(RefreshToken(**token_info))
            await db.session.commit()

    async def get_by_hash(self, token_hash: str) -> RefreshToken | None:
        async with DBConnectionHandler() as db:
            query = select(RefreshToken).where(RefreshToken.token_hash == token_hash)
            result = await db.session.execute(query)
            return result.scalar_one_or_none()

    async def revoke(self, token_id: uuid.UUID) -> bool:
        async with DBConnectionHandler() as db:
            query = (
                update(RefreshToken)
                .where(RefreshToken.id == token_id, RefreshToken.revoked_at.is_(None))
                .values(revoked_at=func.now())
                .returning(RefreshToken.id)
            )
            result = await db.session.execute(query)
            await db.session.commit()
            return result.scalar_one_or_none() is not None

    async def revoke_family(self, family_id: uuid.UUID) -> None:
        async with DBConnectionHandler() as db:
            query = (
                update(RefreshToken)
                .where(RefreshToken.family_id == family_id, RefreshToken.revoked_at.is_(None))
                .values(revoked_at=func.now())
            )
            await db.session.execute(query)
            await db.session.commit()
