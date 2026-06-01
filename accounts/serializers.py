from rest_framework import serializers
from .models import User


class RegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['username','email','phone','password','currency','timezone']

    def validate_password(self, value):
        if len(value)<8:
            raise serializers.ValidationError("password must be at least 8 char..")
        if not any(char.isupper() for char in value):
            raise serializers.ValidationError("Pasword must contain at least one upper case")
        if not any(char.islower() for char in value):
            raise serializers.ValidationError("Pasword must contain at least one lower case")
        if not any(char.isdigit() for char in value):
            raise serializers.ValidationError("Pasword must contain at least one digit case")
        return value
    
    def create(self,validated_data):
        password=validated_data.pop('password')
        user=user(**validated_data) # object create
        user.set_password(password) # convert hash
        user.save()
        return user
    

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','phone','currency','timezone']

class PasswordChangeSerializer(serializers.Serializer):
    old_password=serializers.CharField()
    new_password=serializers.CharField()

    def validate_newpassword(self,value):
        if len(value)<8:
            raise serializers.ValidationError("minimum 8 char required")
        return value

    def validate_password(self, value):
        if len(value)<8:
            raise serializers.ValidationError("password must be at least 8 char..")
        if not any(char.isupper() for char in value):
            raise serializers.ValidationError("Pasword must contain at least one upper case")
        if not any(char.islower() for char in value):
            raise serializers.ValidationError("Pasword must contain at least one lower case")
        if not any(char.isdigit() for char in value):
            raise serializers.ValidationError("Pasword must contain at least one digit case")
        return value
    


    


