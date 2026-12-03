"""Нагрузка на Rate Limiter: веб (лимит 50 r/s) и мобильное приложение (лимит 30 r/s).

Каждый пользователь делает в среднем 1 запрос в секунду, поэтому RPS канала = число его пользователей.
Пользователи делятся поровну между веб и мобильным приложением.
Например, 160 пользователей: 80 r/s веб (> 50) и 80 r/s мобильных (> 30) — оба лимита срабатывают.
Ответ 429 отмечается как failure и виден на вкладке Failures.
"""
from locust import HttpUser, between, task


class ApiClient(HttpUser):
    abstract = True
    client_type = ""
    wait_time = between(0.5, 1.5)  # в среднем 1 запрос в секунду, без синхронных всплесков

    @task
    def api(self):
        with self.client.get(
            "/api/",
            headers={"Client-Type": self.client_type},
            name=f"/api/ [{self.client_type}]",
            catch_response=True,
        ) as response:
            if response.status_code == 429:
                response.failure(f"429 Too Many Requests: rate limit ({self.client_type})")
            elif response.status_code != 200:
                response.failure(f"unexpected status {response.status_code}")


class WebClient(ApiClient):
    client_type = "web"


class MobileClient(ApiClient):
    client_type = "mobile"
