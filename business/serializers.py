from rest_framework import serializers
from .models import Book, BorrowingOrder


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = (
            "id", "title", "author",
            "cover", "inventory", "daily_fee",
        )


class BorrowingSerializer(serializers.ModelSerializer):
    is_active = serializers.BooleanField(read_only=True)
    total_cost = serializers.FloatField(read_only=True)

    class Meta:
        model = BorrowingOrder
        fields = ('id', 'borrow_date', 'expected_return_date', 'actual_return_date',
                  'book', 'user', 'is_active', 'total_cost')
        read_only_fields = ('user', 'actual_return_date', 'is_active')

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
