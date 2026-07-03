from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import *
from .serializers import *
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework import generics
from .helpers import CustomPagination
from .permissions import IsAdminOrReadOnly,IsOwnerOrAdminOrReadOnly


@api_view(['GET'])
def home(request):
    student_obj = Student.objects.all()
    serializer = StudentSerializers(student_obj, many = True)
    return Response({'status': 200, 'message':serializer.data })


# class RegisterUser(APIView):
#     def post(self, request):
#         serializer = UserSerializers(data = request.data)
#         if not serializer.is_valid():
#             return Response({'status': 403, 'message':"Something went wrong",'error': serializer.errors })     
#         serializer.save()

#         user = User.objects.get(username = serializer.data['username'])
#         token_obj, _ = Token.objects.get_or_create(user=user)
#         return Response({'status': 200, 'payload': serializer.data, 'token': str(token_obj)})

class RegisterAPIView(APIView):

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()
            token_obj, _ = Token.objects.get_or_create(user=user)
            return Response({'status': 200, 'payload': serializer.data, 'token': str(token_obj)})

        return Response(serializer.errors, status=400)
    

class StudentAPI(APIView):
    authentication_classes = [TokenAuthentication,JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        student_obj = Student.objects.all()
        serializer = StudentSerializers(student_obj, many = True)
        return Response({'status': 200, 'message':serializer.data })
    
    def post(self, request):
        serializer = StudentSerializers(data = request.data)

        if not serializer.is_valid():
            return Response({'status': 403, 'message':"Something went wrong",'error': serializer.errors })     
        serializer.save()
        return Response({'status': 200, 'payload': serializer.data})
    
    def put(self, request):
        try:
            student_obj = Student.objects.get(id = id)
            serializer = StudentSerializers(student_obj, data = request.data)
            if not serializer.is_valid():
                return Response({'status': 403, 'message':"Something went wrong",'error': serializer.errors })     
            serializer.save()
            return Response({'status': 200, 'payload': serializer.data})

        except Exception as e:
            return Response({'Status': 403, 'message':"Invalid ID"})
        
    
    def delete(self, request):
        try:
            # id = request.GET.get('id')  #query set data pass in api
            student_obj = Student.objects.get(id = id)
            student_obj.delete()
            return Response({'status': 200, 'message': "Deleted"})
        
        except Exception as e:
            return Response({'Status': 403, 'message':"Invalid ID"})


class BookListAPIView(APIView):
    authentication_classes = [TokenAuthentication,JWTAuthentication]
    permission_classes = [IsAuthenticated,IsAdminOrReadOnly]

    def get(self, request):
        book_obj = Book.objects.all()
        paginator = CustomPagination()
        page = paginator.paginate_queryset(book_obj, request)
        serializer = BookSerializers(page, many=True)
        return Response({'status': 200, 'message':serializer.data })
    
    def patch(self, request, pk):
        try:
            book = Book.objects.get(id=pk)
        except Book.DoesNotExist:
            return Response({
                "status": 404,
                "message": "Book not found"
            })
        serializer = BookSerializers(book,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": 200,"data": serializer.data})
        return Response(serializer.errors, status=400)

class TodoListCreateAPIView(generics.ListCreateAPIView):

    queryset = Todo.objects.all()

    serializer_class = TodoSerializer
    permission_classes = [IsOwnerOrAdminOrReadOnly]
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class TodoDetailAPIView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Todo.objects.all()
    serializer_class = TodoSerializer
    permission_classes = [IsOwnerOrAdminOrReadOnly]

# @api_view(["GET"])
# def get_book(request):

#     book_obj = Book.objects.all()
#     serializer = BookSerializers(book_obj, many=True)
#     return Response({'status': 200, 'payload': serializer.data})


# @api_view(['POST'])
# def post_student(request):
    
#     serializer = StudentSerializers(data = request.data)


#     if not serializer.is_valid():
#         return Response({'status': 403, 'message':"Something went wrong",'error': serializer.errors })     
#     serializer.save()
#     return Response({'status': 200, 'payload': serializer.data})

# @api_view(['PUT'])
# def update_student(request, id):
    # try:
    #     student_obj = Student.objects.get(id = id)
    #     serializer = StudentSerializers(student_obj, data = request.data)


    #     if not serializer.is_valid():
    #         return Response({'status': 403, 'message':"Something went wrong",'error': serializer.errors })     
    #     serializer.save()
    #     return Response({'status': 200, 'payload': serializer.data})

    # except Exception as e:
    #     return Response({'Status': 403, 'message':"Invalid ID"})

# # @api_view(['PATCH'])
# # def update_student(request, id):
# #     try:
# #         student_obj = Student.objects.get(id = id)
# #         serializer = StudentSerializers(student_obj, data = request.data, partial = True)


# #         if not serializer.is_valid():
# #             return Response({'status': 403, 'message':"Something went wrong",'error': serializer.errors })     
# #         serializer.save()
# #         return Response({'status': 200, 'payload': serializer.data})

# #     except Exception as e:
# #         return Response({'Status': 403, 'message':"Invalid ID"})


# @api_view(['DELETE'])
# def delete_student(request, id):
    # try:
    #     # id = request.GET.get('id')  #query set data pass in api
    #     student_obj = Student.objects.get(id = id)
    #     student_obj.delete()
    #     return Response({'status': 200, 'message': "Deleted"})
    
    # except Exception as e:
    #     return Response({'Status': 403, 'message':"Invalid ID"})



