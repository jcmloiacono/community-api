from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from datetime import datetime
from Models.models import *
from .serializers import *

def gen001errormanagement(request):
    gen001error = GEN001Serializer(data=request)
    if gen001error.is_valid() == False:
        request["errId"] = 999
        request["Service"] = "gen001"
        request["errDesc"] = ("input error")
        request["RC"] = 99
        return Response(request.data, status=status.HTTP_400_BAD_REQUEST)
    try: 
        print ('try', gen001error.data["err_Input"], gen001error.data["err_Language"])
        error = ErrorModel.objects.using("db999").get(err_id = gen001error.data["err_Input"],
                                     err_language = gen001error.data["err_Language"])
    except:
        print('except')
        request.data["errId"] = 999
        request.data["Service"] = "gen001"
        request.data["errDesc"] = ("db error - get table Error " + 
                               str(request.data["err_Input"]) +
                                " - " + request.data["err_Language"])
        request.data["RC"] = 99
        return Response(request.data, status=status.HTTP_400_BAD_REQUEST)
    
    request.data["errDesc"] = error.err_desc
    print('err-->', request.data)

    # request input + error query + output
    
    return Response(request.data, status=status.HTTP_400_BAD_REQUEST)
