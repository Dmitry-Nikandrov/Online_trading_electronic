from django.contrib import admin
from django.db.models import F

from .models import ContactInfo, Product, SupplyNet


class PositionListFilter(admin.SimpleListFilter):
    """
    Фильтр по уровню сети
    """

    title = "Уровень"
    parameter_name = "level"

    def lookups(self, request, model_admin):
        """
        Возвращает список вариантов для фильтра
        """
        return (
            (0, "Завод"),
            (1, "Розничная сеть"),
            (2, "Индивидуальный предприниматель"),
        )

    def queryset(self, request, queryset):
        """
        Фильтрует queryset на основе выбранного значения
        """
        value = self.value()
        if value is not None:
            try:
                level = int(value)
                return queryset.annotate(position=F("get_position")).filter(position=level)
            except ValueError:
                return queryset
        return queryset


@admin.register(SupplyNet)
class SupplyNetAdmin(admin.ModelAdmin):
    """
    Админка сетей
    """

    list_display = ("name", "get_position", "supplier", "debt")
    list_filter = ("contact_info__country", "created_at", "supplier", PositionListFilter)
    readonly_fields = ("created_at",)
    actions = ["clear_debt"]

    @admin.action(description="Очистить задолженность")
    def clear_debt(self, request, queryset):
        queryset.update(debt=0)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """
    Админка товаров
    """

    list_display = ("name", "model", "release")
    list_filter = ("release",)


@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    """
    Админка контактных данных
    """

    list_display = ("email", "country", "town", "street", "home_number")
