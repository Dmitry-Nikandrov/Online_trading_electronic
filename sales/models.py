from django.db import models


class ContactInfo(models.Model):
    """
    Контактная информация
    """

    objects = models.Manager()

    email = models.EmailField(max_length=255, verbose_name="Email", help_text="Введите адрес электронной почты")
    country = models.CharField(max_length=255, verbose_name="Страна", help_text="Введите название страны")
    town = models.CharField(max_length=255, verbose_name="Город", help_text="Введите название города")
    street = models.CharField(max_length=255, verbose_name="Улица", help_text="Введите название улицы")
    home_number = models.CharField(max_length=255, verbose_name="Номер дома", help_text="Введите номер дома")

    class Meta:
        verbose_name = "Контактная информация"
        verbose_name_plural = "Контактная информация"

    def __str__(self):
        return f"{self.country}, {self.town}, {self.street} {self.home_number}"


class SupplyNet(models.Model):
    """
    Сеть поставщик (Завод, Розничная сеть, Индивидуальный предприниматель)
    """

    objects = models.Manager()

    name = models.CharField(max_length=100, verbose_name="Название")
    supplier = models.ForeignKey("self", on_delete=models.CASCADE, verbose_name="Поставщик", blank=True, null=True)
    products = models.ManyToManyField("Product", verbose_name="Товары", blank=True)
    contact_info = models.OneToOneField(ContactInfo, on_delete=models.CASCADE, verbose_name="Контактная информация")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Время создания")
    debt = models.DecimalField(
        max_digits=15, decimal_places=2, verbose_name="Задолженность перед поставщиком", default=0.00
    )

    class Meta:
        verbose_name = "Сеть поставщика"
        verbose_name_plural = "Сети поставщиков"
        ordering = ["-name"]

    def __str__(self):
        return self.name

    def get_position(self):
        """
        Возвращает уровень иерархии
        """

        position = 0
        current_position = self
        while current_position.supplier:
            position += 1
            current_position = current_position.supplier
        return position

    get_position.short_description = "Позиция"


class Product(models.Model):
    """
    Товар в обороте поставщиков
    """

    objects = models.Manager()

    name = models.CharField(max_length=255, verbose_name="Название")
    model = models.CharField(max_length=255, verbose_name="Модель")
    release = models.DateField(verbose_name="Дата выхода продукта на рынок")

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"

    def __str__(self):
        return self.name
