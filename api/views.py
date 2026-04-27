from django.contrib.auth import authenticate
from django.db import transaction
from django.db.models import Q, Count
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import AccessToken

from .models import QueryLog
from .serializers import RegisterSerializer, KBEntrySerializer
from .permissions import IsAdminUser
from .models import KBEntry


class RegisterView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        token = AccessToken.for_user(user)
        return Response({
            'username': user.username,
            'company_name': user.company.company_name,
            'api_key': user.company.api_key,
            'access': str(token),
        }, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username, password=password)
        if not user:
            return Response(
                {'error': 'Invalid credentials.'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        token = AccessToken.for_user(user)
        return Response({
            'access': str(token),
            'company_name': user.company.company_name,
            'api_key': user.company.api_key,
        })


class KBQueryView(APIView):
    def post(self, request):
        search_term = request.data.get('search', '').strip()
        if not search_term:
            return Response(
                {'error': 'search field is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        with transaction.atomic():
            entries = KBEntry.objects.filter(
                Q(question__icontains=search_term) | Q(answer__icontains=search_term)
            )
            results = KBEntrySerializer(entries, many=True).data
            QueryLog.objects.create(
                company=request.user.company,
                search_term=search_term,
                results_count=len(results)
            )
        return Response({
            'search': search_term,
            'count': len(results),
            'results': results,
        })


class UsageSummaryView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        total_queries = QueryLog.objects.aggregate(
            total=Count('id')
        )['total']
        active_companies = QueryLog.objects.values(
            'company'
        ).distinct().count()
        top_search_terms = list(
            QueryLog.objects.values('search_term')
            .annotate(count=Count('id'))
            .order_by('-count')[:5]
        )
        return Response({
            'total_queries': total_queries,
            'active_companies': active_companies,
            'top_search_terms': top_search_terms,
        })
