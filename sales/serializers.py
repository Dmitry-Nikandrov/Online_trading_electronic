from rest_framework import serializers

from sales.models import ContactInfo, Product, SupplyNet


class ProductSerializer(serializers.ModelSerializer):
    """
    Сериализатор списка продуктов
    """

    class Meta:
        model = Product
        fields = "__all__"


class ContactInfoSerializer(serializers.ModelSerializer):
    """
    Сериализатор контактной информации.
    """

    class Meta:
        model = ContactInfo
        fields = "__all__"


class SupplyNetListSerializer(serializers.ModelSerializer):
    """
    Сериализатор списка сетей с продуктами и контактной информацией.
    """

    products = ProductSerializer(many=True, read_only=True)
    contact_info = ContactInfoSerializer(read_only=True)
    level = serializers.IntegerField(source="get_position", read_only=True)

    class Meta:
        model = SupplyNet
        fields = "__all__"


class SupplyNetCreateUpdateSerializer(serializers.ModelSerializer):
    """
    Сериализатор создания и обновления сети и контактной информации.
    """

    contact_info = ContactInfoSerializer()

    class Meta:
        model = SupplyNet
        exclude = ["created_at"]

    def create(self, validated_data):
        """
        Создает новый объект NetworkNode вместе со связанным объектом ContactInfo.
        """
        contact_info_data = validated_data.pop("contact_info")
        contact_info = ContactInfo.objects.create(**contact_info_data)
        supplier = SupplyNet.objects.create(contact_info=contact_info, **validated_data)  # Создание поставщика

        return supplier

    def update(self, object, validated_data):
        """
        Обновляет существующий объект NetworkNode и его связанную контактную информацию.
        """
        contact_info_data = validated_data.pop("contact_info", None)

        if contact_info_data:
            for attr, value in contact_info_data.items():
                setattr(object.contact_info, attr, value)
            object.contact_info.save()

        object.name = validated_data.get("name", object.name)
        object.save()

        return object
