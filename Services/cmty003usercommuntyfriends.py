from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from datetime import datetime
from Models.models import *
from .serializers import *
from datetime import datetime
from GenericServices.gen001errormanagement import gen001errormanagement


@api_view(['POST'])
def cmty003usercommuntyfriends(request):
    data = []
    seen_data = set()
    year = datetime.now().year
    month = datetime.now().month
    period = str(year) + "-" + str(month)
    listFriendsSerializer = ListFriendsSerializer(data=request.data)
    err = gen001errormanagement(listFriendsSerializer.initial_data)
    if listFriendsSerializer.is_valid() == False:
        return Response({"errId": 2, "errMessage": err[30], "RC": 99}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        community = CommunityModel.objects.filter(
            cmty_ownerid=listFriendsSerializer.data["ownerId"],
            cmty_country=listFriendsSerializer.data["countryCode"],
            cmty_cmtylevel=1)
        
        for i in community:
                        
            try:
                hrewpoints = RewardsModel.objects.get(
                    hrew_userid=i.cmty_memberid, 
                    hrew_country=i.cmty_country,
                    hrew_period=period)
            except:
                return Response({"errId": 10, "errMessage": "dbError: get hrewpoint", "RC": 99}, status=status.HTTP_400_BAD_REQUEST)
            
            try:
                user = UserModel.objects.using("user").get(user_Prog=i.cmty_memberid)
            except:
                return Response({"errId": 10, "errMessage": "dbError: get user", "RC": 99}, status=status.HTTP_400_BAD_REQUEST)
            
            friends_info = {}
            friends_info = {
                "friends_userprog": hrewpoints.hrew_userid, 
                "friends_usermail": user.user_Mail,
                "friends_countrycode": hrewpoints.hrew_country,
                "friends_period": hrewpoints.hrew_period,
                "friends_status": i.cmty_status,
                "friends_friendscount:":hrewpoints.hrew_friendscount,
                "friends_cmtycount":hrewpoints.hrew_cmtycount,
                "friends_level": hrewpoints.hrew_userlevel,
                "friends_levelperc": int(hrewpoints.hrew_levelperc),
                "friends_rewpoints":hrewpoints.hrew_userrp,
                "friends_cmtyrewpoints":hrewpoints.hrew_cmtyrp
                  }
            data.append(friends_info)
            seen_data.add(tuple(friends_info.items()))

    except:
        return Response({"errId": 32, "errMessage": err[31], "RC": 99}, status=status.HTTP_400_BAD_REQUEST)
    return Response({"errId": 0, "errMessage": "Success", "RC": 00, "data": data}, status=status.HTTP_200_OK)
