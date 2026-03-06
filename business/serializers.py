from rest_framework import serializers
from .models import Book, BorrowingOrder
from datetime import date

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

    book = serializers.SlugRelatedField(
        slug_field="title",
        queryset=Book.objects.all()
    )
    user = serializers.CharField(source=f"user.get_full_name", read_only=True)

    class Meta:
        model = BorrowingOrder
        fields = ('id', 'borrow_date', 'expected_return_date', 'actual_return_date',
                  'book', 'user', 'is_active', 'total_cost')
        read_only_fields = ('user', 'actual_return_date', 'is_active')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        request = self.context.get("request")

        if request and request.user.is_staff:
            self.fields['actual_return_date'].read_only = False
            self.fields['user'].read_only = False

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

    def validate(self, attrs):
        borrow_date = self.instance.borrow_date if self.instance else date.today()
        actual_return = attrs.get("actual_return_date")
        expected_return = attrs.get("expected_return_date")
        book = attrs.get('book')

        if book.inventory <= 0:
            raise serializers.ValidationError(
                {"book": "Sorry, this book is out of stock."}
            )

        if actual_return and actual_return < borrow_date:
            raise serializers.ValidationError(
                {"actual_return_date": "Actual return date cannot be before borrow date."}
            )

        if expected_return and expected_return < borrow_date:
            raise serializers.ValidationError(
                {"expected_return_date": "Expected return date cannot be in the past."}
            )

        return attrs
