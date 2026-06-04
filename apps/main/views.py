
from .models import Branch
# serializer view
from rest_framework.generics import ListAPIView
from rest_framework import permissions
from .serializers import BranchSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
# from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
# from django.shortcuts import get_object_or_404

# def index(request):
#     return render(request, 'main_app/index.html')

# def footer(request):
#     branchs = Branch.objects.filter(is_active=True)
#     return render(request, 'partials/footer.html',{'brnchs': branchs})


# # ======================= Built-In Error Views In Django ================================
# def error_403(request, exception):    
#     return render(request,'error/403.html')



# serilizer   
#=============================================================================================
class BranchView(ListAPIView):
    permission_classes = (permissions.AllowAny, )
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer
    filter_backends = [DjangoFilterBackend]
    # filterset_fields = ['is_active', 'level']
    pagination_class = None