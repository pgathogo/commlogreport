# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Clients(models.Model):
    clientref = models.AutoField(db_column='ClientRef', primary_key=True)  # Field name made lowercase.
    clientname = models.CharField(db_column='ClientName', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientaddress1 = models.CharField(db_column='ClientAddress1', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientaddress2 = models.CharField(db_column='ClientAddress2', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clienttown = models.CharField(db_column='ClientTown', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientcounty = models.CharField(db_column='ClientCounty', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientpostcode = models.CharField(db_column='ClientPostcode', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientcountry = models.CharField(db_column='ClientCountry', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clienttel = models.CharField(db_column='ClientTel', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientfax = models.CharField(db_column='ClientFax', max_length=30, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientagencyref = models.IntegerField(db_column='ClientAgencyRef', blank=True, null=True)  # Field name made lowercase.
    clientaccountmanager = models.IntegerField(db_column='ClientAccountManager', blank=True, null=True)  # Field name made lowercase.
    clientisbooker = models.BooleanField(db_column='ClientIsBooker', blank=True, null=True)  # Field name made lowercase.
    clientisagency = models.BooleanField(db_column='ClientIsAgency', blank=True, null=True)  # Field name made lowercase.
    clientextaccount = models.CharField(db_column='ClientExtAccount', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clienttaxtype = models.IntegerField(db_column='ClientTaxType', blank=True, null=True)  # Field name made lowercase.
    clienttaxcode = models.CharField(db_column='ClientTaxCode', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clientdiscount = models.DecimalField(db_column='ClientDiscount', max_digits=6, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    clientproduct = models.IntegerField(db_column='ClientProduct', blank=True, null=True)  # Field name made lowercase.
    customercode = models.CharField(db_column='CustomerCode', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    timestamp = models.CharField(db_column='TimeStamp', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    deleted = models.BooleanField(db_column='Deleted', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Clients'


class Orders(models.Model):
    orderref = models.IntegerField(db_column='OrderRef')  # Field name made lowercase.
    orderclient = models.IntegerField(db_column='OrderClient')  # Field name made lowercase.
    orderservice = models.IntegerField(db_column='OrderService', blank=True, null=True)  # Field name made lowercase.
    orderagency = models.IntegerField(db_column='OrderAgency', blank=True, null=True)  # Field name made lowercase.
    ordercampaign = models.IntegerField(db_column='OrderCampaign', blank=True, null=True)  # Field name made lowercase.
    orderbrand = models.IntegerField(db_column='OrderBrand', blank=True, null=True)  # Field name made lowercase.
    orderclientorderref = models.CharField(db_column='OrderClientOrderRef', max_length=40, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ordertitle = models.CharField(db_column='OrderTitle', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ordersigdate = models.DateTimeField(db_column='OrderSigDate', blank=True, null=True)  # Field name made lowercase.
    orderstartdate = models.DateTimeField(db_column='OrderStartDate', blank=True, null=True)  # Field name made lowercase.
    orderenddate = models.DateTimeField(db_column='OrderEndDate', blank=True, null=True)  # Field name made lowercase.
    orderstatus = models.CharField(db_column='OrderStatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    orderspotsorderd = models.IntegerField(db_column='OrderSpotsOrderd', blank=True, null=True)  # Field name made lowercase.
    orderspotsbooked = models.IntegerField(db_column='OrderSpotsBooked')  # Field name made lowercase.
    orderspots = models.IntegerField(db_column='OrderSpots', blank=True, null=True)  # Field name made lowercase.
    orderregion = models.IntegerField(db_column='OrderRegion', blank=True, null=True)  # Field name made lowercase.
    orderbillfrequency = models.CharField(db_column='OrderBillFrequency', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ordertype = models.IntegerField(db_column='OrderType', blank=True, null=True)  # Field name made lowercase.
    orderaccountauthrequired = models.BooleanField(db_column='OrderAccountAuthRequired', blank=True, null=True)  # Field name made lowercase.
    orderaccountauthobtained = models.BooleanField(db_column='OrderAccountAuthObtained', blank=True, null=True)  # Field name made lowercase.
    ordergroup1 = models.IntegerField(db_column='OrderGroup1', blank=True, null=True)  # Field name made lowercase.
    ordergroup2 = models.IntegerField(db_column='OrderGroup2', blank=True, null=True)  # Field name made lowercase.
    ordergroup3 = models.IntegerField(db_column='OrderGroup3', blank=True, null=True)  # Field name made lowercase.
    orderspottotal = models.FloatField(db_column='OrderSpotTotal')  # Field name made lowercase.
    orderspontotal = models.FloatField(db_column='OrderSponTotal')  # Field name made lowercase.
    orderscripttotal = models.FloatField(db_column='OrderScriptTotal')  # Field name made lowercase.
    ordertotalcost = models.FloatField(db_column='OrderTotalCost')  # Field name made lowercase.
    ordervatamount = models.FloatField(db_column='OrderVATAmount')  # Field name made lowercase.
    ordertotal = models.DecimalField(db_column='OrderTotal', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    ordergrandtotal = models.FloatField(db_column='OrderGrandTotal')  # Field name made lowercase.
    ordergrossamt = models.DecimalField(db_column='OrderGrossAmt', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    orderdisc = models.DecimalField(db_column='OrderDisc', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    ordercanceloperator = models.IntegerField(db_column='OrderCancelOperator', blank=True, null=True)  # Field name made lowercase.
    ordercancelreasoncode = models.IntegerField(db_column='OrderCancelReasonCode', blank=True, null=True)  # Field name made lowercase.
    ordercancelinstructionref = models.CharField(db_column='OrderCancelInstructionRef', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    ordercancelsupplementary = models.TextField(db_column='OrderCancelSupplementary', db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    ordercanceltimestamp = models.DateTimeField(db_column='OrderCancelTimestamp', blank=True, null=True)  # Field name made lowercase.
    ordercreatetimestamp = models.DateTimeField(db_column='OrderCreateTimestamp', blank=True, null=True)  # Field name made lowercase.
    ordercreateoperator = models.IntegerField(db_column='OrderCreateOperator', blank=True, null=True)  # Field name made lowercase.
    orderopen = models.BooleanField(db_column='OrderOpen', blank=True, null=True)  # Field name made lowercase.
    ordernumber = models.DecimalField(db_column='OrderNumber', max_digits=8, decimal_places=0, blank=True, null=True)  # Field name made lowercase.
    customercode = models.CharField(db_column='CustomerCode', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    deleted = models.BooleanField(db_column='Deleted', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Orders'


class Spots(models.Model):
    spotref = models.AutoField(db_column='SpotRef', primary_key=True)  # Field name made lowercase.
    spotclient = models.IntegerField(db_column='SpotClient', blank=True, null=True)  # Field name made lowercase.
    spotorderref = models.IntegerField(db_column='SpotOrderRef', blank=True, null=True)  # Field name made lowercase.
    spotbookedduration = models.IntegerField(db_column='SpotBookedDuration', blank=True, null=True)  # Field name made lowercase.
    spotrealduration = models.IntegerField(db_column='SpotRealDuration', blank=True, null=True)  # Field name made lowercase.
    spottitle = models.CharField(db_column='SpotTitle', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spotbrand = models.IntegerField(db_column='SpotBrand', blank=True, null=True)  # Field name made lowercase.
    spotcampaign = models.IntegerField(db_column='SpotCampaign', blank=True, null=True)  # Field name made lowercase.
    spotaudiopath = models.CharField(db_column='SpotAudioPath', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spotaudiofile = models.CharField(db_column='SpotAudioFile', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spotday1 = models.CharField(db_column='SpotDay1', max_length=96, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spotday2 = models.CharField(db_column='SpotDay2', max_length=96, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spotday3 = models.CharField(db_column='SpotDay3', max_length=96, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spotday4 = models.CharField(db_column='SpotDay4', max_length=96, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spotday5 = models.CharField(db_column='SpotDay5', max_length=96, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spotday6 = models.CharField(db_column='SpotDay6', max_length=96, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spotday7 = models.CharField(db_column='SpotDay7', max_length=96, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spotkilldate = models.DateTimeField(db_column='SpotKilldate', blank=True, null=True)  # Field name made lowercase.
    spotmediatype = models.CharField(db_column='SpotMediaType', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spotmediaonline = models.BooleanField(db_column='SpotMediaOnline', blank=True, null=True)  # Field name made lowercase.
    spottemplete = models.IntegerField(db_column='SpotTemplete', blank=True, null=True)  # Field name made lowercase.
    spotrotmode = models.CharField(db_column='SpotRotMode', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spotcurrentaudio = models.DecimalField(db_column='SpotCurrentAudio', max_digits=18, decimal_places=0, blank=True, null=True)  # Field name made lowercase.
    deleted = models.BooleanField(db_column='Deleted', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Spots'


class Schedule(models.Model):
    schedulereference = models.AutoField(db_column='ScheduleReference', primary_key=True)  # Field name made lowercase.
    scheduleservice = models.IntegerField(db_column='ScheduleService')  # Field name made lowercase.
    schedulelineref = models.IntegerField(db_column='ScheduleLineRef', blank=True, null=True)  # Field name made lowercase.
    scheduledate = models.DateTimeField(db_column='ScheduleDate')  # Field name made lowercase.
    scheduletime = models.DateTimeField(db_column='ScheduleTime', blank=True, null=True)  # Field name made lowercase.
    schedulehour = models.SmallIntegerField(db_column='ScheduleHour')  # Field name made lowercase.
    schedulehourtime = models.IntegerField(db_column='ScheduleHourTime')  # Field name made lowercase.
    scheduletrackreference = models.IntegerField(db_column='ScheduleTrackReference', blank=True, null=True)  # Field name made lowercase.
    scheduledfadein = models.IntegerField(db_column='ScheduledFadeIn', blank=True, null=True)  # Field name made lowercase.
    scheduledfadeout = models.IntegerField(db_column='ScheduledFadeOut', blank=True, null=True)  # Field name made lowercase.
    scheduledfadedelay = models.IntegerField(db_column='ScheduledFadeDelay', blank=True, null=True)  # Field name made lowercase.
    playstatus = models.CharField(db_column='PlayStatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    playdate = models.DateTimeField(db_column='PlayDate', blank=True, null=True)  # Field name made lowercase.
    playtime = models.DateTimeField(db_column='PlayTime', blank=True, null=True)  # Field name made lowercase.
    autotransition = models.SmallIntegerField(db_column='AutoTransition', blank=True, null=True)  # Field name made lowercase.
    livetransition = models.SmallIntegerField(db_column='LiveTransition', blank=True, null=True)  # Field name made lowercase.
    itemsource = models.CharField(db_column='ItemSource', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    schedulecommduration = models.IntegerField(db_column='ScheduleCommDuration', blank=True, null=True)  # Field name made lowercase.
    schedulecommstartwindow = models.IntegerField(db_column='ScheduleCommStartWindow', blank=True, null=True)  # Field name made lowercase.
    schedulecommendwindow = models.IntegerField(db_column='ScheduleCommEndWindow', blank=True, null=True)  # Field name made lowercase.
    schedulecommmaxspots = models.IntegerField(db_column='ScheduleCommMaxSpots', blank=True, null=True)  # Field name made lowercase.
    bookedspots = models.IntegerField(db_column='BookedSpots', blank=True, null=True)  # Field name made lowercase.
    schedulecommexclusiveslice = models.IntegerField(db_column='ScheduleCommExclusiveSlice', blank=True, null=True)  # Field name made lowercase.
    schedulecommbreakmode = models.CharField(db_column='ScheduleCommBreakMode', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    schedulecommbreakstatus = models.CharField(db_column='ScheduleCommBreakStatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    scheduletimeleft = models.IntegerField(db_column='ScheduleTimeLeft', blank=True, null=True)  # Field name made lowercase.
    schedulecommmediatype = models.CharField(db_column='ScheduleCommMediaType', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    comment = models.CharField(max_length=500, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Schedule'


class Spotbookings(models.Model):
    spotbookingref = models.AutoField(db_column='SpotBookingRef', primary_key=True)  # Field name made lowercase.
    spotbookingbreakref = models.IntegerField(db_column='SpotBookingBreakRef')  # Field name made lowercase.
    spotbookingbreakposition = models.IntegerField(db_column='SpotBookingBreakPosition')  # Field name made lowercase.
    spotbookingsegment = models.IntegerField(db_column='SpotBookingSegment')  # Field name made lowercase.
    spotbookingspot = models.IntegerField(db_column='SpotBookingSpot')  # Field name made lowercase.
    spotbookingsplit = models.IntegerField(db_column='SpotBookingSplit', blank=True, null=True)  # Field name made lowercase.
    spotbookingstatus = models.CharField(db_column='SpotBookingStatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    spotbookingcount = models.IntegerField(db_column='SpotBookingCount')  # Field name made lowercase.
    spotbookingchargeamount = models.FloatField(db_column='SpotBookingChargeAmount')  # Field name made lowercase.
    spotbookingchargestatus = models.CharField(db_column='SpotBookingChargeStatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    spotbookingplaystatus = models.CharField(db_column='SpotBookingPlayStatus', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    spotbookingplaydate = models.DateTimeField(db_column='SpotBookingPlayDate', blank=True, null=True)  # Field name made lowercase.
    spotbookingplaytime = models.DateTimeField(db_column='SpotBookingPlayTime', blank=True, null=True)  # Field name made lowercase.
    spotbookingpriority = models.IntegerField(db_column='SpotBookingPriority', blank=True, null=True)  # Field name made lowercase.
    spotbookingtimeband = models.IntegerField(db_column='SpotBookingTimeBand', blank=True, null=True)  # Field name made lowercase.
    spotbookingbandlocked = models.BooleanField(db_column='SpotBookingBandLocked')  # Field name made lowercase.
    spotbookingbreaklocked = models.BooleanField(db_column='SpotBookingBreakLocked')  # Field name made lowercase.
    spotbookingtype = models.CharField(db_column='SpotBookingType', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    spotbookingaudio = models.IntegerField(db_column='SpotBookingAudio', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SpotBookings'
