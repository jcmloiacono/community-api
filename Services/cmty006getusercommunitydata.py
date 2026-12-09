from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from datetime import datetime
from Models.models import *
from .serializers import *
from datetime import datetime
#from GenericServices.gen001errormanagement import gen001errormanagement
from GenericServices.gen999test import gen001errormanagement


@api_view(['POST'])
def cmty006getusercommunitydata(request):
    year = datetime.now().year
    month = datetime.now().month
    period = str(year) + "-" + str(month)
    userCommunityDataSerializer = UserCommunityDataSerializer(data=request.data)
    request.data["err_Service"] = "cmty006"
    request.data["err_Language"] = request.data["userLanguage"]
    #err = gen001errormanagement(userCommunityDataSerializer.initial_data)
    if userCommunityDataSerializer.is_valid() == False:
        request.data["err_Input"] = 2
        err_desc = gen001errormanagement(request)
        print('dopo error', err_desc.data["errId"], err_desc.data["errDesc"])
        return Response({"RC": 99, "errId": err_desc.data["errId"], "errMessage": err_desc.data["errDesc"], 
                         "service": err_desc.data["err_Service"]}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        hrewpoints = RewardsModel.objects.get(
            hrew_userid=userCommunityDataSerializer.data["ownerId"],
            hrew_country=userCommunityDataSerializer.data["countryCode"],
            hrew_period=period)
    except:
        return Response({"errId": 10, "errMessage": "dbError: get hrewpoint", "RC": 99}, status=status.HTTP_400_BAD_REQUEST)
            
    #user_info = {}
    user_info = {
                "user_userprog": hrewpoints.hrew_userid, 
                "user_countrycode": hrewpoints.hrew_country,
                "user_period": hrewpoints.hrew_period,
                "user_friendscount:":hrewpoints.hrew_friendscount,
                "user_cmtycount":hrewpoints.hrew_cmtycount,
                "user_level": hrewpoints.hrew_userlevel,
                "user_levelperc": int(hrewpoints.hrew_levelperc),
                "user_rewpoints":hrewpoints.hrew_userrp,
                "user_cmtyrewpoints":hrewpoints.hrew_cmtyrp,
                "user_userearn":hrewpoints.hrew_userearn,
                "user_userwin":hrewpoints.hrew_userwin
                  }

    return Response({"RC": 00, "errId": 0, "errMessage": "Success", "data": user_info}, status=status.HTTP_200_OK)
