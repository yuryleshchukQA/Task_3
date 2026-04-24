import uuid

import requests

from data import API_URL, REQUEST_TIMEOUT


class AuthApi:
    """Регистрация и удаление пользователя через API Stellar Burgers."""

    @staticmethod
    def generate_unique_email() -> str:
        return f"sb_auto_{uuid.uuid4().hex[:12]}@yandex.ru"

    @staticmethod
    def register_user(email: str, password: str, name: str = "Auto Test User") -> dict:
        resp = requests.post(
            f"{API_URL}/auth/register",
            json={"email": email, "password": password, "name": name},
            timeout=REQUEST_TIMEOUT,
        )
        resp.raise_for_status()
        data = resp.json()
        if not data.get("success"):
            raise RuntimeError(data.get("message", "Registration failed"))
        return data

    @staticmethod
    def delete_user(access_token: str) -> None:
        resp = requests.delete(
            f"{API_URL}/auth/user",
            headers={"Authorization": access_token},
            timeout=REQUEST_TIMEOUT,
        )
        resp.raise_for_status()
