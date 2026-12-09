#    try:
#         reward_query = RewardsModel.objects.filter(hrew_userid=rewardPointsManagementSerializer.data["userProg"]).filter(
#             hrew_period=period).filter(hrew_country=rewardPointsManagementSerializer.data["userCountry"])
#     except:
#         return Response({"errId": 34, "errMessage": err[33], "RC": 99}, status=status.HTTP_400_BAD_REQUEST)
#     if not reward_query.exists():
#         return Response({"errId": 34, "errMessage": err[33], "RC": 99}, status=status.HTTP_400_BAD_REQUEST)
#     if reward_query.count() >= 1:
#         reward_query = reward_query[0]
#         reward_query.hrew_userrp += rewardPointsManagementSerializer.data["rewardPoints"]
#         reward_query.hrew_cmtyrp += rewardPointsManagementSerializer.data["rewardPoints"]
#         reward_query.hrew_lastupdate = datetime.now()
#         reward_query.save()
#         return Response({"errId": 0, "errMessage": "Success", "RC": 0}, status=status.HTTP_200_OK)
#     # GET OLD HREW

#     if month == 1:
#         month = 12
#     else:
#         month = month
#     try:
#         getOld_hisrew = RewardsModel.objects.filter(hrew_userid=rewardPointsManagementSerializer.data["userProg"]).filter(
#             hrew_period=str(year) + "-" + str(month-1)).filter(hrew_country=rewardPointsManagementSerializer.data["userCountry"])
#     except:
#         return Response({"errId": 34, "errMessage": err[33], "RC": 99}, status=status.HTTP_400_BAD_REQUEST)
#     try:
#         get_level = Comlevel.objects.get(
#             com_userProg=rewardPointsManagementSerializer.data["userProg"])
#     except:
#         return Response({"errId": 34, "errMessage": err[33], "RC": 99}, status=status.HTTP_400_BAD_REQUEST)
#     getOld_hisrew = getOld_hisrew[0]
#     try:
#         getOld_hisrew.hrew_userid = rewardPointsManagementSerializer.data["userProg"]
#         getOld_hisrew.hrew_userProg = rewardPointsManagementSerializer.data["userProg"]
#         getOld_hisrew.hrew_userlevel = get_level.com_level
#         getOld_hisrew.hrew_levelperc = get_level.com_perc
#         getOld_hisrew.hrew_period = str(year) + "-" + str(month-1)
#         getOld_hisrew.hrew_country = rewardPointsManagementSerializer.data["userCountry"]
#         # friendsCount
#         # communityCount
#         getOld_hisrew.hrew_cmtyrp += rewardPointsManagementSerializer.data["rewardPoints"]
#         getOld_hisrew.hrew_insertdate = datetime.now()
#         getOld_hisrew.hrew_lastupdate = datetime.now()
#         getOld_hisrew.save()
#     except:
#         return Response({"errId": 34, "errMessage": err[33], "RC": 99}, status=status.HTTP_400_BAD_REQUEST)
