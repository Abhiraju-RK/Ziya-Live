from rest_framework import serializers
from .models import BasicDetails, PersonalDetails, BankDetails,Department,Designation
import requests



class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Department
        fields=['id', 'name']


class DesignationSerializer(serializers.ModelSerializer):
    class Meta:
        model=Designation
        fields=['id', 'name']



class BasicDetailsSerializer(serializers.ModelSerializer):
    department = DepartmentSerializer(read_only=True)
    designation = DesignationSerializer(read_only=True)
    department_id = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(), source='department', write_only=True
    )
    designation_id = serializers.PrimaryKeyRelatedField(
        queryset=Designation.objects.all(), source='designation', write_only=True
    )

    class Meta:
        model = BasicDetails
        fields = '__all__'
        extra_kwargs = {
            'password': {'write_only': True}
        }

class PersonalDetailsSerializer(serializers.ModelSerializer):
    employee_name = serializers.SerializerMethodField()
    class Meta:
        model = PersonalDetails
        fields = [
            "employee",
            "employee_name",
            "full_address",
            "phone",
            "emergency_number",
            "gender",
            "nationality",
            "blood",
            "dob"
        ]

    def get_employee_name(self, obj):
        return f"{obj.employee.first_name} {obj.employee.second_name}"
    


class BankDetailsSerializer(serializers.ModelSerializer):
    confirm_acc_num = serializers.CharField(write_only=True)
    branch_name = serializers.CharField(read_only=True) 

    class Meta:
        model = BankDetails
        fields = [
            'employee',
            'account_num',
            'confirm_acc_num',  
            'ifsc',
            'branch_name',           
            'holder_name',
            'document'
        ]
    def get_employee_name(self, obj):
        return f"{obj.employee.first_name} {obj.employee.second_name}"

    def validate(self, data):
        acct = data.get("account_num")
        confirm = data.get("confirm_acc_num")
        if acct != confirm:
            raise serializers.ValidationError({
                "confirm_acc_num": "Account numbers do not match."
            })

        ifsc = data.get("ifsc", "").strip().upper()
        data["ifsc"] = ifsc

        branch_name = self.lookup_branch_from_ifsc(ifsc)
        if not branch_name:
            raise serializers.ValidationError({
                "ifsc": "Invalid IFSC code or unable to fetch branch name."
            })
        data["branch_name"] = branch_name
        return data

    def lookup_branch_from_ifsc(self, ifsc):
        url = f"https://ifsc.razorpay.com/{ifsc}"
        try:
            resp = requests.get(url, timeout=5)
            if resp.status_code == 200:
                return resp.json().get("BRANCH")
        except requests.RequestException:
            pass
        return None

    def create(self, validated_data):
        validated_data.pop("confirm_acc_num", None)
        branch_name = validated_data.pop("branch_name", None)

        instance = super().create(validated_data)
        if branch_name:
            instance.branch_name = branch_name
            instance.save()
        return instance