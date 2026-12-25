# supermarken

За основу взят чужой учебный проект на Python для расчёта покупок, скидок и печати чеков. В этой версии также есть оформление и выдача заказов на самовывоз.

## Структура проекта

```text
supermarken/
├── README.md
├── license.txt
└── python/
    ├── catalog.py               # Каталог товаров и цен
    ├── model_objects.py         # Товары, единицы измерения и акции
    ├── shopping_cart.py         # Корзина и расчёт скидок
    ├── teller.py                # Оформление покупки
    ├── receipt.py               # Позиции и итог чека
    ├── receipt_printer.py       # Форматирование чека
    ├── pickup_checkout.py      # Оформление заказа и табло самовывоза
    ├── pickup_contact.py       # Контактные данные покупателя
    ├── pickup_handover.py      # Выдача заказа на стойке или из ячейки
    ├── pickup_inventory.py     # Пункты выдачи и остатки товаров
    ├── pickup_notifications.py # Уведомления по почте и SMS
    ├── pickup_order.py         # Заказ и его статус
    ├── pickup_slots.py         # Бронирование времени самовывоза
    ├── pickup_voucher.py       # Форматирование талона самовывоза
    ├── texttest_fixture.py     # Сценарий для TextTest
    ├── requirements.txt
    └── tests/                  # Тесты расчёта чека
```
