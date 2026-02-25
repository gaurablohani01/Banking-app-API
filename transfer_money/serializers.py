from rest_framework import serializers
from .models import Account, Transaction

class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ('account_number', 'balance', 'account_type',)

class AccountLiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ('account_number', 'account_type',)

class TransactionSerializer(serializers.ModelSerializer):
    receiver_account_number = serializers.CharField(write_only=True)
    transaction_status = serializers.SerializerMethodField()

    sender = AccountLiteSerializer(read_only=True)
    receiver = AccountLiteSerializer(read_only=True)
    
    class Meta:
        model = Transaction
        fields = (
            'id', 'sender', 'receiver', 'receiver_account_number',
            'amount', 'transaction_type', 'transaction_status', 'timestamp'
        )
        read_only_fields = ['id', 'sender', 'receiver', 'transaction_type', 'timestamp', 'transaction_status']

    def get_transaction_status(self, obj):
        request = self.context.get('request')
        if not request:
            return None
        user = request.user
        try:
            if not user.is_authenticated:
                return None
            user_account = user.accounts.first()
            if not user_account:
                return None
        except:
            return None
        
        if obj.sender == user_account:
            return 'DEBIT'
        elif obj.receiver == user_account:
            return 'CREDIT'
        return 'UNKNOWN'

    def validate(self, data):
        amount = data.get('amount')
        if amount and amount <= 0:
             raise serializers.ValidationError("Amount must be positive.")
        return data