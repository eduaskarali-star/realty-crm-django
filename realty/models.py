from django.db import models


class Property(models.Model):
    class DealType(models.TextChoices):
        SALE = "sale", "Покупка / Продажа"
        RENT = "rent", "Аренда"

    class PropertyType(models.TextChoices):
        APARTMENT = "apartment", "Квартира"
        HOUSE = "house", "Дом / Коттедж"
        COMMERCIAL = "commercial", "Коммерческая"
        LAND = "land", "Участок"

    class Status(models.TextChoices):
        AVAILABLE = "available", "Свободен"
        RESERVED = "reserved", "Бронь"
        SOLD = "sold", "Сделка"
        ARCHIVED = "archived", "Архив"

    image = models.ImageField(
        "Фотография объекта",
        upload_to="properties/%Y/%m/",
        blank=True,
        null=True,
    )

    title = models.CharField("Название объекта", max_length=200)
    deal_type = models.CharField(
        "Тип сделки",
        max_length=20,
        choices=DealType.choices,
        default=DealType.SALE,
    )
    property_type = models.CharField(
        "Тип недвижимости",
        max_length=20,
        choices=PropertyType.choices,
        default=PropertyType.APARTMENT,
    )
    district = models.CharField("Район / Локация", max_length=120)
    address = models.CharField("Адрес", max_length=255)
    rooms = models.PositiveSmallIntegerField("Комнат", default=1)
    area = models.DecimalField("Площадь (м²)", max_digits=7, decimal_places=1)
    price = models.DecimalField("Цена", max_digits=14, decimal_places=2)
    commission_rate = models.DecimalField(
        "Комиссия агентства (%)",
        max_digits=4,
        decimal_places=1,
        default=3.0,
    )
    status = models.CharField(
        "Статус",
        max_length=20,
        choices=Status.choices,
        default=Status.AVAILABLE,
    )
    description = models.TextField("Описание", blank=True)
    created_at = models.DateTimeField("Дата добавления", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Объект недвижимости"
        verbose_name_plural = "Объекты недвижимости"

    def __str__(self):
        return f"{self.title} ({self.get_deal_type_display()})"

    @property
    def estimated_commission(self):
        return (self.price * self.commission_rate) / 100


class Application(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "Новая"
        IN_WORK = "in_work", "В работе"
        VIEWING = "viewing", "Назначен показ"
        CLOSED = "closed", "Закрыта"

    code = models.CharField("Номер заявки", max_length=30, unique=True)
    client_name = models.CharField("ФИО клиента", max_length=150)
    client_phone = models.CharField("Телефон", max_length=40)
    deal_type = models.CharField(
        "Тип сделки",
        max_length=20,
        choices=Property.DealType.choices,
        default=Property.DealType.SALE,
    )
    property_type = models.CharField(
        "Желаемый тип объекта",
        max_length=20,
        choices=Property.PropertyType.choices,
        blank=True,
    )
    min_rooms = models.PositiveSmallIntegerField("Мин. комнат", default=1)
    max_budget = models.DecimalField("Максимальный бюджет", max_digits=14, decimal_places=2)
    property = models.ForeignKey(
        Property,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="applications",
        verbose_name="Выбранный объект",
    )
    realtor_name = models.CharField("Ответственный риэлтор", max_length=120, default="Не назначен")
    status = models.CharField(
        "Статус заявки",
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )
    comment = models.TextField("Пожелания клиента", blank=True)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Заявка клиента"
        verbose_name_plural = "Заявки клиентов"

    def __str__(self):
        return f"{self.code} — {self.client_name}"