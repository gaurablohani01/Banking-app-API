from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from django.db.models import Q
from .models import Account, Transaction
from .serializers import TransactionSerializer
from decimal import Decimal
from rest_framework import permissions, generics



class TransferView(generics.ListCreateAPIView):
    permission_classes =[permissions.IsAuthenticated]
    serializer_class = TransactionSerializer
    def post(self, request):
        serializer = TransactionSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            amount = serializer.validated_data['amount']
            receiver_account_number = serializer.validated_data['receiver_account_number']

            try:
                with transaction.atomic():
                    sender_account = Account.objects.filter(user=request.user).first()                    
                    if not sender_account:
                         return Response({"error": "Sender account not found"}, status=status.HTTP_404_NOT_FOUND)
                    receiver_account = Account.objects.select_for_update().filter(account_number=receiver_account_number).first()
                    if not receiver_account:
                        return Response({"error": "Receiver account not found"}, status=status.HTTP_404_NOT_FOUND)

                    if sender_account == receiver_account:
                        return Response({"error": "Cannot transfer to self"}, status=status.HTTP_400_BAD_REQUEST)

                    if sender_account.balance < amount:
                        return Response({"error": "Insufficient funds"}, status=status.HTTP_400_BAD_REQUEST)

                    sender_account.balance -= amount
                    sender_account.save()

                    receiver_account.balance += amount
                    receiver_account.save()

                    try:
                        transaction_record = Transaction.objects.create(
                            sender=sender_account,
                            receiver=receiver_account,
                            amount=amount,
                            transaction_type='TRANSFER'
                        )
                    except Exception as e:
                        return Response({"error": f"Error creating transaction record: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

                    return Response(TransactionSerializer(transaction_record, context={'request': request}).data, status=status.HTTP_201_CREATED)

            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def list(self, request):
            user_account = request.user.accounts.first()
            if not user_account:
                return Response({"error": "User account not found"}, status=status.HTTP_404_NOT_FOUND)

            statement = Transaction.objects.filter(Q(sender=user_account) | Q(receiver=user_account)).order_by('-timestamp')
            serializer = TransactionSerializer(statement, many=True, context={"request":request})
            return Response(serializer.data, status=status.HTTP_200_OK)


