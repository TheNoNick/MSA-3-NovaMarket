"""Нагрузка на Circuit Breaker логистического сервиса.

Пользователи обращаются к /logistics/fast (сервис работает) и к /logistics/error (сервис отвечает ошибкой).
После 5 ошибок за 30 с NGINX исключает сервис на 30 с и на все запросы, включая /fast,
отдаёт fallback (503, "status": "fallback"). Смена состояния пишется в лог Locust:
  CIRCUIT OPEN   — /fast получил fallback: вызовы к сервису отключены;
  CIRCUIT CLOSED — /fast снова получил ответ сервиса: вызовы восстановлены.
"""
import logging

from locust import HttpUser, constant, task

log = logging.getLogger("circuit_breaker")
circuit_open = False


def is_fallback(response):
    return response.status_code == 503 and '"status": "fallback"' in response.text


class LogisticsClient(HttpUser):
    wait_time = constant(1)

    @task(3)
    def fast(self):
        global circuit_open
        with self.client.get("/logistics/fast", name="/logistics/fast", timeout=5, catch_response=True) as response:
            if is_fallback(response):
                if not circuit_open:
                    circuit_open = True
                    log.warning("CIRCUIT OPEN: logistics is unavailable, fallback response returned")
                response.failure("fallback: circuit open")
            elif response.status_code == 200:
                if circuit_open:
                    circuit_open = False
                    log.warning("CIRCUIT CLOSED: logistics responds again, calls restored")
            else:
                response.failure(f"unexpected status {response.status_code}")

    @task(1)
    def error(self):
        with self.client.get("/logistics/error", name="/logistics/error", timeout=5, catch_response=True) as response:
            if is_fallback(response):
                response.failure("fallback: logistics error")
            else:
                response.failure(f"unexpected status {response.status_code}")
