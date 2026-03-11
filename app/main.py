from fastapi import FastAPI

from app.routers import wallet

app = FastAPI(title='Wallet API')

app.include_router(wallet.router)