from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from datetime import datetime
from Models.models import *
from .serializers import *
# test2


def gen001errormanagement(request):
    gen001error = GEN001Serializer(data=request)
    match gen001error.initial_data["userLanguage"]:
        case "EN":
            err = errorCodes.error_codes_en
        case "IT":
            err = errorCodes.error_codes_it
        case _:
            err = errorCodes.error_codes_en
    return err
