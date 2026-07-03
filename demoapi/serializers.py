from rest_framework import serializers
from .models import *
from django.contrib.auth.models import User


# class UserSerializers(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ['username', 'password']


    # Below method user for password hashing
    # def create(self, validated_data):
    #     user = User.objects.create(username = validated_data['username'])
    #     user.set_password(validated_data['password'])
    #     user.save()
    #     return user


class StudentSerializers(serializers.ModelSerializer):

    class Meta:
        model = Student

        # fields = ['name', 'age']   # only mentions fields get 
        # exclude = ['id',]
        fields = '__all__'

    def validate(self, data):

        if data['age'] < 18:
            raise serializers.ValidationError({'error':"age cannot be less then 18"})
        
        if data['name']:
            for name_data in data['name']:
                if name_data.isdigit():
                    raise serializers.ValidationError({'error':"Name cannot be numeric"})
        return data
    

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Caregory
        # fields = '__all__'
        fields = ['category_name']


class BookSerializers(serializers.ModelSerializer):
    category = CategorySerializers()
    class Meta:
        model = Book
        fields = '__all__'    

class RegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = CustomUser
        fields = ["email","username","password","role"]
        extra_kwargs = {"password": {"write_only": True}}
        

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = CustomUser(**validated_data)
        user.set_password(password)
        user.save()
        return user
    
class TodoSerializer(serializers.ModelSerializer):
    # created_by = serializers.ReadOnlyField(source="created_by.email")
    class Meta:
        model = Todo
        # fields = "__all__"
        exclude = ['created_by']