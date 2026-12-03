# Реестр событий Saga-хореографии оформления заказа

| Этап | Тип события | Название |
|---|---|---|
| Заказ создан | domain | OrderCreated |
| Товары зарезервированы | domain | StockReserved |
| Ошибка резервирования товаров | failure | StockReservationFailed |
| Платёж инициирован | domain | PaymentInitiated |
| Успешная оплата | domain | PaymentSucceeded |
| Ошибка оплаты | failure | PaymentFailed |
| Истёк срок оплаты | failure | PaymentExpired |
| Заявка на доставку создана | domain | ShipmentCreated |
| Ошибка создания заявки на доставку | failure | ShipmentCreationFailed |
| Возврат средств | compensation | RefundSucceeded |
| Ошибка возврата средств | failure | RefundFailed |
| Отмена заказа | compensation | OrderCancelled |
| Снятие резерва товаров | compensation | StockReleased |
